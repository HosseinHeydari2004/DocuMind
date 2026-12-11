from typing import Callable

from errors.error import CleaningError
from .base import BaseCleaner, CleanerType
import re
from collections import Counter


class PDFCleaner(BaseCleaner):
    def __init__(self) -> None:
        pass

    @staticmethod
    def _normalize_unicode(text: str) -> str:
        import unicodedata
        return unicodedata.normalize("NFC", text)

    @staticmethod
    def _remove_extra_spaces(text: str) -> str:
        return re.sub(r"[ \t]+", " ", text).strip()

    @staticmethod
    def _remove_empty_lines(text: str) -> str:
        return re.sub(r"\n(?:[ \t]*\n){2,}", "\n\n", text)

    @staticmethod
    def _remove_duplicate_lines(text: str) -> str:
        lines = text.splitlines()
        result = []

        for line in lines:
            if not result or line.strip() != result[-1].strip():
                result.append(line)

        return "\n".join(result)

    @staticmethod
    def _fix_broken_words(text: str) -> str:
        return re.sub(
            r"([a-zA-Z])-\n[ \t]*([a-z])",
            r"\1\2",
            text
        )

    @staticmethod
    def remove_headers_footers(
            text: str,
            threshold: float = 0.6
    ) -> str:

        pages = text.split("\f")

        if len(pages) < 3:
            return text

        counter = Counter()

        for page in pages:
            lines = [
                line.strip()
                for line in page.splitlines()
                if line.strip()
            ]

            candidates = set(lines[:2] + lines[-2:])
            counter.update(candidates)

        repeated = {
            line
            for line, count in counter.items()
            if count / len(pages) >= threshold
        }

        cleaned_pages = []

        for page in pages:
            lines = page.splitlines()

            indices = [
                i for i, line in enumerate(lines)
                if line.strip()
            ]

            edges = set(indices[:2] + indices[-2:])

            cleaned = [
                line for i, line in enumerate(lines)
                if not (i in edges and line.strip() in repeated)
            ]

            cleaned_pages.append("\n".join(cleaned))

        return "\f".join(cleaned_pages)

    @property
    def get_cleaners(self) -> CleanerType:
        return [
            self._normalize_unicode,
            self._fix_broken_words,
            self._remove_extra_spaces,
            self._remove_empty_lines,
            self._remove_duplicate_lines,
            self._remove_headers_footers,
        ]

    def clean(self, text: str) -> str:
        for cleaner in self.get_cleaners:
            try:
                text = cleaner(text)
            except Exception as e:
                raise CleaningError(f"Failed to clean {cleaner.__name__}: {e}")
        return text
