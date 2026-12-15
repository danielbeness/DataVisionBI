
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

df = pd.read_csv(BASE / "resultados" / "vendas.csv")

faturamento_total = df["Faturamento"].sum()
quantidade_total = df["Quantidade"].sum()
total_produtos = df["Produto"].nunique()

vendas_produtos = df.groupby("Produto")["Faturamento"].sum()
maior_produto = vendas_produtos.idxmax()
maior_faturamento = vendas_produtos.max()

vendas_categorias = df.groupby("Categoria")["Faturamento"].sum()
maior_categoria = vendas_categorias.idxmax()

print("\n" + "=" * 40)
print("       DATAVISIONBI")
print("       PAINEL DE INDICADORES")
print("=" * 40)

print(f"Faturamento total: R$ {faturamento_total:,.2f}")
print(f"Quantidade vendida: {quantidade_total}")
print(f"Produtos diferentes: {total_produtos}")
print(f"Produto destaque: {maior_produto}")
print(f"Faturamento destaque: R$ {maior_faturamento:,.2f}")
print(f"Categoria destaque: {maior_categoria}")

print("=" * 40)
