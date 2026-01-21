# Flight Price Analysis Pipeline

An end-to-end data pipeline using Apache Airflow to process and analyze flight price data for Bangladesh.

## Overview

This project implements a complete ETL pipeline that ingests 57,000 flight records from CSV, validates and transforms the data, and generates business intelligence KPIs for flight pricing analysis.

## Features

- ✅ Automated data ingestion from CSV to MySQL staging
- ✅ Comprehensive data validation and quality checks
- ✅ Data transformation and cleaning
- ✅ KPI computation (Average Fare, Popular Routes, Seasonal Analysis)
- ✅ PostgreSQL analytics database with pre-calculated metrics
- ✅ Fully containerized with Docker Compose
- ✅ Orchestrated with Apache Airflow

## Tech Stack

- **Orchestration**: Apache Airflow 3.1.5
- **Staging DB**: MySQL 8.0
- **Analytics DB**: PostgreSQL 16
- **Language**: Python 3.12
- **Infrastructure**: Docker & Docker Compose

## Quick Start

### Prerequisites

- Docker & Docker Compose
- 4GB+ RAM
- 10GB+ disk space

### Installation

1. **Clone the repository**
```bash
cd module5.3
```

2. **Configure environment**
```bash
# .env file is already configured with:
# - MySQL container connection
# - PostgreSQL container connection
# - Airflow settings
```

3. **Start the pipeline**
```bash
# Start all services
docker-compose up -d

# Check services are running
docker-compose ps
```

4. **Access Airflow UI**
```
URL: http://localhost:8081
Username: airflow
Password: airflow
```

5. **Trigger the DAG**
- Navigate to DAGs page
- Find `flight_price_analysis_pipeline`
- Click the play button to trigger

## Project Structure

```
module5.3/
├── dags/                    # Airflow DAG definitions
├── scripts/                 # Python ETL scripts
├── sql/                     # Database schemas and queries
├── config/                  # Database configurations
├── data/                    # Source CSV data
├── images/                  # Documentation screenshots
├── docker-compose.yaml      # Infrastructure setup
├── .env                     # Environment variables
└── requirements.txt         # Python dependencies
```

## Pipeline Tasks

1. **ingest_csv_to_mysql** - Load CSV data to MySQL staging
2. **validate_data_quality** - Check for nulls, negatives, calculation errors
3. **transform_and_clean_data** - Fix data quality issues
4. **load_to_postgres_and_calculate_kpis** - Transfer to analytics DB and compute KPIs

## KPIs Generated

- **Average Fare by Airline** - Compare pricing across carriers
- **Most Popular Routes** - Top source-destination pairs by volume
- **Seasonal Fare Analysis** - Peak vs non-peak pricing patterns

## Database Access

### MySQL (Staging)
```bash
docker exec -it module53-mysql-1 mysql -u root -pLocalMysqL@1234
USE flight_staging;
SELECT COUNT(*) FROM flight_data_staging;
```

### PostgreSQL (Analytics)
```bash
docker exec -it module53-postgres-analytics-1 psql -U postgres -d flight_analytics
\dt
SELECT * FROM avg_fare_by_airline LIMIT 5;
```

## Monitoring

- **Airflow UI**: http://localhost:8081
- **Task Logs**: Available in Airflow UI for each task execution
- **Database Ports**:
  - MySQL: localhost:3307
  - PostgreSQL: localhost:5433

## Troubleshooting

### Services not starting
```bash
docker-compose down
docker-compose up -d
```

### Check logs
```bash
docker-compose logs airflow-worker
docker-compose logs mysql
```

### Reset everything
```bash
docker-compose down -v
docker-compose up -d
```

## Documentation

For detailed documentation including architecture, challenges, and solutions, see [DOCUMENTATION.md](DOCUMENTATION.md)

## Data Source

Flight Price Dataset of Bangladesh (Kaggle)
- 57,000 records
- 17 columns including airline, routes, fares, seasonality

## Performance

- **Pipeline Runtime**: ~4 minutes
- **Data Volume**: 57,000 records processed
- **Data Quality**: 2,522 fare calculations corrected

## License

Educational project for Data Engineering upskilling

## Author

Data Engineering Module 5.3 Project
