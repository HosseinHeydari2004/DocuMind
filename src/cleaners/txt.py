import re
from typing import Callable

from errors.error import CleaningError
from .base import BaseCleaner, CleanerType


class TXTCleaner(BaseCleaner):

    def __init__(self, ) -> None:
        pass

    @staticmethod
    def normalize_whitespace(text: str) -> str:
        text = re.sub(r'[\u00A0\u2000-\u200A\u202F\u205F\u3000]', ' ', text)
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'[ \t]+$', '', text, flags=re.MULTILINE)
        return text

    @staticmethod
    def _remove_invisible(text: str) -> str:
        text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)
        text = re.sub(r'[\u200B-\u200F\u202A-\u202E\u2060\uFEFF]', '', text)
        text = re.sub(r'\x1B\[[0-9;]*[A-Za-z]', '', text)
        return text

    @staticmethod
    def _normalize_newlines(text: str) -> str:
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text

    @staticmethod
    def _trim_structure(text: str) -> str:
        text = re.sub(r'^[ \t]+$', '', text, flags=re.MULTILINE)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()

    @staticmethod
    def _normalize_unicode(text: str) -> str:
        import unicodedata
        return unicodedata.normalize('NFC', text)

    @property
    def get_cleaners(self) -> CleanerType:
        return [
            self.normalize_whitespace,
            self._remove_invisible,
            self._normalize_newlines,
            self._trim_structure,
            self._normalize_unicode
        ]

    def clean(self, text: str) -> str:
        for cleaner in self.get_cleaners():
            try:
                text = cleaner(text)
            except Exception as e:
                raise CleaningError(f"Failed to clean {cleaner.__name__}: {e}")
        return text
