
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
banco = BASE / "resultados" / "datavisionbi.db"

conexao = sqlite3.connect(banco)
cursor = conexao.cursor()

print("\n=== DATAVISIONBI | CONSULTAS SQL ===")

# 1. Faturamento total
cursor.execute("""
SELECT SUM(Faturamento)
FROM vendas
""")

print("\nFATURAMENTO TOTAL:")
print(cursor.fetchone()[0])

# 2. Faturamento por produto
cursor.execute("""
SELECT Produto, SUM(Faturamento) AS Total
FROM vendas
GROUP BY Produto
ORDER BY Total DESC
""")

print("\nFATURAMENTO POR PRODUTO:")
for linha in cursor.fetchall():
    print(linha)

# 3. Faturamento por categoria
cursor.execute("""
SELECT Categoria, SUM(Faturamento) AS Total
FROM vendas
GROUP BY Categoria
ORDER BY Total DESC
""")

print("\nFATURAMENTO POR CATEGORIA:")
for linha in cursor.fetchall():
    print(linha)

conexao.close()
