import pandas as pd
from pathlib import Path

vendas_faturamento = pd.read_csv(f"{Path.cwd()}/aula_01/vendas_faturamento.csv")


maior_faturamento = vendas_faturamento["faturamento_total"].max()
linha_maior_faturamento = vendas_faturamento.loc[
    vendas_faturamento["faturamento_total"] == maior_faturamento
]
print(linha_maior_faturamento, "\n")

media_faturamento_diario = (
    vendas_faturamento.groupby("data")["faturamento_total"].mean().reset_index()
)

print(media_faturamento_diario)

faturamento_total_diario = (
    vendas_faturamento.groupby("data")[["faturamento_total"]].sum().reset_index()
)
print(faturamento_total_diario)


faturamento_total_diario.to_csv(f"{Path.cwd()}/aula_01/faturamento_diario.csv")
