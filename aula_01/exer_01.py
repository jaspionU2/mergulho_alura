import pandas as pd
from pathlib import Path

vendas = pd.read_csv(f'{Path.cwd()}/aula_01/vendas.csv')

vendas['faturamento_total'] = vendas['quantidade'] * vendas['preco_unitario']
vendas.to_csv(f'{Path.cwd()}/aula_01/vendas_faturamento.csv')

maior_faturamento = vendas['faturamento_total'].max()
vendas_maior_faturamento = vendas[vendas['faturamento_total'] == maior_faturamento]
print(vendas_maior_faturamento)