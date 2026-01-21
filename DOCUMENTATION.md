# Flight Price Analysis Pipeline - Documentation

## Project Overview

This project implements an end-to-end data pipeline using Apache Airflow to process and analyze flight price data for Bangladesh. The pipeline ingests raw CSV data, validates and transforms it, computes key performance indicators (KPIs), and stores the final results in a PostgreSQL database.

## Pipeline Architecture

### System Architecture
```
CSV Data → MySQL (Staging) → Data Validation → Data Transformation → PostgreSQL (Analytics) → KPI Tables
```

### Technology Stack
- **Orchestration**: Apache Airflow 3.1.5 (Docker)
- **Staging Database**: MySQL 8.0 (Docker Container)
- **Analytics Database**: PostgreSQL 16 (Docker Container)
- **Data Processing**: Python with pandas, mysql-connector-python, psycopg2
- **Infrastructure**: Docker Compose

### Database Architecture
1. **MySQL (Staging)**: Raw data storage with full CSV structure (17 columns)
2. **PostgreSQL (Analytics)**: Clean data storage with essential columns (9 columns)
3. **KPI Tables**: Pre-calculated metrics for fast dashboard queries

## Pipeline Execution Flow

### DAG Structure: `flight_price_analysis_pipeline`

The pipeline consists of 4 sequential tasks:

#### 1. Data Ingestion (`ingest_csv_to_mysql`)
- **Purpose**: Load raw CSV data into MySQL staging table
- **Input**: `Flight_Price_Dataset_of_Bangladesh.csv` (57,000 rows)
- **Output**: MySQL `flight_data_staging` table
- **Process**:
  - Creates database and table if not exists
  - Inserts all 17 columns from CSV
  - Maintains original data types and structure

#### 2. Data Validation (`validate_data_quality`)
- **Purpose**: Check data quality and identify issues
- **Validation Checks**:
  - **Null Values**: Check for missing critical fields (airline, source, destination, total_fare)
  - **Negative Fares**: Identify invalid negative fare amounts
  - **Fare Calculations**: Verify Total Fare = Base Fare + Tax & Surcharge
- **Results Found**:
  - 0 null values
  - 0 negative fares
  - 2,522 fare calculation errors

#### 3. Data Transformation (`transform_and_clean_data`)
- **Purpose**: Clean and fix data quality issues
- **Transformations Applied**:
  - Remove rows with critical null values
  - Convert negative fares to absolute values
  - Recalculate total fare where mismatches exist
- **Results**:
  - Fixed 2,522 fare calculation errors
  - Data ready for analytics processing

#### 4. Data Loading (`load_to_postgres_and_calculate_kpis`)
- **Purpose**: Transfer clean data to analytics database and compute KPIs
- **Process**:
  - Load transformed data to PostgreSQL `flight_data` table
  - Calculate and populate KPI tables
  - Ensure data consistency across analytics database

## KPI Definitions and Computation Logic

### 1. Average Fare by Airline
- **Definition**: Mean total fare amount grouped by airline
- **Computation**: `AVG(total_fare_bdt) GROUP BY airline`
- **Business Value**: Compare pricing strategies across airlines

### 2. Most Popular Routes
- **Definition**: Source-destination pairs ranked by booking frequency
- **Computation**: `COUNT(*) GROUP BY source, destination`
- **Format**: "SOURCE-DESTINATION" (e.g., "DAC-CCU")
- **Business Value**: Identify high-demand travel routes

### 3. Seasonal Fare Analysis
- **Definition**: Average fares and booking counts by season
- **Seasons Identified**:
  - Regular: Standard pricing periods
  - Winter Holidays: December-January peak season
  - Eid: Religious holiday premium pricing
- **Computation**: `AVG(total_fare_bdt), COUNT(*) GROUP BY seasonality`
- **Business Value**: Understand seasonal pricing patterns

## Data Quality Results

### Validation Summary
- **Total Records Processed**: 57,000
- **Data Quality Issues**:
  - Null values in critical fields: 0
  - Negative fare values: 0
  - Fare calculation mismatches: 2,522 (4.4%)

### Transformation Results
- **Records Cleaned**: 57,000
- **Fare Calculations Fixed**: 2,522
- **Final Clean Records**: 57,000

## Challenges Encountered and Solutions

