# scripts/data_loading.py
import mysql.connector
import psycopg2
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database_config import MYSQL_CONFIG, POSTGRES_CONFIG

def load_to_postgres():
    # Connect to MySQL
    mysql_conn = mysql.connector.connect(**MYSQL_CONFIG)
    mysql_cursor = mysql_conn.cursor()
    
    # Connect to PostgreSQL
    postgres_conn = psycopg2.connect(**POSTGRES_CONFIG)
    postgres_cursor = postgres_conn.cursor()
    
    # Create PostgreSQL tables
    with open('sql/create_analytics_tables.sql', 'r') as f:
        postgres_cursor.execute(f.read())
    
    # Extract clean data from MySQL
    mysql_cursor.execute("""
        SELECT airline, source, destination, departure_datetime, 
               total_fare_bdt, seasonality, days_before_departure
        FROM flight_data_staging
        ORDER BY id
    """)
    
    # Load into PostgreSQL
    rows_inserted = 0
    for row in mysql_cursor.fetchall():
        postgres_cursor.execute("""
            INSERT INTO flight_data 
            (airline, source, destination, departure_datetime, 
             total_fare_bdt, seasonality, days_before_departure)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, row)
        rows_inserted += 1
    
    # Calculate and insert KPIs
    with open('sql/kpi_queries.sql', 'r') as f:
        kpi_queries = f.read()
        for query in kpi_queries.split(';'):
            if query.strip():
                postgres_cursor.execute(query)
    
    postgres_conn.commit()
    mysql_cursor.close()
    mysql_conn.close()
    postgres_cursor.close()
    postgres_conn.close()
    
    print(f"Loaded {rows_inserted} rows to PostgreSQL and calculated KPIs")

if __name__ == "__main__":
    load_to_postgres()
