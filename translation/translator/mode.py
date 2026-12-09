"""Translator run modes, selected with the TRANSLATOR_MODE environment
variable.
"""
import os
import enum
import logging


logger = logging.getLogger(__name__)


class Mode(enum.StrEnum):
    """What a translation run is allowed to do.

    TRANSLATE: translate with the OpenAI API, write to the Swift cache and
        back up to restic.
    DRY_RUN: run the translator without the OpenAI API, writing the source
        page with a notice instead of a translation. Nothing is written to the
        Swift cache or to restic.
    RESTORE_ONLY: only restore the latest snapshot, nothing is translated.
    """
    TRANSLATE = "translate"
    DRY_RUN = "dry-run"
    RESTORE_ONLY = "restore-only"


def get_mode() -> Mode:
    """Returns the mode set in TRANSLATOR_MODE, defaulting to TRANSLATE.
    Raises ValueError for an unknown mode.
    """
    value = os.getenv("TRANSLATOR_MODE", "").strip()

    try:
        return Mode(value or Mode.TRANSLATE)
    except ValueError:
        logger.error("Unknown TRANSLATOR_MODE '%s', expected one of: %s",
                     value, ", ".join(Mode))
        raise
