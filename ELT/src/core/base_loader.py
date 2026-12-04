from abc import ABC, abstractmethod
import logging
import polars as pl


class BaseLoader(ABC):
    """Contrato para carga dos dados brutos no destino (L do ELT)."""

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def load(self, df: pl.DataFrame) -> None:
        """Grava o DataFrame bruto na camada raw do destino."""
        raise NotImplementedError
