# Olist E-Commerce Data Engineering Project

## 1. Technologies & Components Used

| Component | Technology | Purpose |
|---|---|---|
| Programming Language | Python 3.11 | Data ingestion, processing and automation |
| Source Database | Neon PostgreSQL | Stores the Olist source datasets |
| Cloud Storage | Azure Data Lake Storage Gen2 | Stores raw data in the Bronze layer |
| Data Processing | Azure Databricks | Processes and cleans data using PySpark |
| Transformation | dbt Core | Builds Gold-layer models using SQL |
| Orchestration | Apache Airflow | Automates and monitors the ingestion-to-Bronze workflow |
| Containerization | Docker & Docker Compose | Runs the Airflow environment |
| Database Connectivity | SQLAlchemy, Psycopg | Connects Python applications to PostgreSQL |
| Cloud SDK | Azure Storage File DataLake | Uploads files to Azure Data Lake |
| Testing | Python unittest, dbt tests | Validates ingestion and data quality |
| Version Control | Git & GitHub | Source code management and project documentation |
| Development Environment | Visual Studio Code | Project development and execution |

---

## 2. Project Overview

The Olist E-Commerce Data Engineering Project is an end-to-end data engineering solution built using the Brazilian Olist e-commerce dataset.

The project demonstrates how raw e-commerce data can be extracted from a PostgreSQL database, stored in Azure Data Lake Storage, processed using PySpark, and transformed into analytical datasets using dbt.

The architecture follows the Medallion Architecture:

- **Bronze Layer:** Stores raw source data.
- **Silver Layer:** Cleans, validates and transforms raw data using PySpark.
- **Gold Layer:** Creates analytical dimensions, fact tables and business marts using dbt.

Apache Airflow is used to automate the PostgreSQL-to-Azure Bronze ingestion workflow.

### Project Objectives

- Build a Python-based data ingestion process.
- Store structured source data in PostgreSQL.
- Implement Azure Data Lake Storage for cloud data storage.
- Develop Bronze, Silver and Gold data layers.
- Process and clean datasets using PySpark.
- Create analytical data models using dbt.
- Implement automated ingestion using Apache Airflow.
- Validate data quality throughout the pipeline.

---

## 3. Dataset Information

The project uses nine Olist datasets.

| Dataset | Description |
|---|---|
| customers | Customer information |
| geolocation | Brazilian geographical information |
| sellers | Seller information |
| product_category_name_translation | Product category translations |
| products | Product details |
| orders | Customer order information |
| order_items | Products included in orders |
| order_payments | Payment information |
| order_reviews | Customer reviews |

### Source Data Statistics

| Dataset | Records |
|---|---:|
| Customers | 99,441 |
| Geolocation | 738,327 |
| Sellers | 3,095 |
| Product Category Translation | 71 |
| Products | 32,951 |
| Orders | 99,441 |
| Order Items | 112,650 |
| Order Payments | 103,886 |
| Order Reviews | 98,410 |
| **Total** | **1,288,272** |

---

## 4. Project Architecture

```text
                 OLIST CSV DATASETS
                         |
                         v
                 PYTHON INGESTION
                         |
                         v
                NEON POSTGRESQL
                         |
                         v
              APACHE AIRFLOW + DOCKER
                         |
                         v
             AZURE DATA LAKE STORAGE
                         |
                    BRONZE LAYER
                         |
                         v
                AZURE DATABRICKS
                         |
                    PYSPARK
                         |
                         v
                    SILVER LAYER
                         |
                         v
                       DBT
                         |
                         v
                     GOLD LAYER
                         |
                         v
              ANALYTICAL DATA MARTS
```

**Orchestration note:** The implemented Airflow DAG automates the Neon PostgreSQL-to-Azure Bronze upload. Silver processing and Gold transformations were developed and executed separately using Databricks and dbt.

---

## 5. Development Stages

### Stage 1: Project Setup and Environment Configuration

