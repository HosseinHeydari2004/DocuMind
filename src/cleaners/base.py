from abc import ABC, abstractmethod
from typing import Callable

CleanerType = Callable[[str], str]

class BaseCleaner(ABC):

    @abstractmethod
    def clean(self, text: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_cleaners(self) -> CleanerType:
        raise NotImplementedError
