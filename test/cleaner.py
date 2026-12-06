from src.loaders.txt import TXTLoader
from src.cleaners.txt import (
    normalize_whitespace, normalize_newlines,
    normalize_unicode, remove_invisible,
    trim_structure
)

loader = TXTLoader()
loaded = loader.load(
    path=r"C:\Users\hosse\OneDrive\Desktop\New Text Document.txt"
)

text :str = ""

for element in loaded:
    text = element.text
    for cleaner in (
            normalize_whitespace,
            normalize_newlines,
            normalize_unicode,
            remove_invisible,
            trim_structure):
        text = cleaner(text)

print(text)