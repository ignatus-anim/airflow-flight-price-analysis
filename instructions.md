# Airflow Project: Flight Price Analysis

**Objective**

Develop an end-to-end data pipeline using **Apache Airflow** to process and analyze flight price
data for Bangladesh. The pipeline must ingest raw CSV data, validate and transform it, compute
key performance indicators (KPIs), and store the final results in a PostgreSQL database for
further analysis.

**Technologies**

- **Airflow** (workflow orchestration)
- **MySQL** (staging database)
- **PostgreSQL** (analytics database)
- **Python** (data processing)
- **CSV File Source** : Flight Price Dataset of Bangladesh (Kaggle)

**Pipeline Components & Requirements**

**1. Data Ingestion**
    - **Input:** Flight_Price_Dataset_of_Bangladesh.csv
    - **Task:** Load the CSV data into a staging table in **MySQL**.
    - **Validation:** Ensure all data from the CSV is correctly inserted with appropriate column
       types matching the original structure.
**2. Data Validation**
    - **Checks to Implement:**
       o All required columns exist: Airline, Source, Destination, Base Fare, Tax &
          Surcharge, Total Fare.
       o Handle missing or null values.

```
o Validate data types (e.g., numeric fare values, non-empty strings for categorical
fields).
```
```
o Flag or correct any inconsistencies (e.g., negative fares or invalid city names).
```
**3. Data Transformation & KPI Computation**
    - **Transformation:**
       o If not already present, calculate Total Fare = Base Fare + Tax & Surcharge.
    - **KPI Metrics to Compute:**
       o **Average Fare by Airline**


```
o Seasonal Fare Variation :
```
```
▪ Define peak seasons (e.g., Eid, Winter holidays).
▪ Compare average fares during peak vs. non-peak seasons.
```
```
o Booking Count by Airline
o Most Popular Routes :
```
```
▪ Identify top source-destination pairs by booking count.
```
**4. Data Loading into PostgreSQL**
    - **Task:** Transfer the transformed and enriched data to a PostgreSQL database.
    - **Goal:** Ensure minimal latency and data consistency during transfer.

**Documentation**

- A comprehensive report including:
    o Pipeline architecture and execution flow.

```
o Description of each Airflow DAG/task.
o KPI definitions and computation logic.
```
```
o Challenges encountered and how they were resolved.
```

