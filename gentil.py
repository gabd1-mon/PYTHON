import pandas as pd


nome_arq = '2020-2025.csv'
pd.set_option('display.float_format', lambda x: '%.2f' % x)

try: 
    dados = pd.read_csv(nome_arq)

    print("-------- 10 PRIMEIRAS LINHAS DOS DADOS---------")
    print(dados.head(10))


    print("\n---------- Informações gerais do arquivo: ----------")
    dados.info()

    print("\n---------- Resumo estatístico dos dados: ----------")
    print(dados.describe())


except FileNotFoundError:
    print(f"ERRO: O arquivo '{nome_arq}' não foi encontrado.")
    print("Por favor, certifique-se de que o arquivo CSV está na mesma pasta que este script.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")
