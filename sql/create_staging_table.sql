CREATE DATABASE IF NOT EXISTS flight_staging;
USE flight_staging;

CREATE TABLE IF NOT EXISTS flight_data_staging (
    id INT AUTO_INCREMENT PRIMARY KEY,
    airline VARCHAR(100),
    source VARCHAR(10),
    source_name VARCHAR(200),
    destination VARCHAR(10),
    destination_name VARCHAR(200),
    departure_datetime DATETIME,
    arrival_datetime DATETIME,
    duration_hrs DECIMAL(10,6),
    stopovers VARCHAR(50),
    aircraft_type VARCHAR(50),
    class VARCHAR(50),
    booking_source VARCHAR(100),
    base_fare_bdt DECIMAL(15,2),
    tax_surcharge_bdt DECIMAL(15,2),
    total_fare_bdt DECIMAL(15,2),
    seasonality VARCHAR(50),
    days_before_departure INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
