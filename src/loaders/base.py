from abc import ABC, abstractmethod
from ..schema.loader import Document
from pathlib import Path


class BaseLoader(ABC):
    """base loader class for all loaders"""

    @abstractmethod
    def load(self, path: Path | str) -> list[Document]:
        raise NotImplementedError
