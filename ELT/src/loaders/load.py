import os
import polars as pl
from sqlalchemy import create_engine, text
from src.core.base_loader import BaseLoader


def get_uri(driver: str = "postgresql") -> str:
    return (
        f"{driver}://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )


def get_engine():
    """Engine SQLAlchemy, usado para criar schemas e rodar os SQLs."""
    return create_engine(get_uri("postgresql+psycopg2"))


class PostgresRawLoader(BaseLoader):
    """Carrega o DataFrame Polars bruto em uma tabela do schema 'raw' (via ADBC)."""

    def __init__(self, table: str, schema: str = "raw", if_exists: str = "append"):
        super().__init__()
        self.table = table
        self.schema = schema
        self.if_exists = if_exists  # "append", "replace" ou "fail"

    def load(self, df: pl.DataFrame) -> None:
        with get_engine().begin() as conn:
            conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {self.schema}"))
        self.logger.info("Gravando %d linhas em %s.%s", df.height, self.schema, self.table)
        df.write_database(
            table_name=f"{self.schema}.{self.table}",
            connection=get_uri(),
            if_table_exists=self.if_exists,
            engine="adbc",
        )
