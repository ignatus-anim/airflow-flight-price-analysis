# scripts/data_transformation.py
import mysql.connector
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database_config import MYSQL_CONFIG

def transform_flight_data():
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    
    # Clean NULL values - remove rows with critical nulls
    cursor.execute("""
        DELETE FROM flight_data_staging 
        WHERE airline IS NULL OR source IS NULL OR destination IS NULL 
        OR total_fare_bdt IS NULL
    """)
    deleted_nulls = cursor.rowcount
    
    # Fix negative fares - set to absolute value
    cursor.execute("""
        UPDATE flight_data_staging 
        SET base_fare_bdt = ABS(base_fare_bdt),
            tax_surcharge_bdt = ABS(tax_surcharge_bdt),
            total_fare_bdt = ABS(total_fare_bdt)
        WHERE base_fare_bdt < 0 OR tax_surcharge_bdt < 0 OR total_fare_bdt < 0
    """)
    fixed_negatives = cursor.rowcount
    
    # Recalculate total fare where mismatch exists
    cursor.execute("""
        UPDATE flight_data_staging 
        SET total_fare_bdt = base_fare_bdt + tax_surcharge_bdt
        WHERE ABS(total_fare_bdt - (base_fare_bdt + tax_surcharge_bdt)) > 0.01
    """)
    fixed_calculations = cursor.rowcount
    
    conn.commit()
    cursor.close()
    conn.close()
    
    print(f"Transformation completed:")
    print(f"- Removed {deleted_nulls} rows with NULL values")
    print(f"- Fixed {fixed_negatives} negative fare values")
    print(f"- Corrected {fixed_calculations} fare calculations")

if __name__ == "__main__":
    transform_flight_data()
