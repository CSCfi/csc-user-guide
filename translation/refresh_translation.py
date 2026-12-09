"""Refresh stale translation.

Usage:
    python refresh_translation.py <dest_dir> <snapshot_tags_path> <cache_dump_path>
"""
import sys
import logging

from translator.refresh import refresh


logger = logging.getLogger(__name__)


if __name__ == "__main__":
    try:
        refresh(sys.argv[1], sys.argv[2], sys.argv[3])
    except IndexError as e:
        logger.error("Error reading command-line arguments: %s", str(e))

        raise
