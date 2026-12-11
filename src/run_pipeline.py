import logging
from src.ingest.ingest_siade import download_siade
from src.transform.clean_bronze import cleanup_bronze
from src.transform.transform_siade_silver import transform_siade_to_silver

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

def main():
    logger.info("=== Iniciando Pipeline SIADE ===")
    bronze_file = download_siade()
    cleanup_bronze(retention_files=12)
    silver_file = transform_siade_to_silver(bronze_file)
    logger.info(f"Silver gerada: {silver_file.name}")
    logger.info("=== Pipeline finalizado com sucesso ===")

if __name__ == "__main__":
    main()