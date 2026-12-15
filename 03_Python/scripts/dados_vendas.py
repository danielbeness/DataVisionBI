import pandas as pd

dados = {
    "Produto": ["Notebook", "Mouse", "Teclado", "Monitor", "Notebook"],
    "Categoria": ["Informática", "Acessórios", "Acessórios", "Informática", "Informática"],
    "Quantidade": [5, 20, 15, 8, 3],
    "Preco": [3500, 80, 150, 1200, 3500]
}

df = pd.DataFrame(dados)

df["Faturamento"] = df["Quantidade"] * df["Preco"]

df.to_csv("resultados/vendas.csv", index=False, encoding="utf-8-sig")

print(df)
print("\nFaturamento total:", df["Faturamento"].sum())
print("\nArquivo vendas.csv criado com sucesso!")