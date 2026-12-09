"""Keep track of cached translations on the local filesystem.

Translations are cached under TRANSLATION_CACHE_DIR, which is expected to be on
a persistent volume, as <commit_sha>/<docs_src>, where <commit_sha> is the HEAD
commit of the run that produced the translation. The cache lets a run that
failed part-way be retried without translating the same pages again, and is
cleared once a translation run has been backed up.
"""
import os
import json
import shutil
import logging
import pathlib
from collections.abc import Iterable

from git import Repo, BadName

from .utils import check_environment, mkparents, is_sha1_hash
from .classes import TranslationCache, CachePath, FileWas, FileIs
from .mode import Mode, get_mode


logger = logging.getLogger(__name__)


try:
    check_environment("TRANSLATION_CACHE_DIR",
                      "DOCS_DIR")

    CACHE_DIR = pathlib.Path(os.getenv("TRANSLATION_CACHE_DIR")).absolute()
    DOCS_DIR = os.getenv("DOCS_DIR")
except:
    logger.error("Failed to initialize '%s'.", __name__)
    raise


# store() writes '.<name>.md.tmp' and renames it into place. A file left
# behind by an interrupted write never matches the '*.md' cache scan.
_TEMP_SUFFIX = ".tmp"


class FileCache(TranslationCache):
    """Implements TranslationCache on the local filesystem.
    """
    @staticmethod
    def __prune_empty_parents(path: pathlib.Path):
        for parent in path.parents:
            if parent == CACHE_DIR or not parent.is_relative_to(CACHE_DIR):
                break
            try:
                parent.rmdir()
            except OSError:
                break

    @classmethod
    def __clear_temporary_files(cls):
        if not CACHE_DIR.is_dir():
            return

        for temporary in CACHE_DIR.rglob(f"*{_TEMP_SUFFIX}"):
            try:
                temporary.unlink(missing_ok=True)
                cls.__prune_empty_parents(temporary)
                logger.info("Removed interrupted cache write '%s'.", temporary)
            except OSError as e:
                logger.warning("Failed to remove '%s': %s", temporary, str(e))

    @classmethod
    def clear_from_file(cls, path):
        input_path = pathlib.Path(path)

        with input_path.open(mode="rt", encoding="utf-8") as input_json:
            objects = json.load(input_json)

        assert isinstance(objects, list), "Not a list of cached paths"

        failed = []
        for obj in objects:
            cached = pathlib.Path(obj).absolute()
            if cached == CACHE_DIR or not cached.is_relative_to(CACHE_DIR):
                logger.warning("Not clearing '%s', it is not a file in "
                               "'%s'.", cached, CACHE_DIR)
                failed.append(obj)
                continue
            try:
                cached.unlink(missing_ok=True)
                cls.__prune_empty_parents(cached)
            except OSError as e:
                logger.warning("Failed to clear '%s': %s", cached, str(e))
                failed.append(obj)

        cls.__clear_temporary_files()

        if len(objects) > 0:
            logger.info("Cache cleared in '%s'.", CACHE_DIR)

        return iter(failed)

    def __init__(self, repo_path: pathlib.Path):
        self.__repo = Repo(repo_path)
        self.__head_sha = self.__repo.head.commit.hexsha
        self.__head_tree = self.__repo.head.commit.tree[DOCS_DIR]
        self.__cached_paths = tuple(self.__scan_cache())
        self.__added_paths = []

        n_cached = len(self.__cached_paths)
        logger.info("%s cached translations.",
                    f"Found {n_cached}" if n_cached > 0 else "No")

    def __scan_cache(self) -> Iterable[CachePath]:
        if not CACHE_DIR.is_dir():
            return

        for commit_dir in sorted(CACHE_DIR.iterdir()):
            if not (commit_dir.is_dir() and is_sha1_hash(commit_dir.name)):
                continue
            try:
                commit = self.__repo.commit(commit_dir.name)
            except (BadName, ValueError):
                logger.warning("Ignoring cached translations for unknown "
                               "commit '%s'.", commit_dir.name)
                continue

            # Interrupted writes end in _TEMP_SUFFIX and never match.
            for cached in sorted(commit_dir.rglob("*.md")):
                if not cached.is_file():
                    continue
                yield CachePath(
                    remote=str(cached),
                    local=cached,
                    docs_src=cached.relative_to(commit_dir).as_posix(),
                    commit=commit
                )

    def __get_latest(self, docs_src: str) -> CachePath | None:
        paths = filter(lambda p: p.docs_src == docs_src, self.__cached_paths)

        return max(paths, key=lambda p: p.commit.committed_date, default=None)

    def __has_changed(self, path: CachePath) -> bool:
        diff_index = path.commit.tree[DOCS_DIR].diff(self.__head_tree)

        for diff_obj in diff_index.iter_change_type(FileWas.MODIFIED):
            if diff_obj.b_path == path.docs_src:
                return True

        return False

    def dump(self, path):
        output_path = pathlib.Path(path)
        cached = tuple(cache_path.remote for cache_path in self.__cached_paths)
        added = tuple(self.__added_paths)

        with output_path.open(mode="wt", encoding="utf-8") as output_json:
            json.dump(cached+added, output_json)

    def query(self, docs_src):
        latest = self.__get_latest(docs_src)

        return (FileIs.MISSING
                if latest is None
                else (FileIs.STALE
                      if self.__has_changed(latest)
                      else FileIs.FRESH))

    def store(self, docs_src, from_path):
        cached = CACHE_DIR / self.__head_sha / docs_src
        temporary = cached.with_name(f".{cached.name}{_TEMP_SUFFIX}")

        try:
            mkparents(cached)
            shutil.copyfile(from_path, temporary)
            os.replace(temporary, cached)
        except OSError as e:
            logger.warning("Failed to cache '%s': %s", docs_src, str(e))
            temporary.unlink(missing_ok=True)
            return

        if str(cached) not in self.__added_paths:
            self.__added_paths.append(str(cached))
        logger.info("Created cache entry for '%s/%s'.",
                    self.__head_sha, docs_src)

    def retrieve(self, docs_src, to_path):
        latest = self.__get_latest(docs_src)
        try:
            local_path = latest.local

            mkparents(to_path)
            shutil.copy(local_path, to_path)
            logger.info("Retrieved '%s' from cache.", docs_src)
        except AttributeError:
            logger.warning("No cache entry for '%s' found.", docs_src)


def clear_cache(cached_objs_path: str):
    """Deletes the cached translations listed in 'cached_objs_path' after a
    successful run. Does nothing outside TRANSLATE mode.
    """
    mode = get_mode()
    if mode is not Mode.TRANSLATE:
        logger.info("%s: not clearing the translation cache.", mode)
        return

    failed = []
    try:
        failed = list(FileCache.clear_from_file(cached_objs_path))
    except AssertionError as e:
        logger.warning("Failed to clear cache: '%s'", str(e))

    for f in failed:
        logger.warning("Could not delete cached page '%s'.", f)
