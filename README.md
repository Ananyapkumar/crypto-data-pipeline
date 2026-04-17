#  Fault-Tolerant Crypto Data Pipeline

##  Overview
This project implements a production-style data pipeline using Apache Airflow to ingest real-time cryptocurrency price data from an external API (CoinGecko), process it, and store it in PostgreSQL.

The pipeline is designed with reliability, fault tolerance, and data integrity in mind.

---

##  Problem Statement
In real-world systems, data pipelines often fail due to:
- Unreliable external APIs
- Duplicate data ingestion
- Invalid or corrupted data
- Pipeline crashes during retries

This project solves these challenges by building a resilient and repeatable data pipeline.

---

##  Features

-  Retry logic for API failures  
-  Data validation before insertion  
-  Idempotent writes (no duplicate data)  
-  PostgreSQL storage  
-  Workflow orchestration using Airflow  
-  Fully containerized using Docker  

---

##  Architecture


Airflow Scheduler
↓
Python Task (API Call)
↓
Retry + Validation
↓
PostgreSQL (Idempotent Insert)



---

##  Tech Stack

- Python  
- Apache Airflow  
- PostgreSQL  
- Docker  
- REST API (CoinGecko)  

---

##  Implementation Steps

### 1. Environment Setup
- Set up Apache Airflow using Docker Compose
- Configured PostgreSQL as the backend database

### 2. DAG Creation
- Created an Airflow DAG (`crypto_pipeline`)
- Defined a `PythonOperator` to execute data ingestion

### 3. API Integration
- Integrated CoinGecko API to fetch Bitcoin price
- Converted JSON response into Python dictionary

### 4. Fault Tolerance
- Implemented retry logic (3 attempts with delay)
- Prevented DAG failure by handling exceptions gracefully

### 5. Data Validation
- Checked for invalid values (null or negative price)
- Skipped insertion if data is invalid

### 6. Database Integration
- Connected to PostgreSQL using `psycopg2`
- Inserted data into `crypto_prices` table

### 7. Idempotency
- Added UNIQUE constraint on `(symbol, timestamp)`
- Used `ON CONFLICT DO NOTHING` to prevent duplicate inserts

### 8. Testing & Debugging
- Triggered DAG multiple times to test reliability
- Verified results using SQL queries

### 9. Containerization
- Managed Airflow + Postgres using Docker Compose
- Ensured consistent environment setup

---

##  Project Structure


crypto-data-pipeline/
│
├── dags/
│   └── pipeline_dag.py
│
├── docker-compose.yaml
├── README.md


---

##  How to Run This Project

### 1. Clone Repository
bash
git clone https://github.com/Ananyapkumar/crypto-data-pipeline.git
cd crypto-data-pipeline


### 2. Start Airflow

bash
docker compose up


### 3. Access Airflow UI


http://localhost:8080


### 4. Trigger DAG

* Enable `crypto_pipeline`
* Click "Run"

---

##  Sample Output

sql
SELECT * FROM crypto_prices;



id | symbol  | price | timestamp
-----------------------------------------
1  | bitcoin | 74786 | 2026-04-17 ...


---

##  Challenges Faced

* Handling API failures and timeouts
* Debugging Airflow DAG visibility issues
* Managing dependencies inside Docker containers
* Fixing Git and repository setup errors

---

##  Key Learnings

* Designing fault-tolerant pipelines
* Implementing idempotency in data systems
* Working with Airflow DAGs and operators
* Debugging distributed systems (Docker + Airflow)

---

##  Future Improvements

* Add incremental data loading (CDC)
* Implement monitoring & alerting
* Store historical trends and build dashboard
* Deploy pipeline on AWS

---

## Author

**Ananya Kumar**




