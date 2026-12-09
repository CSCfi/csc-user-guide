"""Thin wrapper around the git CLI for sparse, blobless clones.

Ports clone_repo, sparse_checkout and get_config from
scripts/sparse-clone.bash. The git CLI is used rather than GitPython for
partial clones and sparse checkouts.
"""
import os
import shutil
import logging
import pathlib
import subprocess
from collections.abc import Iterable


logger = logging.getLogger(__name__)


def _run(args: list[str]) -> None:
    """Runs git with 'args'. Raises CalledProcessError on failure.
    """
    logger.debug("Running git %s", " ".join(args))
    subprocess.run(["git", *args], check=True)


def clone(host: str, org: str, name: str, path: str | os.PathLike) -> None:
    """Clones https://<host>/<org>/<name>.git into 'path' without blobs and
    without checking out a working tree.
    """
    _run(["clone",
          "--filter=blob:none",
          "--no-checkout",
          f"https://{host}/{org}/{name}.git",
          str(path)])


def sparse_checkout(branch: str,
                    path: str | os.PathLike,
                    patterns: Iterable[str]) -> None:
    """Checks out 'branch' in the clone at 'path', limited to 'patterns'
    (non-cone mode, gitignore syntax).
    """
    _run(["-C", str(path), "sparse-checkout", "init", "--no-cone"])
    _run(["-C", str(path), "sparse-checkout", "set", *patterns])
    _run(["-C", str(path), "checkout", branch])


def get_config(files: Iterable[str],
               clone_path: str | os.PathLike,
               dest: str | os.PathLike,
               *,
               host: str,
               org: str,
               name: str,
               config_branch: str | None = None) -> None:
    """Copies the repository-relative 'files' into 'dest', flattened to their
    base names.

    The files are taken from the clone at 'clone_path', or, if
    'config_branch' is set, from a separate sparse clone of that branch next
    to it, at '<clone_path>-config'.
    """
    files = list(files)
    source = pathlib.Path(str(clone_path).rstrip("/") or "/")

    if config_branch:
        source = source.with_name(f"{source.name}-config")
        clone(host, org, name, source)
        sparse_checkout(config_branch, source, [f"/{f}" for f in files])

    for f in files:
        copied = shutil.copy(source / f, dest, follow_symlinks=False)
        logger.info("Copied config file '%s' to '%s'.", source / f, copied)
