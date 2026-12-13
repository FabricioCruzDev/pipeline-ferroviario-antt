import pandas as pd
import logging
from pathlib import Path
from datetime import datetime
from src.utils.paths import SILVER_SIADE, GOLD_DIR


logger = logging.getLogger(__name__)

# Load
def _load_latest_silver() -> pd.DataFrame:
    files = sorted(SILVER_SIADE.glob("siade_silver_*.parquet"), reverse=True)
    if not files:
        raise FileNotFoundError("Nenhum arquivo Silver encontrado.")
    logger.info(f"Lendo Siler: {files[0].name}")

    return pd.read_parquet(files[0])

# KPIs
## Produção
def kpi_poducao_ferovia(df: pd.DataFrame) -> pd.DataFrame:
    """ Produção mensal (TU e TKU) por ferrovia"""
    result = (df.groupby(
        ["data_referencia", "ferrovia"], as_index=False)
              .agg(tu_total = ("tu", "sum"), tku_total = ("tku", "sum"),
                 qtd_registros = ("tu", "count"))
            .sort_values(
                ["data_referencia", "tku_total"],
                ascending=[True, False])
    )
    # Share de mercado no mês
    result["share_tku_pct"] = (
        result["tku_total"] / result.groupby("data_referencia")["tku_total"]
            .transform("sum") * 100
    ).round(2)
    return result


def kpi_producao_mercadoria(df: pd.DataFrame) -> pd.DataFrame:
    """Ranking de mercadorias por TU e TKU."""
    result = (df.groupby([
        "data_referencia",
        "mercadoria"
        ], as_index=False)
            .agg(tu_total = ("tu", "sum"),
                 tku_total = ("tku", "sum"))
            .sort_values(["data_referencia", "tku_total"],
                         ascending=[True, False]
                )
    )

    return result

def kpi_fluxos_od(df: pd.DataFrame, top_n: int = 50) -> pd.DataFrame:
    """ Principais fluxos Origem -> Destino """
    result = (
        df.groupby([
            "data_referencia",
            "ferrovia",
            "estacao_origem",
            "uf_origem",
            "estacao_destino",
            "estacao_destino",
            "uf_destino"
        ], as_index=False)
        .agg(tu_total=("tu","sum"), tku_total=("tku", "sum"))
        .sort_values(["data_referencia","tku_total"], ascending=True)
        )

    result = (
        result.groupby("data_referencia", group_keys=False)
            .apply(lambda x: x.head(top_n))
            .reset_index(drop=True)
    )
    return result
             

def kpi_participacao_uf(df: pd.DataFrame) -> pd.DataFrame:
    """ Participação por UF de Origem e de destino """
    origem = (
        df.groupby([
            "data_referencia",
            "uf_origem"
        ], as_index=False)
            .agg(tu_origem=("tu", "sum"),
                 tku_origem=("tku", "sum"))
            .rename(columns={"uf_origem": "uf"})
    )

    destino = (
        df.groupby([
            "data_referencia",
            "uf_destino"
        ], as_index=False)
        .agg(tu_destino=("tu", "sum"),
             tku_destino=("tku", "sum"))
        .rename(columns={"uf_destino": "uf"})
    )
    result = pd.merge(
        origem, destino,
        on=["data_referencia", "uf"], how="outer").fillna(0)
    
    return result.sort_values(
        ["data_referencia", "tku_origem"],
          ascending=[True, False]
          )

def kpi_resumo_mensal(df: pd.DataFrame) -> pd.DataFrame:
    """Visão consolidada mensal (todas as ferrovias)."""
    result = (
        df.groupby("data_referencia", as_index=False)
            .agg(
                tu_total = ("tu", "sum"),
                tku_total = ("tku", "sum"),
                qdt_ferrovias = ("ferrovia", "nunique"),
                qtd_mercadorias = ("mercadoria", "nunique"),
                qtd_registros = ("tu", "count"))
            .sort_values("data_referencia")
    )
    # Variação percentual mês a mês
    result["var_tku_pct"] = result["tku_total"].pct_change().mul(100).round(2)
    return result

# Orquestração
def transform_siade_to_gold() -> dict[str, Path]:
    """
    Gera todas as tabelas Gold a partir da Silver mais recente.
    Retorna dicionário {nome_tabela: caminho arquivo}.
    """
    df = _load_latest_silver()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    outputs = {}

    kpis = {
        "producao_ferrovia": kpi_poducao_ferovia,
        "producao_mercadoria": kpi_producao_mercadoria,
        "fluxos_od": kpi_fluxos_od,
        "participacao_uf": kpi_participacao_uf,
        "resumo_mensal": kpi_resumo_mensal
    }

    for name, func in kpis.items():
        logger.info(f"Gerando KPI: {name}")
        result = func(df)

        out_dir = GOLD_DIR / name
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{name}_{timestamp}.parquet"

        result.to_parquet(out_file,
                          engine="pyarrow",
                          index=False,
                          compression="snappy")
        outputs[name] = out_file
        logger.info(f" -> {out_file.name} | shape = {result.shape}")

    return outputs

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s | %(levelnbame)-8s | %(message)s")
        