**Objective:** Prepare the development environment and organize the project structure.

**Tools used:**
- Python
- Visual Studio Code
- Git
- Virtual Environment

**Commands used:**

```powershell
py --version
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

**Development flow:**

1. Installed and verified Python.
2. Created a Python virtual environment.
3. Installed project dependencies.
4. Organized the project into separate folders for ingestion, Azure, Databricks, dbt, Airflow and testing.

**Output:**

A structured Python Data Engineering project environment was created.

---

### Stage 2: PostgreSQL Database Setup and Data Ingestion

**Objective:** Load the nine Olist CSV datasets into Neon PostgreSQL.

**Tools used:**
- Python
- Neon PostgreSQL
- SQLAlchemy
- Psycopg
- CSV module

**Commands used:**

```powershell
py -m ingestion.test_connection
py -m ingestion.ingest_olist
py -m unittest discover -s tests -v
```

**Development flow:**

1. Created a Neon PostgreSQL database.
2. Configured the database connection using environment variables.
3. Created PostgreSQL tables using SQL scripts.
4. Developed Python ingestion scripts.
5. Loaded CSV data into PostgreSQL.
6. Implemented data validation and duplicate handling.
7. Executed unit tests to validate ingestion.

**Output:**

All nine Olist datasets were successfully loaded into Neon PostgreSQL, containing a total of 1,288,272 records.
<img width="1904" height="941" alt="Screenshot 2026-12-07 224717" src="https://github.com/user-attachments/assets/715e2132-d846-41b6-8742-f37ad01f96e3" />

---


### Stage 3: Azure Data Lake Storage – Bronze Layer

**Objective:** Configure Azure Data Lake Storage Gen2 and store raw datasets in the Bronze layer.

**Tools used:**
- Azure Data Lake Storage Gen2
- Python
- Azure Storage SDK

**Development flow:**

1. Created an Azure Storage Account.
2. Enabled hierarchical namespace.
3. Created the `olist-data` filesystem.
4. Configured Azure authentication using environment variables.
5. Developed a Python upload script.
6. Retrieved data from PostgreSQL.
7. Converted database records into CSV files.
8. Uploaded CSV files into the Bronze directory.

**Bronze folder structure:**

```text
olist-data/
    |
    └── bronze/
          |
          ├── customers/
          ├── geolocation/
          ├── sellers/
          ├── product_category_name_translation/
          ├── products/
          ├── orders/
          ├── order_items/
          ├── order_payments/
          └── order_reviews/
```

**Output:**

All nine raw datasets were uploaded to Azure Data Lake Storage Gen2.
<img width="1706" height="992" alt="Screenshot 2026-12-07 224516" src="https://github.com/user-attachments/assets/b14146ba-4af9-4167-8793-f89f8cf42506" />


---

### Stage 4: Databricks and PySpark – Silver Layer

**Objective:** Clean, validate and transform Bronze datasets into structured Silver Delta tables.

**Tools used:**
- Azure Databricks
- PySpark
- Delta Lake
- Azure Data Lake Storage Gen2

**Development flow:**

1. Configured the Databricks workspace.
2. Connected Databricks to Azure Data Lake Storage.
3. Configured Unity Catalog and external storage locations.
4. Read the nine Bronze CSV datasets.
5. Applied schema handling and data type conversions.
6. Handled duplicate records and invalid values.
7. Applied data quality checks.
8. Saved cleaned datasets in Delta format.
9. Registered the Silver tables in Unity Catalog.

**Silver storage structure:**

```text
olist-data/
    |
    └── silver/
          |
          ├── customers/
          ├── geolocation/
          ├── sellers/
          ├── product_category_name_translation/
          ├── products/
          ├── orders/
          ├── order_items/
          ├── order_payments/
          └── order_reviews/
