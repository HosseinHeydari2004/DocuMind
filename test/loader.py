from langsmith.resources.annotation_queues import items


def test_pdf_loader(path):
    from src.loaders.pdf import PDFLoader
    loader = PDFLoader()
    return loader.load(path)

if __name__ == '__main__':
    loaded = test_pdf_loader(
        path=r"D:\AI Source\Rag_torurial\data\pdf1.pdf"
    )
    for item in loaded[0]:
        print(item)
        print()
        print("_" * 80)

