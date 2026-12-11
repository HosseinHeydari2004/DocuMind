from src.loaders.markdown import MarkdownLoader
from src.cleaners.markdown import MarkdownCleaner

loader = MarkdownLoader()
loaded = loader.load(
    path=r"C:\Users\hosse\Downloads\README (2).md"
)
print(loaded[0].text)

# cleaner = MarkdownCleaner()
#
# text: str | None = ""

# for element in loaded:
#     text = cleaner.clean(text=element.text)
#
# print(text)
