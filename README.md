# Fault-Tolerant Crypto Data Pipeline

# Overview
This project implements a production-style data pipeline using Apache Airflow to extract real-time cryptocurrency data from an external API and store it in PostgreSQL.

# Features
- Airflow DAG orchestration
- External API ingestion (CoinGecko)
- Retry logic for fault tolerance
- Idempotent data insertion (no duplicates)
- Data validation before insertion
- PostgreSQL storage
- Docker-based setup

# Architecture
Airflow → Python → API → PostgreSQL

# Tech Stack
- Python
- Apache Airflow
- PostgreSQL
- Docker
- REST APIs

# Key Learnings
- Building ETL pipelines
- Handling unreliable external APIs
- Implementing idempotency in data systems
- Orchestrating workflows using Airflow
- Managing containerized environments