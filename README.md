# Data Engineering Pipeline with PySpark and Apache Airflow

## Overview

This project demonstrates the design and implementation of an end-to-end Data Engineering pipeline using Python, PySpark, Apache Airflow and Parquet.

The pipeline processes raw e-commerce data from the Olist Brazilian E-commerce Dataset, transforms it into an analytics-ready format, generates business KPIs, and orchestrates the workflow through Apache Airflow.

The objective of the project is to simulate a real-world Data Engineering workflow, including data ingestion, transformation, storage optimization, KPI generation, and pipeline orchestration.

---

## Architecture

```text
Raw CSV Files
       │
       ▼
Data Ingestion
       │
       ▼
PySpark ETL Transformations
       │
       ▼
Parquet Processed Layer
       │
       ▼
Business KPI Generation
       │
       ▼
Apache Airflow Orchestration
```

---

## Technologies Used

* Python
* Pandas
* PySpark
* Apache Airflow
* Parquet
* Git & GitHub
* Linux (WSL Ubuntu)
* Java 17

---

## Dataset

This project uses the Olist Brazilian E-Commerce Dataset.

Dataset source:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Main datasets used:

* Orders
* Customers
* Products
* Sellers
* Payments
* Reviews
* Geolocation

---

## Project Structure

```text
data-engineering-pipeline/

├── dags/
│   └── olist_pipeline_dag.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── kpi/
│
├── src/
│   ├── ingestion.py
│   ├── spark_transform.py
│   └── generate_kpis.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ETL Process

### 1. Data Ingestion

The raw Olist CSV files are loaded and validated.

Tasks performed:

* Data loading
* Schema inspection
* Initial quality checks

---

### 2. Spark Transformations

PySpark is used to process large datasets efficiently.

Transformations include:

* Orders and Customers join
* Column selection
* Timestamp conversion
* Creation of an analytical fact table

Output:

```text
fact_orders
```

Stored as:

```text
Parquet
```

---

### 3. Processed Layer

The transformed data is stored in Parquet format.

Reasons for using Parquet:

* Columnar storage
* Better compression
* Faster analytical queries
* Industry standard for Big Data environments

---

### 4. KPI Generation

The project generates several business KPIs.

#### Orders by State

Measures the geographical distribution of customers.

Example:

```text
SP → 41,746
RJ → 12,852
MG → 11,635
```

#### Orders by Month

Measures business growth over time.

Example:

```text
2017-01 → 800
2017-02 → 1,780
2017-03 → 2,400
```

#### Order Status Distribution

Measures operational performance.

Example:

```text
Delivered → 96%
Canceled → 1%
Shipped → 2%
```

All KPI datasets are stored in Parquet format.

---

## Apache Airflow Orchestration

The pipeline is orchestrated using Apache Airflow.

DAG:

```text
olist_data_engineering_pipeline
```

Workflow:

```text
spark_transform
       │
       ▼
generate_kpis
```

Airflow automates:

* Task scheduling
* Dependency management
* Monitoring
* Pipeline execution

---

## How to Run the Project

### Clone Repository

```bash
git clone https://github.com/Guido-git/data-engineering-pipeline.git
cd data-engineering-pipeline
```

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Spark ETL

```bash
python src/spark_transform.py
```

### Generate KPIs

```bash
python src/generate_kpis.py
```

### Run Airflow

```bash
airflow standalone
```

---

## Skills Demonstrated

This project demonstrates practical experience with:

* Data Engineering fundamentals
* ETL pipeline development
* PySpark transformations
* Data modeling
* Parquet storage optimization
* Workflow orchestration
* Linux environments
* Version control with Git
* Analytical KPI generation

---

## Future Improvements

Potential future enhancements include:

* Docker containerization
* Cloud deployment (AWS/Azure/GCP)
* Data Warehouse integration
* Incremental data processing
* Data quality monitoring
* CI/CD pipeline implementation
* Dashboard visualization using Power BI or Tableau

---

## Author

Guido Trentacapilli

Master's Degree in Data Science and Business Informatics
