import polars as pl
from src.core.base_extractor import BaseExtractor


class CsvExtractor(BaseExtractor):
    """Exemplo: extrai dados de um CSV sem alterar nada (dados brutos)."""

    def __init__(self, path: str):
        super().__init__()
        self.path = path

    def extract(self) -> pl.DataFrame:
        self.logger.info("Lendo arquivo %s", self.path)
        # infer_schema_length=0 lê todas as colunas como texto (String);
        # a tipagem é feita depois, no SQL.
        df = pl.read_csv(self.path, infer_schema_length=0)
        self.logger.info("%d linhas extraídas", df.height)
        return df
