from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

PROJECT_PATH = "/mnt/c/Users/AMMINISTRATORE/Desktop/data-engineering-pipeline"

with DAG(
    dag_id="olist_data_engineering_pipeline",
    start_date=datetime(2026, 6, 12),
    schedule=None,
    catchup=False,
    tags=["spark", "etl", "olist"],
) as dag:

    spark_transform = BashOperator(
        task_id="spark_transform",
        bash_command=f"cd {PROJECT_PATH} && source venv_linux/bin/activate && python src/spark_transform.py",
    )

    generate_kpis = BashOperator(
        task_id="generate_kpis",
        bash_command=f"cd {PROJECT_PATH} && source venv_linux/bin/activate && python src/generate_kpis.py",
    )

    spark_transform >> generate_kpis
