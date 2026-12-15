import pandas as pd

df = pd.read_csv("resultados/vendas.csv")

print("\n=== DATA VISION BI ===")
print("ANALISE DE VENDAS")

print("\nFATURAMENTO POR CATEGORIA:")

analise = df.groupby("Categoria")["Faturamento"].sum()

print(analise)

print("\nPRODUTO COM MAIOR FATURAMENTO:")

produto = df.groupby("Produto")["Faturamento"].sum()

print(produto.idxmax())
print("R$", produto.max())

print("\nQUANTIDADE TOTAL VENDIDA:")
print(df["Quantidade"].sum())