```

**Output:**

Nine Silver Delta datasets were created and validated.
<img width="1791" height="893" alt="Screenshot 2026-12-07 224540" src="https://github.com/user-attachments/assets/f15083dd-15f3-476a-b9b9-6c02c5b61fd2" />


Total Silver records: **1,288,272**

---

### Stage 5: dbt – Gold Layer

**Objective:** Transform Silver datasets into analytical models using dbt and SQL.

**Tools used:**
- dbt Core
- Databricks SQL Warehouse
- SQL
- Databricks adapter

**Commands used:**

```powershell
dbt debug --project-dir .\dbt\olist_dbt --profiles-dir "$env:USERPROFILE\.dbt"

dbt run --select staging --project-dir .\dbt\olist_dbt

dbt run --select dimensions --project-dir .\dbt\olist_dbt

dbt run --select facts --project-dir .\dbt\olist_dbt

dbt run --select marts --project-dir .\dbt\olist_dbt

dbt test --project-dir .\dbt\olist_dbt
```

**Development flow:**

1. Installed dbt Core and the Databricks adapter.
2. Configured the Databricks connection.
3. Created dbt source definitions for Silver tables.
4. Developed staging models.
5. Created dimension tables.
6. Created fact tables.
7. Developed analytical data marts.
8. Implemented data quality tests.
9. Executed dbt models and validated results.

**Gold model structure:**

```text
models/
    |
    ├── staging/
    |     ├── source.yaml
    |     └── stg_*.sql
    |
    ├── dimensions/
    |     ├── dim_customers.sql
    |     ├── dim_products.sql
    |     ├── dim_sellers.sql
    |     └── dim_date.sql
    |
    ├── facts/
    |     ├── fact_orders.sql
    |     ├── fact_order_items.sql
    |     ├── fact_payments.sql
    |     └── fact_reviews.sql
    |
    └── marts/
          ├── mart_sales_performance.sql
          ├── mart_product_performance.sql
          ├── mart_customer_analytics.sql
          ├── mart_delivery_performance.sql
          ├── mart_payment_analytics.sql
          └── mart_review_analytics.sql
```

**Output:**

- 9 staging models
- 4 dimension models
- 4 fact models
- 6 analytical marts
- 14 dbt tests passed

All six Gold analytical marts were successfully created.
<img width="1463" height="898" alt="Screenshot 2026-12-07 224023" src="https://github.com/user-attachments/assets/efd6345a-3f0e-45d3-9299-272f658f2640" />
<img width="1564" height="936" alt="Screenshot 2026-12-07 224039" src="https://github.com/user-attachments/assets/43a58902-a9a2-41a6-a8ff-24fedb7a9cb6" />



---

### Stage 6: Docker and Apache Airflow Setup

**Objective:** Configure a containerized Airflow environment for pipeline orchestration.

**Tools used:**
- Docker Desktop
- Docker Compose
- Apache Airflow 2.10.5
- PostgreSQL
- Python

**Commands used:**

```powershell
docker --version
docker compose version
docker info
```

Build and start the Airflow environment:

```powershell
docker compose -f .\docker\docker-compose.yaml up -d --build
```

Check running containers:

```powershell
docker compose -f .\docker\docker-compose.yaml ps
```

Check DAG import errors:

```powershell
docker compose -f .\docker\docker-compose.yaml exec airflow-scheduler airflow dags list-import-errors
```

List available DAGs:

```powershell
docker compose -f .\docker\docker-compose.yaml exec airflow-scheduler airflow dags list
```

**Development flow:**

1. Installed Docker Desktop.
2. Configured WSL 2.
3. Created a custom Airflow Docker image.
4. Installed required Python and Azure dependencies.
5. Configured Docker Compose services.
6. Connected project folders to the Airflow containers.
7. Initialized the Airflow metadata database.
8. Created the Olist Airflow DAG.
9. Verified DAG availability and execution.

**Output:**

The Docker-based Airflow environment was successfully configured and the Olist DAG was registered.

---

### Stage 7: Airflow Pipeline Automation

**Objective:** Automate PostgreSQL-to-Azure Bronze data ingestion using Airflow.

**Implemented workflow:**

```text
       AIRFLOW DAG
            |
            v
    CONNECT TO NEON
            |
            v
    READ POSTGRES TABLES
            |
            v
     CREATE CSV FILES
            |
            v
    CONNECT TO AZURE
            |
            v
    UPLOAD TO BRONZE
            |
            v
      TASK SUCCESS
