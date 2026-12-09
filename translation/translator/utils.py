"""Provides utility functions.
"""
import os
import re
import json
import hashlib
import pathlib
import logging
import itertools

import yaml

from .constants import DEFAULTS


logger = logging.getLogger(__name__)

FORCE_TAG_PREFIX = "force:"
_FORCE_LABEL = re.compile(r"[A-Za-z0-9._-]+")


def _get_config_filepath(filename: str) -> pathlib.Path:
    module_path = pathlib.Path(__file__).parent

    return module_path.parent / filename


def _get_attrs(obj, attr_names):
    """Returns a dict of attributes listed in attr_names for obj.
    """
    return {attr: getattr(obj, attr)
            for attr
            in dir(obj)
            if attr in attr_names}


def is_sha1_hash(value: str) -> bool:
    """Return True if 'value' is a SHA-1 hash, i.e. a hexadecimal string 40
    characters in length.
    """
    return re.fullmatch("[0-9a-f]{40}", value, re.IGNORECASE) is not None


def check_environment(*env_var_names):
    """Asserts that every variable in 'env_var_names' is defined in the
    environment.
    """
    for var_name in env_var_names:
        assert var_name in os.environ, f"{var_name} not found in environment"


def md_filter(diff_obj):
    """Return True if diff_obj describes a Markdown file.
    """
    diff_attrs = _get_attrs(diff_obj, ("a_path", "b_path", "rename_to",))

    return any(d_path.lower().endswith(".md")
               for d_path
               in _get_attrs(diff_obj, diff_attrs).values()
               if isinstance(d_path, str))


def batched(iterable, n):
    """Yield successive n-sized batches from iterable.
    """
    # https://docs.python.org/3.11/library/itertools.html#itertools-recipes
    if n < 1:
        raise ValueError('n must be at least one')
    it = iter(iterable)
    while batch := tuple(itertools.islice(it, n)):
        yield batch


def get_excluded_filepaths(src_prefix):
    """Returns a list of file paths, relative to src_prefix, to exclude from
    translation.
    """
    def excludes_filter(path_obj):
        if path_obj.is_file():
            return True

        missing = path_obj.relative_to(src_prefix)
        logger.warning("Non-existing file found in %s: %s",
                       DEFAULTS.excludes_filename,
                       missing)
        return False

    excludes_path = _get_config_filepath(DEFAULTS.excludes_filename)
    try:
        with excludes_path.open(mode="rt", encoding="utf-8") as excludes_txt:
            lines = filter(lambda line: line and not line.startswith("#"),
                           (txt_line.strip() for txt_line in excludes_txt.readlines()))

            return list(filter(excludes_filter,
                               (pathlib.Path(src_prefix) / exclude
                                for exclude in lines)))

    except FileNotFoundError as e:
        logger.warning("Can't read list of excluded files: %s", str(e))

        return []


def _parse_force_batches(text: str | bytes, source: str) -> dict[str, dict]:
    """Parses the contents of a force file into a dict of
    {label: {path: [lang_code, ...]}}. Malformed content is treated as empty.
    """
    try:
        force = yaml.safe_load(text) or []
    except yaml.YAMLError as e:
        logger.warning("Failed to parse %s: '%s'", source, str(e))
        return {}

    batches = {}
    if not isinstance(force, list):
        logger.warning("%s is not a list, ignoring.", source)
        return batches

    for entry in force:
        if not isinstance(entry, dict):
            continue
        for label, paths in entry.items():
            if isinstance(paths, dict):
                batches[str(label)] = {str(path): list(langs or [])
                                       for path, langs in paths.items()}
    return batches


def _paths_for_language(paths: dict[str, list], lang_code: str) -> list[str]:
    return [path
            for path, languages in paths.items()
            if len(languages) == 0 or lang_code in languages]


