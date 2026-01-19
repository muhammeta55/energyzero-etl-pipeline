from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2023, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'energyzero_etl_pipeline',
    default_args=default_args,
    description='A clean, professional ETL pipeline',
    schedule_interval='0 8 * * *',
    catchup=False
) as dag:

    extract_task = BashOperator(
        task_id='extract_data',
        bash_command='python /opt/airflow/scripts/extract_energyzero.py',
    )

    transform_task = BashOperator(
        task_id='transform_data',
        bash_command='python /opt/airflow/scripts/transform_pandas.py',
    )

    visualize_task = BashOperator(
        task_id='visualize_data',
        bash_command='python /opt/airflow/scripts/visualize_prices.py',
    )

    extract_task >> transform_task >> visualize_task