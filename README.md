# DataVisionBI

Projeto integrado de análise de vendas com Python, SQLite, n8n e Power BI, baseado no conjunto público de e-commerce da Olist.

## Fluxo de dados
## Dashboard

![Dashboard de Vendas Olist](dashboard-olist.png.png)

1. Os CSVs de origem da Olist ficam em `01_Dados`.
2. `03_Python/scripts/carga_olist.py` valida e carrega os arquivos no SQLite.
3. O banco `03_Python/resultados/datavisionbi.db` contém `olist_orders`, `olist_order_items`, `olist_products` e a visão analítica `vw_vendas_olist`.
4. O n8n usa **Manual Trigger → Execute Command** para executar `carga_olist.py`.
5. O Power BI consulta o SQLite pelo DSN `DataVisionBI_SQLite`. A atualização dos dados no Desktop é feita em **Página Inicial → Atualizar**.

O fluxo original da amostra permanece separado: `banco_dados.py` carrega `03_Python/resultados/vendas.csv` na tabela `vendas`.

## Executar a carga Olist

No PowerShell:

```powershell
& "D:\DataVisionBI\.venv\Scripts\python.exe" "D:\DataVisionBI\03_Python\scripts\carga_olist.py"
```

No campo de comando do nó **Execute Command** do n8n:

```text
"D:\DataVisionBI\.venv\Scripts\python.exe" "D:\DataVisionBI\03_Python\scripts\carga_olist.py"
```

## Modelo e métricas

`vw_vendas_olist` tem uma linha por item de pedido; portanto, pedidos devem ser contados por `order_id` distinto, não pelo número de linhas. `Faturamento Entregue` soma o valor dos itens (`Preco`) dos pedidos com status `delivered`. O frete (`Frete`) é contabilizado separadamente.

A tabela de pedidos tem 99.441 linhas, a de itens 112.650, a de produtos 32.951, e a visão analítica 112.650 linhas, conforme a última carga registrada.

## Power BI

A consulta do relatório usa o DSN ODBC `DataVisionBI_SQLite`. Os rótulos de categorias foram adaptados para exibição em português; os valores originais de `status_pedido` permanecem em inglês.

## Fonte e licença

Olist. *Brazilian E-Commerce Public Dataset by Olist*. [Kaggle](https://www.kaggle.com/olistbr/brazilian-ecommerce). Dados de 2016 a 2018. Licença dos dados: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Este projeto transforma os dados para análise. A licença exige atribuição à fonte, uso não comercial e compartilhamento de adaptações sob a mesma licença.
