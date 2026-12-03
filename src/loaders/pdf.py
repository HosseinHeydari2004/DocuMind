import uuid
from pathlib import Path
from typing import List
from src.errors.loader import LoadedError
from langchain_community.document_loaders import PyMuPDFLoader

from schema.loader import LoadedDocument
from .base import BaseLoader


class PDFLoader(BaseLoader):
    """PDFLoader class"""

    def __init__(self):
        pass

    def load(self, path: Path | str) -> List[LoadedDocument]:
        try:
            loader = PyMuPDFLoader(
                file_path=path
            )
            raw_document = loader.load()
            return [
                LoadedDocument(
                    text=doc.page_content,
                    section_title=doc.metadata.get("title", ""),
                    page_number=doc.metadata.get("page", None),
                    document_id=str(uuid.uuid4()).split("-")[0],
                    file_name=doc.metadata.get("file_name", None) or Path(path).name,
                    file_type=doc.metadata.get("file_type", None) or "pdf"

                )
                for doc in raw_document
            ]
        except Exception as e:
            raise LoadedError(f"Failed to load PDF: '{path}'") from e


