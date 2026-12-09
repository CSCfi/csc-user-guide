"""Stand-ins for the OpenAI translation and the cache writes in dry runs.
"""
import os
import re
import logging
import pathlib

from .classes import TranslationCache, FileIs


logger = logging.getLogger(__name__)

_FRONT_MATTER = re.compile(r"\A---[ \t]*\n.*?\n---[ \t]*\n", re.DOTALL)

_NOTICE = """!!! warning "Dry run"
    This page would have been translated into {lang_name} in this
    translation run. The original page is shown instead.

"""


def translate_markdown(content: str) -> str:
    """Returns 'content' with a visible dry-run notice after its front matter,
    without calling the OpenAI API.
    """
    notice = _NOTICE.format(lang_name=os.getenv("LANG_NAME", "the target "
                                                "language"))
    match = _FRONT_MATTER.match(content)
    split = match.end() if match else 0

    return f"{content[:split]}{notice}{content[split:].lstrip()}"


class ReadOnlyCache(TranslationCache):
    """Wraps a TranslationCache so that it can be read but not written.
    """
    def __init__(self, cache: TranslationCache):
        self.__cache = cache

    def query(self, docs_src: str) -> FileIs:
        return self.__cache.query(docs_src)

    def retrieve(self, docs_src: str, to_path: pathlib.Path) -> None:
        self.__cache.retrieve(docs_src, to_path)

    def store(self, docs_src: str, from_path: pathlib.Path) -> None:
        logger.info("Dry run: not caching '%s'.", docs_src)

    def dump(self, path) -> None:
        self.__cache.dump(path)

    @classmethod
    def clear_from_file(cls, path):
        logger.info("Dry run: not clearing cached objects listed in '%s'.",
                    path)
        return iter(())
