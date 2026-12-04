import os
import polars as pl
from src.core.base_loader import BaseLoader


def get_uri() -> str:
    return (
        f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )


class PostgresLoader(BaseLoader):
    """Carrega o DataFrame Polars em uma tabela PostgreSQL (via ADBC)."""

    def __init__(self, table: str, if_exists: str = "append"):
        super().__init__()
        self.table = table
        self.if_exists = if_exists  # "append", "replace" ou "fail"

    def load(self, df: pl.DataFrame) -> None:
        self.logger.info("Gravando %d linhas em '%s'", df.height, self.table)
        df.write_database(
            table_name=self.table,
            connection=get_uri(),
            if_table_exists=self.if_exists,
            engine="adbc",
        )
