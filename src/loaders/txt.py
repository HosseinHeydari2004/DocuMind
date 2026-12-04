from pathlib import Path
from .base import BaseLoader
import uuid
from src.schema.loader import LoadedDocument
from src.errors.loader import LoadedError
from langchain_community.document_loaders import TextLoader

class TXTLoader(BaseLoader):
    def __init(self):
        pass

    def load(self, path: Path | str) -> LoadedDocument:
        try:
            loader = TextLoader(file_path=path, autodetect_encoding=True)
            raw_document = loader.load()
            return [
                LoadedDocument(
                    text=doc.page_content,
                    section_title=doc.metadata.get("title", ""),
                    page_number=doc.metadata.get("page", None),
                    document_id=str(uuid.uuid4()).split("-")[0],
                    file_name=doc.metadata.get("file_name", "") or Path(path).name,
                    file_type=doc.metadata.get("file_type", "") or "txt"
                )
                for doc in raw_document
            ]
        except Exception as e:
            raise LoadedError(f"Failed to load {path}") from e