```

**Command used to trigger the DAG:**

```powershell
docker compose -f .\docker\docker-compose.yaml exec airflow-scheduler airflow dags trigger olist_pipeline
```

Check DAG execution:

```powershell
docker compose -f .\docker\docker-compose.yaml exec airflow-scheduler airflow dags list-runs -d olist_pipeline
```

Check task status:

```powershell
docker compose -f .\docker\docker-compose.yaml exec airflow-scheduler airflow tasks states-for-dag-run olist_pipeline manual__2026-12-07T16:34:39+00:00
```

**Output:**

The `upload_to_azure_bronze` task completed successfully.

The successful run processed all nine source tables and uploaded their CSV files to Azure Bronze.
<img width="1901" height="946" alt="Screenshot 2026-12-07 221338" src="https://github.com/user-attachments/assets/06a3c193-723e-4bad-869e-2bb6e56c3764" />


---

## 6. Final Project Results

### Data Layer Results

| Layer | Technology | Result |
|---|---|---|
| Source | Neon PostgreSQL | 9 datasets loaded |
| Bronze | Azure Data Lake Gen2 | 9 raw CSV files |
| Silver | Databricks + PySpark | 9 Delta datasets |
| Gold | dbt + Databricks | 4 dimensions, 4 facts and 6 marts |

### Gold Data Mart Results

| Data Mart | Records |
|---|---:|
| mart_sales_performance | 616 |
| mart_product_performance | 32,951 |
| mart_customer_analytics | 96,219 |
| mart_delivery_performance | 8 |
| mart_payment_analytics | 5 |
| mart_review_analytics | 5 |

### Validation Results

- All nine Bronze CSV files verified in Azure.
- All nine Silver datasets validated.
- All six Gold marts created successfully.
- Fourteen dbt tests passed.
- Airflow Bronze upload task completed successfully.
  <img width="1901" height="946" alt="Screenshot 2026-12-07 221338" src="https://github.com/user-attachments/assets/e92b110b-627e-4b7f-92fd-18b3564ed929" />


---

## 7. Errors Encountered and Solutions

During development, several environment, connectivity and configuration issues were encountered.

| Stage | Error / Issue | Solution Implemented |
|---|---|---|
| Python Setup | `pip` command not recognized | Used `py -m pip` |
| PostgreSQL | Database connection configuration issues | Configured Neon connection through environment variables |
| Azure | Storage authentication and filesystem configuration errors | Configured ADLS Gen2, storage credentials and external locations |
| Databricks | `fs.azure.account.key` configuration error | Corrected storage authentication using Unity Catalog storage credentials and external locations |
| Databricks | Cluster creation failed because of regional compute quota | Used an available Serverless SQL Warehouse for dbt execution |
| dbt | Incorrect staging model filename | Corrected the model filename and reran the staging models |
| dbt | Missing staging model dependency in facts | Built the required staging model before executing dependent fact models |
| dbt | Example models referenced missing tables | Removed unused sample example models and their configuration |
| dbt | Initial data quality test failures | Removed irrelevant example tests and retained the project's 14 relevant tests |
| Docker | Docker Desktop and WSL startup issues | Updated WSL and verified Docker Engine |
| Airflow | Webserver startup and Gunicorn timeout | Reduced the Airflow webserver worker count |
| Airflow | DAG import and dependency issues | Built a custom Airflow image with the required dependencies |
| Airflow | Intermittent Neon DNS resolution failures | Configured container DNS and added database connection retry handling |
| Azure Upload | Intermittent storage read timeouts | Increased storage connection/read timeouts and configured retry settings |
| Git | Repository initialized at the user-folder level | Created a separate Git repository inside the Olist project directory |

### Important Troubleshooting Improvements

**1. Database Connection Retry**

Implemented a retry mechanism in the database connection helper to handle temporary connection failures.

**2. Azure Upload Reliability**

Configured longer connection and read timeouts, with retry settings for Azure Storage operations.

**3. Docker Networking**

Configured explicit DNS servers in the Airflow Docker Compose configuration to improve external hostname resolution.

**4. Git Repository Isolation**

Initialized Git inside the project directory to prevent personal Windows folders from being included in the repository.

---

## 8. Project Folder Structure

```text
Data Engineer Micrososft/
|
├── Airflow/
│   ├── dags/
│   │   └── olist_pipeline.py
│   ├── logs/
│   └── plugins/
|
├── azure_project/
│   └── bronze/
│       ├── storage_config.py
│       └── upload_to_bronze.py
|
├── Databricks/
│   └── Silver processing notebooks
|
├── dbt/
│   └── olist_dbt/
│       ├── models/
│       │   ├── staging/
│       │   ├── dimensions/
│       │   ├── facts/
│       │   └── marts/
│       └── dbt_project.yml
|
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yaml
|
├── ingestion/
│   ├── database.py
│   ├── ingest_olist.py
│   ├── test_connection.py
│   └── validation.py
|
├── postgresql/
│   ├── create_olist_tables.sql
│   └── data_quality_checks.sql
|
├── tests/
│   ├── test_database.py
│   ├── test_ingestion.py
│   └── test_validation.py
|
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The folder structure above documents the main project components. Include the Databricks notebook directory and other folders in the final repository structure if they are present in your local project.*

