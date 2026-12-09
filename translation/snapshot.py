"""Restore and back up translation snapshots.

Usage:
    python snapshot.py restore <snapshot_path> <target>
    python snapshot.py backup <snapshot_path> <tags_file>
"""
import sys
import logging

from translator.snapshots import restore_snapshot, backup_snapshot


logger = logging.getLogger(__name__)

_COMMANDS = {
    "restore": restore_snapshot,
    "backup": backup_snapshot,
}


if __name__ == "__main__":
    try:
        command, *args = sys.argv[1:]
        _COMMANDS[command](*args)
    except (ValueError, KeyError, TypeError) as e:
        logger.error("Usage: %s {restore|backup} <snapshot_path> <arg>: %s",
                     sys.argv[0], str(e))

        raise
