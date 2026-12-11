import pandas as pd
from pathlib import Path
from datetime import datetime
import logging
from src.utils.paths import BRONZE_SIADE, SILVER_SIADE

logger = logging.getLogger(__name__)

def _parse_brazilian_number(value) -> float | None:
    """Covertendo números do pabrão brasileiro para float."""
    if pd.isna(value) or value == "":
        return None

    if isinstance(value, (int, float)):
        return float(value)
    
    cleaned = str(value).strip().replace(".", "").replace(",", ".")
    
    try:
        return float(cleaned)
    except ValueError:
        return None

def transform_siade_to_silver(bronze_file: Path | None = None) -> Path:
    if bronze_file is None:
        files = sorted(BRONZE_SIADE.glob("siade_movimentacao_*.csv"), reverse=True)
        if not files:
            raise FileNotFoundError("Nenhum arquivo encontrado na Bronze.")
        bronze_file = files[0]

    logger.info(f"Lendo arquivo Bronze: {bronze_file.name}")

    df = pd.read_csv(
        bronze_file,
        sep=";",
        encoding="latin1",
        dtype=str
    )
    logger.info(f"Shape original: {df.shape}")

    # Padronização de nomes
    column_mapping = {
        "Mes_Ano": "mes_ano",
        "Ferrovia": "ferrovia",
        "Mercadoria_ANTT": "mercadoria",
        "Estacao_Origem": "estacao_origem",
        "UF_Origem": "uf_origem",
        "Estacao_Destino": "estacao_destino",
        "UF_Destino": "uf_destino",
        "TU": "tu",
        "TKU": "tku"
    }
    df = df.rename(columns=column_mapping)

    # Conversão de tipos
    df["data_referencia"] = pd.to_datetime(
        df["mes_ano"], format="%m/%Y", errors="coerce"
    )
    df["tu"] = df["tu"].apply(_parse_brazilian_number)
    df["tku"] = df["tku"].apply(_parse_brazilian_number)

    # Limpeza do texto
    text_cols = ["ferrovia", "mercadoria", "estacao_origem",
                 "uf_origem", "estacao_destino", "uf_destino"]
    for col in text_cols:
        df[col] = df[col].str.strip().str.upper()

    # Auditoria
    df["data_ingestao"] = datetime.now()
    df["arquivo_origem"] = bronze_file.name
    df["camada"] = "silver"

    final_columns = [
        "data_referencia", "mes_ano", "ferrovia", "mercadoria",
        "estacao_origem", "uf_origem", "estacao_destino", "uf_destino",
        "tu", "tku", "data_ingestao", "arquivo_origem", "camada"
    ]
    df = df[final_columns]

    # Remove linhas com data invalida
    before = len(df)
    df = df.dropna (subset=["data_referencia"])
    after = len(df)
    if before != after:
        logger.warning(f"Removidas {before - after} linhas com data inválida.")

    output_file = SILVER_SIADE / f"siade_silver_{datetime.now()
                                    .strftime('%Y%m%d_%H%M%S')}.parquet"
    
    df.to_parquet(
        output_file,
        engine="pyarrow",
        index=False,
        compression="snappy"
        )
    
    logger.info(f"Silver salva em: {output_file}")
    logger.info(f"Shape final {df.shape}")

    return output_file

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    transform_siade_to_silver()
