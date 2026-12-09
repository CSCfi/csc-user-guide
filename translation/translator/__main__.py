"""Translator entrypoint: python -m translator

Restores the latest translation snapshot, clones the docs, translates what
changed, backs up the result and hands it to the site builder. Replaces
the former entrypoint.translator.bash step for step.

Environment: APP_ROOT, REPO_HOST, REPO_ORG, REPO_NAME, REPO_BRANCH, DOCS_DIR,
LANG_CODE and LANG_NAME, optionally CONFIG_BRANCH, TRANSLATOR_MODE and
FORCE_OVERRIDE_PATH, plus what restic, the OpenAI client and the cache read.
"""
import os
import sys
import shutil
import logging
import pathlib
from types import SimpleNamespace

from .mode import get_mode
from .utils import check_environment
from . import gitcli


logger = logging.getLogger("translator")

CONFIG_FILES = (
    "translation/exclude.txt",
    "translation/force.yml",
    "translation/dictionary.yml",
)
MOUNT_PREFIX = pathlib.Path("/translations")


def _paths() -> SimpleNamespace:
    """Returns the paths used by a run, as the former
    entrypoint.translator.bash declared them.
    """
    app_root = pathlib.Path(os.environ["APP_ROOT"])
    docs_dir = os.environ["DOCS_DIR"]
    lang_code = os.environ["LANG_CODE"]
    snapshot_prefix = pathlib.Path("/tmp") / docs_dir

    return SimpleNamespace(
        clone=app_root / os.environ["REPO_NAME"],
        snapshot_tags=app_root / "snapshot_tags.txt",
        cached_objs=app_root / "cached_objects.json",
        workdir=app_root / "translation",
        snapshot=snapshot_prefix / lang_code,
        mount=MOUNT_PREFIX / lang_code,
        sparse_patterns=[f"/{docs_dir}/**/*.md",
                         *(f"/{f}" for f in CONFIG_FILES)],
    )


def copy_contents(src: pathlib.Path, dest: pathlib.Path):
    """Copies the contents of 'src' into 'dest', keeping symlinks as
    symlinks. 'dest' is created if needed and may already exist.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dest, symlinks=True, dirs_exist_ok=True)


def _pre_translation(paths: SimpleNamespace):
    from .snapshots import restore_snapshot

    restore_snapshot(str(paths.snapshot), str(paths.workdir))

    repo = (os.environ["REPO_HOST"],
            os.environ["REPO_ORG"],
            os.environ["REPO_NAME"])
    gitcli.clone(*repo, paths.clone)
    gitcli.sparse_checkout(os.environ["REPO_BRANCH"],
                           paths.clone,
                           paths.sparse_patterns)
    gitcli.get_config(CONFIG_FILES,
                      paths.clone,
                      pathlib.Path.cwd(),
                      host=repo[0], org=repo[1], name=repo[2],
                      config_branch=os.getenv("CONFIG_BRANCH") or None)


def _translate(paths: SimpleNamespace):
    from .refresh import refresh

    refresh(str(paths.workdir),
            str(paths.snapshot_tags),
            str(paths.cached_objs))


def _post_translation(paths: SimpleNamespace):
    from .snapshots import backup_snapshot
    from .persistence import clear_cache

    copy_contents(paths.workdir, paths.snapshot)
    backup_snapshot(str(paths.snapshot), str(paths.snapshot_tags))
    copy_contents(paths.workdir, paths.mount)
    clear_cache(str(paths.cached_objs))


def main():
    """Runs the translation steps. Any failure raises, exiting non-zero.
    """
    check_environment("APP_ROOT", "REPO_HOST", "REPO_ORG", "REPO_NAME",
                      "REPO_BRANCH", "DOCS_DIR", "LANG_CODE", "LANG_NAME")

    if os.environ["LANG_CODE"] == "en":
        logger.info("Target language 'en' is source language, exiting...")
        return

    logger.info("Translator mode: %s", get_mode())

    paths = _paths()
    # Read at import time by the modules imported in the steps below.
    os.environ["CLONE_PATH"] = str(paths.clone)
    os.environ["SNAPSHOT_PATH"] = str(paths.snapshot)

    _pre_translation(paths)
    _translate(paths)
    _post_translation(paths)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        logger.exception("Translation failed.")
        sys.exit(1)
