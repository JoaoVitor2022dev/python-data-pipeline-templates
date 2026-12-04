from abc import ABC, abstractmethod
import logging


class BaseTransformer(ABC):
    """Contrato para transformações executadas DENTRO do banco (T do ELT)."""

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def transform(self) -> None:
        """Executa as transformações (SQL) diretamente no banco de dados."""
        raise NotImplementedError