---

## 9. Configuration and Execution

### Prerequisites

- Python 3.11
- Docker Desktop
- WSL 2
- Neon PostgreSQL account
- Azure Storage account with ADLS Gen2 enabled
- Azure Databricks workspace
- Databricks SQL Warehouse
- Git

### Environment Variables

Create a `.env` file in the project root.

Configure the following variables with your own credentials:

```env
DATABASE_URL=your_neon_postgresql_connection_string

AZURE_STORAGE_CONNECTION_STRING=your_azure_storage_connection_string

AZURE_STORAGE_FILESYSTEM=olist-data
```

For dbt, configure the Databricks connection in your local dbt profile and supply the Databricks token through an environment variable.

**Security:** Never commit `.env`, database passwords, Azure connection strings or Databricks access tokens to GitHub.

### Run the Ingestion Process

```powershell
.venv\Scripts\Activate.ps1

py -m ingestion.test_connection

py -m ingestion.ingest_olist
```

### Run Airflow

```powershell
docker compose -f .\docker\docker-compose.yaml up -d --build
```

Trigger the Olist pipeline:

```powershell
docker compose -f .\docker\docker-compose.yaml exec airflow-scheduler airflow dags trigger olist_pipeline
```

### Run dbt

```powershell
dbt debug --project-dir .\dbt\olist_dbt --profiles-dir "$env:USERPROFILE\.dbt"

dbt run --project-dir .\dbt\olist_dbt

dbt test --project-dir .\dbt\olist_dbt
```

Silver processing is performed through the developed Databricks notebook.

---

## 10. Key Learnings

Through this project, I gained practical experience in:

- Building Python-based ETL pipelines.
- Connecting Python applications to PostgreSQL.
- Working with cloud storage using Azure Data Lake Storage Gen2.
- Understanding and implementing Medallion Architecture.
- Processing large datasets using PySpark.
- Working with Delta Lake and Unity Catalog.
- Developing SQL transformations using dbt.
- Creating fact tables, dimension tables and analytical marts.
- Implementing data quality checks.
- Containerizing applications using Docker.
- Automating ingestion workflows using Apache Airflow.
- Debugging database connectivity, cloud authentication and networking issues.
- Managing project source code using Git.

