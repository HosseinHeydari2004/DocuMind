from errors.error import CleaningError
from .base import BaseCleaner, CleanerType
import re
from __future__ import annotations


class DocxCleaner(BaseCleaner):
    def __init__(self):
        pass

    @staticmethod
    def _normalize_whitespace(text: str) -> str:
        text = re.sub(r'[\u00A0\u2000-\u200A\u202F\u205F\u3000]', ' ', text)
        text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)
        text = re.sub(r'[\u200B-\u200F\u202A-\u202E\u2060\uFEFF]', '', text)
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'[ \t]+$', '', text, flags=re.MULTILINE)
        return text

    @staticmethod
    def _normalize_structure(text: str) -> str:
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        text = re.sub(r'\n{2,}', '\n', text)
        text = text.strip()
        return text

    @staticmethod
    def _remove_blank_and_duplicates(text: str, sep: str = '\n') -> str:
        seen = set()
        result = []
        for line in text.split(sep):
            key = line.strip()
            if not key:
                continue
            if key in seen:
                continue
            seen.add(key)
            result.append(line)
        return sep.join(result)

    @staticmethod
    def _normalize_unicode_and_punct(text: str) -> str:
        import unicodedata
        text = unicodedata.normalize('NFC', text)
        punct_map = {
            '\u201c': '"', '\u201d': '"',  # " "
            '\u2018': "'", '\u2019': "'",  # ' '
            '\u2013': '-', '\u2014': '-',  # – —
            '\u2026': '...',  # …
            '\u00AB': '"', '\u00BB': '"',  # « »
        }
        for a, b in punct_map.items():
            text = text.replace(a, b)
        return text

    @property
    def get_cleaners(self) -> CleanerType:
        return [
            self._remove_blank_and_duplicates,
            self._normalize_whitespace,
            self._normalize_structure,
            self._normalize_unicode_and_punct,
        ]

    def clean(self, text: str) -> str:
        for cleaner in self.get_cleaners():
            try:
                text = cleaner(text)
            except Exception as e:
                raise CleaningError(f"Failed to clean {cleaner.__name__}: {e}")
        return text
