from pathlib import Path
from .base import BaseLoader
from typing import List
import uuid
from langchain_community.document_loaders import UnstructuredWordDocumentLoader
from src.schema.loader import LoadedDocument
from src.errors.loader import LoadedError

class DOCXLoader(BaseLoader):
    def __init__(self):
        pass

    def load(self, path: Path | str) -> List[LoadedDocument]:
        try:

            loader = UnstructuredWordDocumentLoader(path)
            raw_documents = loader.load()
            return [
                LoadedDocument(
                    text=doc.page_content,
                    section_title=doc.metadata.get("title", ""),
                    page_number=doc.metadata.get("page", None),
                    document_id=str(uuid.uuid4()).split("-")[0],
                    file_name=doc.metadata.get("file_name", "") or Path(path).name,
                    file_type=doc.metadata.get("file_type", "") or "docx",
                )
                for doc in raw_documents
            ]
        except Exception as e:
            raise LoadedError(f"Failed to load {path}") from e