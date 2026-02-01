import pandas as pd
from pathlib import Path

vendas_faturamento = pd.read_csv(f"{Path.cwd()}/aula_01/vendas_faturamento.csv")
# print(vendas_faturamento)

total_vendido = (
    vendas_faturamento[["produto", "quantidade"]]
    .groupby("produto")
    .sum()
    .reset_index()
    .rename(columns={"quantidade": "total_vendido"})
)

total_vendido['faturamento_total_prod'] = (
    vendas_faturamento[["produto", "faturamento_total"]]
    .groupby("produto")
    .sum()
    .reset_index()['faturamento_total']
)

total_vendido.to_csv(f"{Path.cwd()}/aula_01/resumo_produtos.csv")
