import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("resultados/vendas.csv")

# Faturamento por categoria
categoria = df.groupby("Categoria")["Faturamento"].sum()

plt.figure(figsize=(9, 5))
categoria.plot(kind="bar")

plt.title("DataVisionBI - Faturamento por Categoria")
plt.xlabel("Categoria")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("resultados/faturamento_categoria.png")
plt.show()

print("Grafico gerado com sucesso!")