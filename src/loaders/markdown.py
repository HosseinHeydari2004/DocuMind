from pathlib import Path
from typing import List
from src.schema.loader import LoadedDocument
import uuid
from src.errors.loader import LoadedError
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from .base import BaseLoader


class MarkdownLoader(BaseLoader):
    def __init__(self):
        pass

    def load(self, path: Path | str) -> List[LoadedDocument]:
        try:
            loader = UnstructuredMarkdownLoader(file_path=path, include_page_breaks=True)
            raw_documents = loader.load()
            return [
                LoadedDocument(
                    text=doc.page_content,
                    section_title=doc.metadata.get("title", ""),
                    page_number=doc.metadata.get("page", None),
                    document_id=str(uuid.uuid4()).split("-")[0],
                    file_name=doc.metadata.get("file_name", "") or Path(path).name,
                    file_type=doc.metadata.get("file_type", "") or "md",
                )
                for doc in raw_documents
            ]
        except Exception as e:
            raise LoadedError(f"Error loading {path}") from e
