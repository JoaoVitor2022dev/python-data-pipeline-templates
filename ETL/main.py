import logging
from dotenv import load_dotenv

from src.extracts.extract import CsvExtractor
from src.transform.transform import DefaultTransformer
from src.loaders.load import PostgresLoader

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.FileHandler("etl.log"), logging.StreamHandler()],
)
logger = logging.getLogger("main")


def run_pipeline() -> None:
    extractor = CsvExtractor("data/entrada.csv")
    transformer = DefaultTransformer()
    loader = PostgresLoader(table="minha_tabela")

    df = extractor.extract()
    df = transformer.transform(df)
    loader.load(df)


if __name__ == "__main__":
    try:
        logger.info("Pipeline iniciado")
        run_pipeline()
        logger.info("Pipeline finalizado com sucesso")
    except Exception:
        logger.exception("Pipeline falhou")
        raise
