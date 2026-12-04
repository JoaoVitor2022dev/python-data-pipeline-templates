import polars as pl
from src.core.base_transformer import BaseTransformer


class DefaultTransformer(BaseTransformer):
    """Exemplo: padroniza colunas e remove duplicados/linhas vazias."""

    def transform(self, df: pl.DataFrame) -> pl.DataFrame:
        df = df.rename({c: c.strip().lower().replace(" ", "_") for c in df.columns})
        df = df.unique(maintain_order=True)
        df = df.filter(~pl.all_horizontal(pl.all().is_null()))
        self.logger.info("%d linhas após transformação", df.height)
        return df
