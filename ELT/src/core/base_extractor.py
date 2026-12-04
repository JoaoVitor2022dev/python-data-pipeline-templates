from abc import ABC, abstractmethod
import logging
import polars as pl


class BaseExtractor(ABC):
    """Contrato para qualquer extração de dados (E do ELT)."""

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def extract(self) -> pl.DataFrame:
        """Busca os dados na fonte, SEM transformar, e devolve um DataFrame Polars."""
        raise NotImplementedError
