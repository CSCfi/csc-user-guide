"""Provides functions for handling restic snapshot metadata.
"""
import os
import re
import pathlib
import logging
import functools
from datetime import datetime

from .utils import check_environment, FORCE_TAG_PREFIX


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


def _is_sha1_hash(tag):
    return re.match("^[0-9a-f]{40}$", tag, re.IGNORECASE) is not None


def _snapshot_datetime(snapshot):
    isotime = snapshot.get("time", datetime.min.isoformat())
    return datetime.fromisoformat(isotime)

def _snapshot_reducer(tags, snapshot):
    return tags + [tag
                   for tag
                   in snapshot.get("tags", [])
                   if _is_sha1_hash(tag)]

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


def write_snapshot_tags(tags: list[str], output_path: str):
    """Writes the tags for the next snapshot into a file at output_path, one
    tag per line.
    """
    output_file = pathlib.Path(output_path)

    try:
        output_file.write_text("".join(f"{tag}\n" for tag in tags),
                               encoding="utf-8")
        logger.info("Snapshot tags written into '%s'", output_path)
    except:
        logger.error("Can't write snapshot tags.")
        raise


def read_snapshot_tags(input_path: str) -> list[str]:
    """Returns the tags written by write_snapshot_tags, or an empty list if
    the file does not exist.
    """
    try:
        lines = pathlib.Path(input_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return []

    return [line.strip() for line in lines.splitlines() if line.strip()]
