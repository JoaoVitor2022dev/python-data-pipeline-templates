import polars as pl
from src.core.base_extractor import BaseExtractor


class CsvExtractor(BaseExtractor):
    """Exemplo: extrai dados de um arquivo CSV."""

    def __init__(self, path: str):
        super().__init__()
        self.path = path

    def extract(self) -> pl.DataFrame:
        self.logger.info("Lendo arquivo %s", self.path)
        df = pl.read_csv(self.path)
        self.logger.info("%d linhas extraídas", df.height)
        return df
