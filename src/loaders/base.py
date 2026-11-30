from abc import ABC, abstractmethod
from ..schema.loader import LoadedDocument
from pathlib import Path


class BaseLoader(ABC):
    """base loader class for all loaders"""

    @abstractmethod
    def load(self, path: Path | str) -> LoadedDocument:
        raise NotImplementedError
