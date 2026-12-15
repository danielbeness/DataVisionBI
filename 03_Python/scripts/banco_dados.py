import math
import sqlite3
from pathlib import Path

import pandas as pd


BASE = Path(__file__).resolve().parents[1]
ARQUIVO_CSV = BASE / "resultados" / "vendas.csv"
ARQUIVO_DB = BASE / "resultados" / "datavisionbi.db"
TABELA = "vendas"
TABELA_STAGING = "_vendas_staging"
CAMPOS_OBRIGATORIOS = {
    "Produto",
    "Categoria",
    "Quantidade",
    "Preco",
    "Faturamento",
}
CAMPOS_NUMERICOS = ("Quantidade", "Preco", "Faturamento")


def validar_dados(df: pd.DataFrame) -> None:
    faltantes = CAMPOS_OBRIGATORIOS - set(df.columns)
    if faltantes:
        raise ValueError(
            "O CSV não contém as colunas obrigatórias: "
            + ", ".join(sorted(faltantes))
        )

    if df.empty:
        raise ValueError("O CSV está vazio; a tabela existente foi preservada.")

    if df[list(CAMPOS_OBRIGATORIOS)].isna().any().any():
        raise ValueError("Há valores vazios nos campos obrigatórios.")

    for campo in ("Produto", "Categoria"):
        if df[campo].astype(str).str.strip().eq("").any():
            raise ValueError(f"Há valores vazios no campo {campo}.")

    for campo in CAMPOS_NUMERICOS:
        valores = pd.to_numeric(df[campo], errors="raise")
        if not all(math.isfinite(float(valor)) for valor in valores):
            raise ValueError(f"O campo {campo} contém valores não finitos.")
        if (valores < 0).any():
            raise ValueError(f"O campo {campo} não pode conter valores negativos.")
        df[campo] = valores

    if (df["Quantidade"] % 1 != 0).any():
        raise ValueError("O campo Quantidade deve conter números inteiros.")


def atualizar_banco() -> None:
    if not ARQUIVO_CSV.is_file():
        raise FileNotFoundError(f"Arquivo de origem não encontrado: {ARQUIVO_CSV}")

    df = pd.read_csv(ARQUIVO_CSV, encoding="utf-8-sig")
    validar_dados(df)

    ARQUIVO_DB.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(ARQUIVO_DB) as conexao:
        # Carrega e valida uma tabela temporária antes de trocar a tabela usada.
        df.to_sql(TABELA_STAGING, conexao, if_exists="replace", index=False)
        linhas = conexao.execute(
            f"SELECT COUNT(*) FROM {TABELA_STAGING}"
        ).fetchone()[0]
        if linhas != len(df):
            raise RuntimeError(
                f"Carga incompleta: esperadas {len(df)} linhas, gravadas {linhas}."
            )

        try:
            conexao.execute("BEGIN IMMEDIATE")
            conexao.execute(f"DROP TABLE IF EXISTS {TABELA}")
            conexao.execute(
                f"ALTER TABLE {TABELA_STAGING} RENAME TO {TABELA}"
            )
            conexao.commit()
        except Exception:
            conexao.rollback()
            raise

        resumo = pd.read_sql_query(
            f"""
            SELECT Categoria, SUM(Faturamento) AS Total_Faturamento
            FROM {TABELA}
            GROUP BY Categoria
            ORDER BY Total_Faturamento DESC
            """,
            conexao,
        )
        total_faturamento = conexao.execute(
            f"SELECT SUM(Faturamento) FROM {TABELA}"
        ).fetchone()[0]

    print("\nDATAVISIONBI - CARGA CSV PARA SQLITE")
    print(f"Linhas carregadas: {linhas}")
    print(f"Faturamento total: R$ {total_faturamento:,.2f}")
    print("\nFaturamento por categoria:")
    print(resumo.to_string(index=False))
    print(f"\nBanco atualizado: {ARQUIVO_DB}")


if __name__ == "__main__":
    atualizar_banco()
