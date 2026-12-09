"""Clear translation cache.

Usage:
    python clear_cache.py <cached_objs_path>
"""
import sys
import logging

from translator.persistence import clear_cache


logger = logging.getLogger(__name__)


if __name__ == "__main__":
    try:
        clear_cache(sys.argv[1])
    except IndexError as e:
        logger.error("Error reading command-line arguments: %s", str(e))

        raise
