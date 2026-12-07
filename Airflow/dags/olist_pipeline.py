
from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator

from azure_project.bronze.upload_to_bronze import upload_to_bronze


with DAG(
    dag_id="olist_pipeline",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    max_active_tasks=1,
    tags=["olist", "data-engineering", "bronze"],
) as dag:

    bronze_upload = PythonOperator(
        task_id="upload_to_azure_bronze",
        python_callable=upload_to_bronze,
    )
