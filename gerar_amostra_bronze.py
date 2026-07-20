import pandas as pd
import random
import os

caminho_arquivo_original = caminho_arquivo_original = r'2019-Nov.csv'

caminho_destino = 'plugins/data/bronze/sanar_amostra_bronze.csv'

print("Iniciando a leitura das primeiras 1.000.000 de linhas...")

df = pd.read_csv(caminho_arquivo_original, nrows=1000000)

print("Traduzindo domínio genérico para o Ecossistema Sanar...")

produtos_sanar = [
    'livro.medicina_emergencia', 
    'livro.guia_pratico_clinica_medica',
    'curso.cetrus_ultrassom',
    'pos.psiquiatria_lato_sensu',
    'pos.medicina_trabalho',
    'assinatura.sanarflix_mensal'
]

df['category_code'] = [random.choice(produtos_sanar) for _ in range(len(df))]

os.makedirs(os.path.dirname(caminho_destino), exist_ok=True)

df.to_csv(caminho_destino, index=False)

print(f"Sucesso! Amostra gerada com {len(df)} linhas em: {caminho_destino}")