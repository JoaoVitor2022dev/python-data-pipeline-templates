import logging
from dotenv import load_dotenv

from src.extracts.extract import CsvExtractor
from src.loaders.load import PostgresRawLoader
from src.transform.transform import SqlTransformer

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.FileHandler("elt.log"), logging.StreamHandler()],
)
logger = logging.getLogger("main")


def run_pipeline() -> None:
    # E - Extract: busca os dados brutos
    extractor = CsvExtractor("data/entrada.csv")
    df = extractor.extract()

    # L - Load: grava os dados brutos no schema raw
    loader = PostgresRawLoader(table="minha_tabela", if_exists="replace")
    loader.load(df)

    # T - Transform: roda os SQLs dentro do banco (raw -> staging -> marts)
    transformer = SqlTransformer(sql_dir="sql")
    transformer.transform()


if __name__ == "__main__":
    try:
        logger.info("Pipeline ELT iniciado")
        run_pipeline()
        logger.info("Pipeline ELT finalizado com sucesso")
    except Exception:
        logger.exception("Pipeline ELT falhou")
        raise
