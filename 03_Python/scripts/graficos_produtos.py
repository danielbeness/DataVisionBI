
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

df = pd.read_csv(BASE / "resultados" / "vendas.csv")

faturamento = df.groupby("Produto")["Faturamento"].sum().sort_values()

plt.figure(figsize=(10, 6))

faturamento.plot(kind="barh")

plt.title("DataVisionBI - Faturamento por Produto")
plt.xlabel("Faturamento (R$)")
plt.ylabel("Produto")

plt.tight_layout()

plt.savefig(
    BASE / "resultados" / "faturamento_produtos.png",
    dpi=300
)

plt.show()
