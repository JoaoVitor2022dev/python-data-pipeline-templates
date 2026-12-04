from pathlib import Path
from sqlalchemy import text
from src.core.base_transformer import BaseTransformer
from src.loaders.load import get_engine


class SqlTransformer(BaseTransformer):
    """Executa, em ordem alfabética, todos os arquivos .sql da pasta sql/."""

    def __init__(self, sql_dir: str = "sql"):
        super().__init__()
        self.sql_dir = Path(sql_dir)
        self.engine = get_engine()

    def transform(self) -> None:
        files = sorted(self.sql_dir.glob("*.sql"))
        if not files:
            self.logger.warning("Nenhum arquivo .sql encontrado em %s", self.sql_dir)
            return
        for file in files:
            self.logger.info("Executando %s", file.name)
            with self.engine.begin() as conn:  # transação por arquivo
                conn.execute(text(file.read_text(encoding="utf-8")))
