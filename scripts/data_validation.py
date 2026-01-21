# scripts/data_validation.py
import mysql.connector
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database_config import MYSQL_CONFIG

def validate_flight_data():
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    
    validation_results = {}
    
    # Check 1: Required columns exist and not null
    cursor.execute("""
        SELECT COUNT(*) FROM flight_data_staging 
        WHERE airline IS NULL OR source IS NULL OR destination IS NULL 
        OR base_fare_bdt IS NULL OR total_fare_bdt IS NULL
    """)
    null_count = cursor.fetchone()[0]
    validation_results['null_values'] = null_count
    
    # Check 2: Validate fare values (positive numbers)
    cursor.execute("""
        SELECT COUNT(*) FROM flight_data_staging 
        WHERE base_fare_bdt < 0 OR tax_surcharge_bdt < 0 OR total_fare_bdt < 0
    """)
    negative_fares = cursor.fetchone()[0]
    validation_results['negative_fares'] = negative_fares
    
    # Check 3: Total fare calculation
    cursor.execute("""
        SELECT COUNT(*) FROM flight_data_staging 
        WHERE ABS(total_fare_bdt - (base_fare_bdt + tax_surcharge_bdt)) > 0.01
    """)
    fare_mismatch = cursor.fetchone()[0]
    validation_results['fare_calculation_errors'] = fare_mismatch
    
    cursor.close()
    conn.close()
    
    print("Validation Results:")
    for check, count in validation_results.items():
        print(f"- {check}: {count} issues found")
    
    return validation_results

if __name__ == "__main__":
    validate_flight_data()