def _read_force_yaml(repo, commit_sha: str) -> dict[str, dict]:
    """Returns the batches in force.yml at 'commit_sha'. A missing file is
    treated as empty.
    """
    blob_path = f"{DEFAULTS.repo_config_dir}/{DEFAULTS.force_filename}"
    try:
        blob = repo.commit(commit_sha).tree / blob_path
    except KeyError:
        logger.info("No '%s' at %s.", blob_path, commit_sha)
        return {}

    return _parse_force_batches(blob.data_stream.read(),
                                f"'{blob_path}' at {commit_sha}")


def get_forced_filepaths(repo,
                         latest_sha: str,
                         head_sha: str,
                         lang_code: str) -> list[pathlib.Path]:
    """Returns a list of file paths to re-translate into 'lang_code'.

    A batch in force.yml is forced if its label is present at 'head_sha' but
    not at 'latest_sha' (the commit of the previous translation run), or if
    its contents differ between the two. Since every successful translation
    run advances 'latest_sha', each batch is applied exactly once.
    """
    latest = _read_force_yaml(repo, latest_sha)
    head = _read_force_yaml(repo, head_sha)

    forced_paths = {}
    for label, paths in head.items():
        if latest.get(label) == paths:
            continue
        logger.info("Applying forced re-translation batch '%s'.", label)
        for path in _paths_for_language(paths, lang_code):
            forced_paths[path] = pathlib.Path(path)

    n_forced_paths = len(forced_paths)
    if n_forced_paths > 0:
        logger.info("Forcing %i re-translations.", n_forced_paths)

    return list(forced_paths.values())


def force_override_tag(label: str, paths: dict[str, list]) -> str:
    """Returns the snapshot tag recording that the override batch 'label'
    with contents 'paths' has been applied.
    """
    canonical = json.dumps(paths, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    return f"{FORCE_TAG_PREFIX}{label}:{digest[:12]}"


def get_override_forces(override_path: str | None,
                        applied_tags: set[str],
                        lang_code: str) -> tuple[list[pathlib.Path],
                                                 list[str]]:
    """Returns the file paths to re-translate into 'lang_code' from the
    override force file at 'override_path' (e.g. mounted from a ConfigMap),
    and the snapshot tags of the batches applied.

    The override file has the same format as force.yml but no Git history, so
    a batch is pending if its tag, derived from its label and contents, is not
    in 'applied_tags', i.e. no previous snapshot recorded it as applied.
    """
    if not override_path:
        return [], []

    try:
        text = pathlib.Path(override_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return [], []

    forced_paths = {}
    tags = []
    batches = _parse_force_batches(text, f"'{override_path}'")
    for label, paths in batches.items():
        if _FORCE_LABEL.fullmatch(label) is None:
            logger.warning("Ignoring override batch with invalid label '%s', "
                           "labels may only contain [A-Za-z0-9._-].", label)
            continue

        tag = force_override_tag(label, paths)
        if tag in applied_tags:
            continue

        logger.info("Applying override re-translation batch '%s'.", label)
        tags.append(tag)
        for path in _paths_for_language(paths, lang_code):
            forced_paths[path] = pathlib.Path(path)

    n_forced_paths = len(forced_paths)
    if n_forced_paths > 0:
        logger.info("Forcing %i re-translations from overrides.",
                    n_forced_paths)

    return list(forced_paths.values()), tags


def get_dictionary(lang_code):
    """Returns a dict of translation instructions for 'lang_code'.
    """
    dictionary_path = _get_config_filepath(DEFAULTS.dictionary_filename)
    src = DEFAULTS.source_lang_code
    tgt = lang_code
    try:
        with dictionary_path.open(mode="rt", encoding="utf-8") as dict_yaml:
            entries = yaml.safe_load(dict_yaml)
            return {entry[src]: entry[tgt]
                    for entry
                    in entries
                    if all(key in entry for key in (src, tgt,))}
    except FileNotFoundError as e:
        logger.warning("Can't read translation dictionary: '%s'", str(e))
    except TypeError:
        pass

    return {}


def mkparents(path: pathlib.Path):
    """Creates parent directories for path.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
