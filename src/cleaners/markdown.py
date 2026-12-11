import re

from src.errors.error import CleaningError
from .base import BaseCleaner, CleanerType


class MarkdownCleaner(BaseCleaner):

    @staticmethod
    def _remove_images(text: str) -> str:
        return re.sub(
            r"!\[([^\]]*)\]\([^)\n]*\)",
            r"\1",
            text
        )

    @staticmethod
    def _clean_links(text: str) -> str:
        return re.sub(
            r"(?<!!)\[([^\]]+)\]\([^)\n]*\)",
            r"\1",
            text
        )

    @staticmethod
    def _remove_code_blocks(text: str) -> str:
        return re.sub(
            r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$",
            "",
            text
        )

    @staticmethod
    def _remove_html_comments(text: str) -> str:
        return re.sub(
            r"<!--.*?-->",
            "",
            text,
            flags=re.DOTALL
        )

    @staticmethod
    def _remove_front_matter(text: str) -> str:
        return re.sub(
            r"\A\ufeff?---[ \t]*\r?\n.*?^---[ \t]*(?:\r?\n|$)",
            "",
            text,
            count=1,
            flags=re.DOTALL | re.MULTILINE
        )

    @property
    def get_cleaners(self) -> list[CleanerType]:
        return [
            self._remove_front_matter,
            self._remove_code_blocks,
            self._remove_html_comments,
            self._remove_images,
            self._clean_links
        ]

    def clean(self, text: str) -> str:
        for cleaner in self.get_cleaners:
            try:
                text = cleaner(text)
            except Exception as e:
                raise CleaningError(
                    f"Failed to execute {cleaner.__name__}: {e}"
                ) from e

        return text