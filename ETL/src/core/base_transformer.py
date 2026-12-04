from abc import ABC, abstractmethod
import logging
import polars as pl


class BaseTransformer(ABC):
    """Contrato para qualquer transformação de dados."""

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def transform(self, df: pl.DataFrame) -> pl.DataFrame:
        """Recebe um DataFrame, limpa/transforma e devolve outro."""
        raise NotImplementedError
