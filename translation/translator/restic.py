"""Thin wrapper around the restic binary.

Relies on the restic configuration (RESTIC_REPOSITORY, RESTIC_PASSWORD,
RESTIC_HOST, OS_*) being present in the environment.

Outside the translate mode, the read-only commands run with --no-lock so that
they write nothing to the repository. Otherwise a failed unlock (e.g. a Swift
401) would leave a stale lock behind from a run that should not have touched
the repository at all.
"""
import json
import logging
import subprocess
from collections.abc import Iterable

from .mode import Mode, get_mode


logger = logging.getLogger(__name__)


def _run(args: list[str],
         *,
         cwd: str | None = None,
         capture: bool = False) -> str | None:
    """Runs restic with 'args'. Raises CalledProcessError on failure. Returns
    stdout if 'capture' is set, otherwise output goes to the job log.
    """
    logger.debug("Running restic %s", " ".join(args))
    result = subprocess.run(["restic", *args],
                            cwd=cwd,
                            check=True,
                            text=True,
                            stdout=subprocess.PIPE if capture else None)

    return result.stdout if capture else None


def _lock_args() -> list[str]:
    """Returns ['--no-lock'] unless running in the translate mode.
    """
    return [] if get_mode() is Mode.TRANSLATE else ["--no-lock"]


def snapshots(path: str) -> list[dict]:
    """Returns the metadata of the snapshots containing 'path'.
    """
    output = _run([*_lock_args(), "--json", "snapshots", "--path", path], capture=True)

    return json.loads(output or "[]") or []


def restore_latest(path: str, target: str) -> None:
    """Restores the latest snapshot containing 'path' into 'target'.
    """
    _run([*_lock_args(),
          "restore",
          "--exclude-xattr", "*",
          "--path", path,
          "--target", target,
          "latest"])


def backup(source_dir: str, tags: Iterable[str]) -> None:
    """Backs up the Markdown files in 'source_dir' with 'tags'.
    """
    tag_args = [arg for tag in tags for arg in ("--tag", tag)]

    _run(["backup",
          *tag_args,
          "--exclude", ".*",
          "--iexclude", "* !*.md",
          "./"],
         cwd=source_dir)
