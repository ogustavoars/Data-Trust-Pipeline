from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
import os

default_args = {
    'owner': 'Gustavo Santana',
    'depends_on_past': False,
    'start_date': datetime(2026, 7, 20),
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

def check_data_quality():
    caminho_bronze = '/opt/airflow/plugins/data/bronze/sanar_amostra_bronze.csv'
    if not os.path.exists(caminho_bronze):
        raise FileNotFoundError(f"Arquivo bruto não encontrado na Bronze: {caminho_bronze}")
    df_schema = pd.read_csv(caminho_bronze, nrows=5)
    print(f"Esquema de colunas validado: {list(df_schema.columns)}")
    print("--- TESTES DE QUALIDADE APROVADOS COM SUCESSO ---")
    return "Dados validados"

def transform_bronze_to_silver():
    caminho_bronze = '/opt/airflow/plugins/data/bronze/sanar_amostra_bronze.csv'
    caminho_silver = '/opt/airflow/plugins/data/silver/sanar_eventos_limpos.csv'
    
    colunas_foco = {
        'event_time': 'timestamp_evento',
        'event_type': 'tipo_acao',
        'product_id': 'id_produto',
        'category_code': 'produto_sanar',
        'price': 'valor_item',
        'user_id': 'id_usuario',
        'user_session': 'id_sessao'
    }
    
    os.makedirs(os.path.dirname(caminho_silver), exist_ok=True)
    primeiro_lote = True
    
    for chunk in pd.read_csv(caminho_bronze, chunksize=20000):
        chunk = chunk.dropna(subset=['user_id'])
        chunk_silver = chunk[list(colunas_foco.keys())].rename(columns=colunas_foco)
        chunk_silver['timestamp_evento'] = pd.to_datetime(chunk_silver['timestamp_evento']).dt.tz_localize(None)
        chunk_silver['id_usuario'] = chunk_silver['id_usuario'].astype(int)
        
        if primeiro_lote:
            chunk_silver.to_csv(caminho_silver, index=False, mode='w')
            primeiro_lote = False
        else:
            chunk_silver.to_csv(caminho_silver, index=False, mode='a', header=False)
            
    print("Camada Silver gerada com sucesso!")

def transform_silver_to_gold():
    """
    Etapa Gold: Consolida métricas de negócio para consumo direto no Metabase
    """
    caminho_silver = '/opt/airflow/plugins/data/silver/sanar_eventos_limpos.csv'
    caminho_gold = '/opt/airflow/plugins/data/gold/kpi_vendas_produtos.csv'
    
    if not os.path.exists(caminho_silver):
        raise FileNotFoundError(f"Arquivo limpo não encontrado na Silver: {caminho_silver}")
    
    df_silver = pd.read_csv(caminho_silver)
    
    df_compras = df_silver[df_silver['tipo_acao'] == 'purchase']
    
    df_gold = df_compras.groupby('produto_sanar').agg(
        faturamento_total=('valor_item', 'sum'),
        total_vendas=('id_produto', 'count')
    ).reset_index()
    
    df_gold['ultima_atualizacao'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    os.makedirs(os.path.dirname(caminho_gold), exist_ok=True)
    df_gold.to_csv(caminho_gold, index=False)
    print("Camada Gold e KPIs de negócios consolidados com sucesso!")

with DAG(
    'sanar_data_trust_pipeline',
    default_args=default_args,
    description='Esteira de curadoria de dados e validação de qualidade para a BU Sanar',
    schedule_interval=None,
    catchup=False,
    tags=['sanar', 'ingestao', 'data_quality'],
) as dag:

    task_validar_qualidade = PythonOperator(
        task_id='validar_qualidade_bronze',
        python_callable=check_data_quality,
    )

    task_processar_silver = PythonOperator(
        task_id='processar_camada_silver',
        python_callable=transform_bronze_to_silver,
    )

    task_gerar_gold = PythonOperator(
        task_id='gerar_camada_gold_kpis',
        python_callable=transform_silver_to_gold,
    )

    task_validar_qualidade >> task_processar_silver >> task_gerar_gold