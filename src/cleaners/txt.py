import re

def normalize_whitespace(text: str)-> str:
    text = re.sub(r'[\u00A0\u2000-\u200A\u202F\u205F\u3000]', ' ', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'[ \t]+$', '', text, flags=re.MULTILINE)
    return text

def remove_invisible(text: str) -> str:
    text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)
    text = re.sub(r'[\u200B-\u200F\u202A-\u202E\u2060\uFEFF]', '', text)
    text = re.sub(r'\x1B\[[0-9;]*[A-Za-z]', '', text)
    return text

def normalize_newlines(text: str) -> str:
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text

def trim_structure(text: str) -> str:
    text = re.sub(r'^[ \t]+$', '', text, flags=re.MULTILINE)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def normalize_unicode(text: str) -> str:
    import unicodedata
    return unicodedata.normalize('NFC', text)