### 1. Airflow Version Compatibility
- **Challenge**: DAG failed to load due to deprecated `schedule_interval` parameter
- **Error**: `TypeError: DAG.__init__() got an unexpected keyword argument 'schedule_interval'`
- **Solution**: Updated to Airflow 3.x syntax using `schedule='@daily'`

### 2. Database Connectivity Issues
- **Challenge**: Airflow containers couldn't connect to host system databases
- **Error**: `Connection refused` and `Unknown MySQL server host 'host.docker.internal'`
- **Root Cause**: Docker networking limitations on Linux systems
- **Solution**: Migrated to containerized databases using Docker Compose
  - Added MySQL 8.0 container for staging
  - Added separate PostgreSQL 16 container for analytics
  - Used Docker service names for connectivity

### 3. Missing Python Dependencies
- **Challenge**: Required packages not available in Airflow containers
- **Error**: Import errors for `mysql-connector-python`, `pandas`, `psycopg2`
- **Solution**: Added packages to `_PIP_ADDITIONAL_REQUIREMENTS` environment variable

### 4. File Access in Containers
- **Challenge**: Scripts and data files not accessible from Airflow containers
- **Error**: `No such file or directory` for scripts and SQL files
- **Solution**: Added volume mounts for `scripts/`, `sql/`, `data/`, and `.env` directories

### 5. Database Schema Creation
- **Challenge**: Tables didn't exist in new containerized databases
- **Error**: `Table 'flight_staging.flight_data_staging' doesn't exist`
- **Solution**: Enhanced ingestion script to create tables automatically using SQL files

### 6. PostgreSQL Syntax Differences
- **Challenge**: MySQL-specific syntax in KPI queries failed on PostgreSQL
- **Error**: `syntax error at or near "DUPLICATE"`
- **Solution**: Replaced MySQL `ON DUPLICATE KEY UPDATE` with PostgreSQL-compatible `DELETE` and `INSERT` pattern

## Project Structure

```
module5.3/
├── dags/
│   └── flight_price_pipeline.py          # Main Airflow DAG
├── scripts/
│   ├── data_ingestion.py                 # CSV to MySQL staging
│   ├── data_validation.py                # Data quality checks
│   ├── data_transformation.py            # Data cleaning
│   └── data_loading.py                   # MySQL to PostgreSQL transfer
├── sql/
│   ├── create_staging_table.sql          # MySQL table schema
│   ├── create_analytics_tables.sql       # PostgreSQL schemas
│   └── kpi_queries.sql                   # KPI calculation queries
├── config/
│   └── database_config.py                # Database connection configs
├── data/
│   └── Flight_Price_Dataset_of_Bangladesh.csv
├── images/                               # Screenshots and documentation
├── docker-compose.yaml                   # Infrastructure definition
├── .env                                  # Environment variables
└── requirements.txt                      # Python dependencies
```

## Infrastructure Configuration

### Docker Services
- **Airflow Components**: API Server, Scheduler, Worker, Triggerer
- **Databases**: MySQL (staging), PostgreSQL (analytics), PostgreSQL (Airflow metadata)
- **Message Broker**: Redis for Celery task queue

### Port Mappings
- Airflow Web UI: `localhost:8081`
- MySQL: `localhost:3307`
- PostgreSQL Analytics: `localhost:5433`

## Performance Metrics

### Pipeline Execution Time
- **Data Ingestion**: ~2 minutes (57,000 rows)
- **Data Validation**: ~30 seconds
- **Data Transformation**: ~45 seconds
- **Data Loading & KPIs**: ~1 minute
- **Total Pipeline Runtime**: ~4 minutes

### Data Volume
- **Source CSV**: 57,000 records, 17 columns
- **Staging Database**: 57,000 records (full structure)
- **Analytics Database**: 57,000 records (9 essential columns)
- **KPI Tables**: 3 summary tables with aggregated metrics

## Conclusion

The Flight Price Analysis Pipeline successfully demonstrates a complete ETL workflow using modern data engineering tools. The pipeline processes 57,000 flight records, performs comprehensive data validation, and generates business-ready KPIs for analysis. The containerized architecture ensures reproducibility and scalability, while the Airflow orchestration provides reliable workflow management.

The project overcame several technical challenges related to Docker networking, database connectivity, and version compatibility, resulting in a robust and maintainable data pipeline solution.