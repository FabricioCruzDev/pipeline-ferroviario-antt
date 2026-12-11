"""
Script de Quality Assurance da camada Silver - SIADE
"""

import pandas as pd
from pathlib import Path
import sys

# Adiciona a raiz do projeto no path (para conseguir importar src.*)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.utils.paths import SILVER_SIADE


def run_silver_qa():
    files = sorted(SILVER_SIADE.glob("siade_silver_*.parquet"))
    
    if not files:
        print("❌ Nenhum arquivo encontrado na Silver.")
        return

    latest = files[-1]
    print(f"📂 Arquivo analisado: {latest.name}\n")

    df = pd.read_parquet(latest)

    print("=" * 60)
    print("1. SHAPE E TIPOS")
    print("=" * 60)
    print(f"Shape: {df.shape}")
    print("\nTipos de dados:")
    print(df.dtypes)

    print("\n" + "=" * 60)
    print("2. AMOSTRA (5 primeiras linhas)")
    print("=" * 60)
    print(df.head())

    print("\n" + "=" * 60)
    print("3. ESTATÍSTICAS DESCRITIVAS (TU e TKU)")
    print("=" * 60)
    print(df[["tu", "tku"]].describe())

    print("\n" + "=" * 60)
    print("4. VALORES NULOS")
    print("=" * 60)
    print(df.isnull().sum())

    print("\n" + "=" * 60)
    print("5. DISTRIBUIÇÃO POR FERROVIA")
    print("=" * 60)
    print(df["ferrovia"].value_counts())

    print("\n" + "=" * 60)
    print("6. PERÍODO DOS DADOS")
    print("=" * 60)
    print(f"Mínimo: {df['data_referencia'].min()}")
    print(f"Máximo: {df['data_referencia'].max()}")

    print("\n✅ QA da Silver finalizado.")


if __name__ == "__main__":
    run_silver_qa()