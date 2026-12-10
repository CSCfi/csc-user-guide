"""Refresh stale translation.

Reads LANG_CODE, LANG_NAME and DOCS_DIR, and optionally FORCE_OVERRIDE_PATH
and TRANSLATOR_MODE, from the environment when imported.
"""
import os
import logging
import pathlib
from itertools import chain
from typing import NamedTuple

from git import Repo

from .utils import (get_forced_filepaths,
                    get_override_forces,
                    check_environment,
                    md_filter)
from .snapshots import find_commit_sha, applied_force_tags
from . import restic
from .persistence import FileCache
from .classes import TranslationCache
from .pages import Translations
from .mode import Mode, get_mode


logger = logging.getLogger(__name__)

try:
    check_environment("LANG_CODE",
                      "LANG_NAME",
                      "DOCS_DIR")

    DOCS_DIR = os.getenv("DOCS_DIR")
    LANG_CODE = os.getenv("LANG_CODE")
    LANG_NAME = os.getenv("LANG_NAME")
    FORCE_OVERRIDE_PATH = os.getenv("FORCE_OVERRIDE_PATH")
    MODE = get_mode()
except:
    logger.error("Failed to initialize translator.")
    raise


class RefreshResult(NamedTuple):
    """What the rest of the run needs from a refresh.

    tags: the tags for the next snapshot, empty if nothing was translated.
    cache: the translation cache used in the run, to be cleared after the
        snapshot has been backed up.
    """
    tags: list[str]
    cache: TranslationCache


def _translator_and_cache(repo_path: pathlib.Path):
    """Returns the translation function and the cache for the mode. The
    OpenAI client is only imported, and its API key only required, when
    actually translating.
    """
    if MODE is Mode.DRY_RUN:
        from .dryrun import translate_markdown, ReadOnlyCache

        logger.info("Dry run: pages are not translated or cached.")
        return translate_markdown, ReadOnlyCache(FileCache(repo_path))

    from .api import translate_markdown

    return translate_markdown, FileCache(repo_path)


def refresh(dest_dir: pathlib.Path,
            clone_path: pathlib.Path,
            snapshot_path: str) -> RefreshResult | None:
    """Translates the pages of the docs clone at 'clone_path' changed or
    forced since the latest snapshot of 'snapshot_path' into 'dest_dir'.
    Returns None in RESTORE_ONLY mode, where nothing is translated.
    """
    if MODE is Mode.RESTORE_ONLY:
        logger.info("Restore only: skipping translation.")
        return None

    repo_path = pathlib.Path(clone_path)
    translate_markdown, cache = _translator_and_cache(repo_path)
    repo = Repo(repo_path)

    head_commit_sha = repo.head.commit.hexsha
    head_tree = repo.head.commit.tree[DOCS_DIR]
    snapshots = restic.snapshots(snapshot_path)
    latest_commit_sha = find_commit_sha(snapshots)
    latest_tree = repo.commit(latest_commit_sha).tree[DOCS_DIR]

    logger.info("Handling diff %s...%s.",
                latest_commit_sha,
                head_commit_sha)

    translations = Translations(repo_path / DOCS_DIR,
                                pathlib.Path(dest_dir),
                                cache)

    forced = get_forced_filepaths(repo,
                                  latest_commit_sha,
                                  head_commit_sha,
                                  LANG_CODE)
    override_forced, override_tags = \
        get_override_forces(FORCE_OVERRIDE_PATH,
                            applied_force_tags(snapshots),
                            LANG_CODE)
    diff_index = filter(md_filter, latest_tree.diff(head_tree))

    translations.include(*chain(forced, override_forced, diff_index))

    for page in translations.pending:
        page.pending_operation()

    n_pages = len(translations)
    logger.info("%s pages to translate.",
                "No" if n_pages < 1 else str(n_pages))

    for page in translations:
        logger.info("Translating '%s' to '%s'...", page.path, LANG_NAME)
        result = translate_markdown(page.original)
        page.write_translation(result)

    tags = ([] if translations.is_empty
            else [head_commit_sha, *override_tags])

    return RefreshResult(tags=tags, cache=cache)
