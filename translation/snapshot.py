"""Restore and back up translation snapshots.

Usage:
    python snapshot.py restore <snapshot_path> <target>
    python snapshot.py backup <snapshot_path> <tags_file>
"""
import sys
import logging
import pathlib

from translator import restic
from translator.mode import Mode, get_mode
from translator.snapshots import read_snapshot_tags


logger = logging.getLogger(__name__)


def _restore(snapshot_path: str, target: str):
    restic.restore_latest(snapshot_path, target)


def _backup(snapshot_path: str, tags_file: str):
    tags = read_snapshot_tags(tags_file)

    if not tags:
        logger.info("No snapshot tags in '%s', skipping backup.", tags_file)
        return

    if not pathlib.Path(snapshot_path).is_dir():
        logger.warning("'%s' is not a directory, skipping backup.",
                       snapshot_path)
        return

    if get_mode() is not Mode.TRANSLATE:
        logger.info("%s: not backing up '%s', tags would be: %s",
                    get_mode(), snapshot_path, ", ".join(tags))
        return

    restic.backup(snapshot_path, tags)


_COMMANDS = {
    "restore": _restore,
    "backup": _backup,
}


if __name__ == "__main__":
    try:
        command, *args = sys.argv[1:]
        _COMMANDS[command](*args)
    except (ValueError, KeyError, TypeError) as e:
        logger.error("Usage: %s {restore|backup} <snapshot_path> <arg>: %s",
                     sys.argv[0], str(e))

        raise
