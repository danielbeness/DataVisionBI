import sqlite3
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
PASTA_DADOS = ROOT / "01_Dados"
BANCO = ROOT / "03_Python" / "resultados" / "datavisionbi.db"

TABELAS = (
    (
        "olist_orders",
        "olist_orders_dataset.csv",
        {"order_id", "order_status", "order_purchase_timestamp"},
    ),
    (
        "olist_order_items",
        "olist_order_items_dataset.csv",
        {"order_id", "order_item_id", "product_id", "price", "freight_value"},
    ),
    (
        "olist_products",
        "olist_products_dataset.csv",
        {"product_id", "product_category_name"},
    ),
)


def main():
    if not BANCO.is_file():
        raise FileNotFoundError(f"Banco existente não encontrado: {BANCO}")

    dados = {}

    for tabela, nome_arquivo, campos_obrigatorios in TABELAS:
        arquivo = PASTA_DADOS / nome_arquivo

        if not arquivo.is_file():
            raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")

        df = pd.read_csv(arquivo, encoding="utf-8-sig")
        faltantes = campos_obrigatorios - set(df.columns)

        if faltantes:
            raise ValueError(
                f"{nome_arquivo} não contém: {', '.join(sorted(faltantes))}"
            )

        if df.empty:
            raise ValueError(f"{nome_arquivo} está vazio.")

        dados[tabela] = df

    with sqlite3.connect(BANCO) as conexao:
        conexao.execute("DROP VIEW IF EXISTS vw_vendas_olist")

        for tabela, df in dados.items():
            df.to_sql(tabela, conexao, if_exists="replace", index=False)

        conexao.execute("""
            CREATE VIEW vw_vendas_olist AS
            SELECT
                o.order_id AS order_id,
                o.order_purchase_timestamp AS data_venda,
                o.order_status AS status_pedido,
                i.order_item_id AS order_item_id,
                i.product_id AS Produto,
                p.product_category_name AS Categoria,
                1 AS Quantidade,
                i.price AS Preco,
                i.price AS Faturamento,
                i.freight_value AS Frete
            FROM olist_order_items AS i
            INNER JOIN olist_orders AS o
                ON i.order_id = o.order_id
            LEFT JOIN olist_products AS p
                ON i.product_id = p.product_id
        """)

        linhas_visao = conexao.execute(
            "SELECT COUNT(*) FROM vw_vendas_olist"
        ).fetchone()[0]

    print("DATAVISIONBI - CARGA OLIST")
    for tabela, df in dados.items():
        print(f"{tabela}: {len(df)} linhas")
    print(f"vw_vendas_olist: {linhas_visao} linhas")


if __name__ == "__main__":
    main()