# dags/flight_price_pipeline.py
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

# DAG definition
default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

dag = DAG(
    'flight_price_analysis_pipeline',
    default_args=default_args,
    description='End-to-end flight price data pipeline',
    schedule='@daily',
    catchup=False,
    tags=['data_pipeline', 'flight_analysis']
)

# Task definitions using BashOperator
ingestion_task = BashOperator(
    task_id='ingest_csv_to_mysql',
    bash_command='cd /opt/airflow && python scripts/data_ingestion.py',
    dag=dag
)

validation_task = BashOperator(
    task_id='validate_data_quality',
    bash_command='cd /opt/airflow && python scripts/data_validation.py',
    dag=dag
)

transformation_task = BashOperator(
    task_id='transform_and_clean_data',
    bash_command='cd /opt/airflow && python scripts/data_transformation.py',
    dag=dag
)

loading_task = BashOperator(
    task_id='load_to_postgres_and_calculate_kpis',
    bash_command='cd /opt/airflow && python scripts/data_loading.py',
    dag=dag
)

# Task dependencies
ingestion_task >> validation_task >> transformation_task >> loading_task