---

## 11. Future Improvements

Potential enhancements for future development:

- Extend Airflow orchestration to trigger Databricks Silver processing and dbt Gold transformations.
- Implement automated CI/CD using GitHub Actions.
- Add more advanced data quality and pipeline monitoring.
- Implement incremental ingestion and processing.
- Improve pipeline logging and failure notifications.

---

## 12. Conclusion

This project demonstrates the implementation of a cloud-based Data Engineering pipeline using Python, PostgreSQL, Azure Data Lake Storage Gen2, Databricks, PySpark, dbt, Docker and Apache Airflow.

It provided hands-on experience with data ingestion, cloud storage, data transformation, analytical modeling, data quality validation, orchestration and troubleshooting.

The completed solution establishes a Bronze, Silver and Gold data architecture and automates the PostgreSQL-to-Azure Bronze ingestion process using Apache Airflow.




## Challenges Faced and Solutions

During the development of this project, I faced several technical issues while working with Python, PostgreSQL, Azure, Databricks, dbt, Docker and Airflow.

The major challenges and solutions are listed below.

1. **Python pip Command Issue:** The `pip` command was not recognized in PowerShell. Solved it by using `py -m pip` to install the required packages.

2. **PostgreSQL Connection Issue:** Faced connection configuration problems while connecting Python to Neon PostgreSQL. Resolved them by correcting the database connection string and environment variables.

3. **Duplicate Records:** Found duplicate records in the geolocation and review datasets. Handled them during ingestion to maintain data quality.

4. **Date Format Issues:** Some date columns required special parsing. Used proper date and timestamp conversion during data ingestion.

5. **Azure Storage Configuration:** Faced difficulties configuring Azure Data Lake Storage Gen2. Resolved them by enabling hierarchical namespace and creating the required filesystem.

6. **Databricks Storage Authentication:** Encountered a storage key configuration error while accessing Azure files. Resolved it using Unity Catalog storage credentials and external locations.

7. **Databricks Cluster Quota Issue:** Cluster creation failed because the selected Azure region did not have sufficient compute quota. Used the available Serverless SQL Warehouse for dbt execution.

8. **Databricks Permission Issues:** Faced access problems while working with external locations. Corrected the required storage permissions and access configuration.

9. **dbt Model Naming Error:** A staging model was not created because of an incorrect filename. Corrected the filename and executed the model again.

10. **dbt Model Dependency Error:** The payment fact model initially failed because its staging dependency was missing. Created the required staging model and reran the fact model.

11. **dbt Example Model Errors:** Default sample models generated during dbt initialization caused test failures. Removed unused example models and configurations.

12. **dbt Test Failures:** Initial tests included irrelevant example tests. Cleaned up the test configuration and successfully passed all 14 project tests.

13. **Docker and WSL Issues:** Docker Desktop faced startup problems due to WSL configuration. Updated WSL and verified the Docker environment.

14. **Airflow Webserver Timeout:** The Airflow webserver experienced startup timeout issues. Reduced the worker count and restarted the affected containers.

15. **Airflow Dependency Issues:** The default Airflow image did not contain all required project packages. Created a custom Dockerfile and installed the necessary dependencies.

16. **Database DNS and Azure Upload Issues:** Airflow experienced intermittent Neon DNS failures and Azure upload timeouts. Configured Docker DNS, added database connection retries, increased Azure timeouts and used chunk-based uploads.

17. **Git Repository Configuration:** Git initially identified the parent Windows user directory as the repository root. Created a separate Git repository inside the Olist project folder and configured `.gitignore` to protect sensitive files.

### Key Takeaway

Working through these issues helped me understand database connectivity, cloud storage configuration, data quality, SQL transformations, containerization and workflow orchestration. It also improved my ability to debug errors and validate each stage of a Data Engineering pipeline.
