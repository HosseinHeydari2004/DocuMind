def test_pdf_loader(path):
    from src.loaders.pdf import PDFLoader
    loader = PDFLoader()
    return loader.load(path)


def test_markdown_loader(path):
    from src.loaders.markdown import MarkdownLoader
    loader = MarkdownLoader()
    return loader.load(path)


if __name__ == '__main__':
    path = r"D:\AI Source\Rag_torurial\README.md"
    print(
        test_markdown_loader(path)
    )
