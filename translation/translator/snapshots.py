"""Provides functions for handling restic snapshot metadata.
"""
import os
import pathlib
import logging
import functools
from datetime import datetime

from . import restic
from .mode import Mode, get_mode
from .utils import check_environment, is_sha1_hash, FORCE_TAG_PREFIX


logger = logging.getLogger(__name__)


try:
    check_environment("LANG_CODE",
                      "DOCS_DIR")

    DOCS_DIR = os.getenv("DOCS_DIR")
    LANG_CODE = os.getenv("LANG_CODE")
except:
    logger.error("Failed to initialize '%s'.", __name__)
    raise


def _has_lang_code(snapshot_paths):
    lang_suffix = f"/{DOCS_DIR}/{LANG_CODE}"

    for path in snapshot_paths:
        if path.endswith(lang_suffix):
            return True

    return False


def _snapshot_path_filter(snapshot):
    return _has_lang_code(snapshot.get("paths", []))


def _snapshot_datetime(snapshot):
    isotime = snapshot.get("time", datetime.min.isoformat())
    return datetime.fromisoformat(isotime)

def _snapshot_reducer(tags, snapshot):
    return tags + [tag
                   for tag
                   in snapshot.get("tags", [])
                   if is_sha1_hash(tag)]

def _find_commit_sha(snapshots):
    lang_snapshots = filter(_snapshot_path_filter, snapshots)
    tags = functools.reduce(_snapshot_reducer,
                            sorted(lang_snapshots,
                                   key=_snapshot_datetime,
                                   reverse=True),
                            [])
    return tags[0] if len(tags) > 0 else None


def find_commit_sha(snapshots: list[dict]) -> str:
    """Returns the first tag that is a SHA-1 hash, i.e. a hexadecimal string 40
    characters in length, of the latest snapshot in 'snapshots', as returned by
    'restic --json snapshots'.
    """
    commit_sha = _find_commit_sha(snapshots)

    if commit_sha is None:
        logger.error("Can't find commit SHA.")
        raise ValueError("No SHA-1 tag found in snapshots")

    return commit_sha


def applied_force_tags(snapshots: list[dict]) -> set[str]:
    """Returns the override force tags recorded in any of 'snapshots' for the
    current language.
    """
    return {tag
            for snapshot in filter(_snapshot_path_filter, snapshots)
            for tag in snapshot.get("tags", [])
            if tag.startswith(FORCE_TAG_PREFIX)}


def restore_snapshot(snapshot_path: str, target: str):
    """Restores the latest snapshot of 'snapshot_path' into 'target'.
    """
    restic.restore_latest(snapshot_path, target)


def backup_snapshot(snapshot_path: str, tags: list[str]):
    """Backs up 'snapshot_path' with 'tags'. Does nothing if there are no
    tags, i.e. nothing was translated, or outside TRANSLATE mode.
    """
    if not tags:
        logger.info("Nothing was translated, skipping backup.")
        return

    if not pathlib.Path(snapshot_path).is_dir():
        logger.warning("'%s' is not a directory, skipping backup.",
                       snapshot_path)
        return

    mode = get_mode()
    if mode is not Mode.TRANSLATE:
        logger.info("%s: not backing up '%s', tags would be: %s",
                    mode, snapshot_path, ", ".join(tags))
        return

    restic.backup(snapshot_path, tags)
