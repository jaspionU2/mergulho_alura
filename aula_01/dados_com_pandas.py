import pandas as pd

# Lê os dados armezandos como um arquivo CSV e transforma em um DataFrame pandas.
df = pd.read_csv("https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv")
     
# Imprimindo o DataFrame obtido da leitura do CSV é possivel fazer uma leitura dos dados. Por padrão as 5 primeiras e as 5 ultimas linhas serão exibidas.
print('-------------------------------dataframe-------------------------------\n')
print(df) 

# Utilizando o metodo head() é possivel visualizar as primeiras N linhas do DataFrame.
print('\n-------------------------------head-------------------------------\n')
print(df.head(10))

#D o mesmo modo, para exibir as ultimas N linhas utilize o metodo tail().
print('\n-------------------------------tail-------------------------------\n')
print(df.tail(10))

# Para checkar como cada coluna do DataFrame é tipado, podemos chamar o atributo 'dtypes'.
print('\n-------------------------------dtypes-------------------------------\n')
print(df.dtypes)

# utilizando o metodo 'info()' é possivel obter um súmario de informações tecnicas sobre o DataFrame em questão.
print('\n-------------------------------info-------------------------------\n')
print(df.info())

#
# === Manipulando Subconjuntos ===
#

# É possivel selecionar colunas especificas ao utilizar a seguinte sintaxe: dataframe[nome_coluna]
print('\n-------------------------------subconjunto/colunas-------------------------------\n')
print(df['job_title'].head())

# Para selecionar multiplas colunas, passamos uma lista das colunas que deseja-se obter.
print('\n---------------------------subconjunto/multiplas-colunas---------------------\n')
print(df[['job_title', 'salary']])

# Para fazer um filtro buscando por certas linhas, basta passar o filtro dentro de colchetes.
print('\n---------------------------subconjunto/filtro-linhas---------------------\n')
print(df[df['experience_level'] == 'MI'].head())

# Semelhante as expressões de condição, a função condicional isin(), retorna True, para cada linha em que o valor esteja presente na lista.
print('\n------------------------subconjunto/filtro-linhas-isin---------------------\n')
print(df[df['work_year'].isin([2021.0])].head())

# Para selecionar os valores que não são Null, podemos utilizar a função condicional notna().
print('\n------------------------subconjunto/filtro-linhas-notna---------------------\n')
print(df[df['employment_type'].notna()])

# No pandas, você pode filtrar linhas e colunas de um DataFrame usando loc e iloc:

# O loc filtra pelo nome das colunas/linhas
print('\n------------------------subconjunto/filtro-loc---------------------\n')
print(df.loc[0:2, ['experience_level', 'salary']])

# O iloc filtra por posição(índice numérico)
print('\n------------------------subconjunto/filtro-iloc---------------------\n')
print(df.iloc[0:3, 0:2])