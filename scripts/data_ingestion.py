# scripts/data_ingestion.py (simplified)
import pandas as pd
import mysql.connector
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database_config import MYSQL_CONFIG

def ingest_csv_to_mysql(csv_path):
    df = pd.read_csv(csv_path)
    
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    
    # Insert data (tables already created by setup.sh)
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO flight_data_staging 
            (airline, source, source_name, destination, destination_name, 
             departure_datetime, arrival_datetime, duration_hrs, stopovers, 
             aircraft_type, class, booking_source, base_fare_bdt, 
             tax_surcharge_bdt, total_fare_bdt, seasonality, days_before_departure)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, tuple(row))
    
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Ingested {len(df)} rows to MySQL")

if __name__ == "__main__":
    ingest_csv_to_mysql('data/Flight_Price_Dataset_of_Bangladesh.csv')
