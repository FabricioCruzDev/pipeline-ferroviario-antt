import os
import requests
from pathlib import Path
from datetime import datetime
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

BRONZE_PATH = BASE_DIR / "data" / "bronze" / "siade"
BRONZE_PATH.mkdir(parents=True, exist_ok=True)


SIADE_CSV_URL = os.getenv("SIADE_CSV_URL")


def download_siade(url: str = None) -> Path:
    """
    Baixa e salva o arquivo CSV do SIADE, adiciona um timestamp.
    Se não passar URL, assume que o arquivo já foi baixado manualmente.
    """
    if url is None:
        url = SIADE_CSV_URL

    if not url:
        raise ValueError("URL do SIADE não encontrada. Verifique o arquivo .env")
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"siade_movimentacao_{timestamp}.csv"
    filepath = BRONZE_PATH / filename

    if url:
        print(f"Baixando dados do SIADE de: {url}")
        response = requests.get(url, timeout=120)
        response.raise_for_status()

        with open(filepath, "wb") as f:
            f.write(response.content)
        print(f"Arquivo salvo em: {filepath}")
    else:
        print("Nenhuma URL fornecida. Coloque o CSV manualmente na pasta bronze/siade/")

        # procura arquvo mais recente
        files = sorted(BRONZE_PATH.glob("siade_movimentacao_*.csv"), reverse=True)
        if not files:
            raise FileNotFoundError("Nenhum arquivo SIADE encontrado na camada Bronze.")
        filepath = files[0]
        print(f"Usando arquivo existente: {filepath.name}")

    return filepath

def load_bronze(filepath: Path = None) -> pd.DataFrame:
    """
        Carrega o arquivo
    """
    if filepath is None:
        files = sorted(BRONZE_PATH.glob("siade_movimentacao_*.csv"), reverse=True)
        if not files:
            raise FileNotFoundError("Nenhum arquivo SIADE encontrado na camada Bronze.")
        filepath = files[0]

    print(f"Carregando arquivo: {filepath.name}")

    df = pd.read_csv(
        filepath,
        sep=(";"),
        encoding="latin1",
        dtype=str
    )

    return df

if __name__ == "__main__":
    arquivo = download_siade()
    df = load_bronze(arquivo)

    print(f"\nShape: {df.shape}")
    print(f"Colunas: ({len(df.columns)}):")
    print(df.columns.to_list())
    print("\nAmostra:")
    print(df.head(3))

        

    