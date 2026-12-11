from pathlib import Path
import logging
from src.utils.paths import BRONZE_SIADE

logger = logging.getLogger(__name__)

def cleanup_bronze(retention_files: int = 24) -> None:
    """
    Mantém apenas os arquivos mais recentes na pasta bronze/siade/. 
    """
    files = sorted(
        BRONZE_SIADE.glob("siade_movimentacao_*.csv"),
        key=lambda f: f.stat().st_mtime,
        reverse=True
    )

    if len(files) <= retention_files:
        logger.info(f"Bronze com {len(files)} arquivo(s). \
                     Nenhuma limpeza necessária.")
        return

    files_to_delete = files[retention_files:]
    logger.info(f"Removendo {len(files_to_delete)} \
                arquivos(s) antigos da Bronze...")

    for f in files_to_delete:
        f.unlink()
        logger.info(f" -> Removido: {f.name}")

    logger.info("Limpeza da Bronze concluída.")