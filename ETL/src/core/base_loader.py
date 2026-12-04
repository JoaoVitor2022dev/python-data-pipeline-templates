from abc import ABC, abstractmethod
import logging
import polars as pl


class BaseLoader(ABC):
    """Contrato para qualquer carga de dados."""

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def load(self, df: pl.DataFrame) -> None:
        """Grava o DataFrame no destino."""
        raise NotImplementedError
