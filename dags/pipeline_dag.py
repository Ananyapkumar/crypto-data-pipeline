from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import psycopg2
import time


def extract_data():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

    data = None

    # 🔁 Retry logic (fault tolerance)
    for i in range(3):
        try:
            response = requests.get(url, timeout=10)
            data = response.json()
            break
        except Exception as e:
            print("Retrying API...", e)
            time.sleep(2)

    # ⚠️ If API fails completely, do NOT crash DAG
    if data is None:
        print("API failed, skipping this run")
        return


    price = data["bitcoin"]["usd"]

    if price is None or price <= 0:
        print("Invalid data, skipping")
        return

    # 🔗 Connect to Postgres
    conn = psycopg2.connect(
        host="postgres",
        database="airflow",
        user="airflow",
        password="airflow"
    )

    cursor = conn.cursor()

    # 💾 Insert into table
    cursor.execute(
    """
    INSERT INTO crypto_prices (symbol, price)
    VALUES (%s, %s)
    ON CONFLICT DO NOTHING
    """,
    ("bitcoin", price)
)

    conn.commit()

    cursor.close()
    conn.close()

    print("Inserted:", price)


# 🧠 DAG DEFINITION
with DAG(
    dag_id="crypto_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract",
        python_callable=extract_data,
    )