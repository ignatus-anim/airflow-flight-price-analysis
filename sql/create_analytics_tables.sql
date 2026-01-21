
-- Main fact table
CREATE TABLE IF NOT EXISTS flight_data (
    id SERIAL PRIMARY KEY,
    airline VARCHAR(100),
    source VARCHAR(10),
    destination VARCHAR(10),
    departure_datetime TIMESTAMP,
    total_fare_bdt DECIMAL(15,2),
    seasonality VARCHAR(50),
    days_before_departure INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Pre-calculated KPI metrics tables
-- These store computed results for faster dashboard queries

-- KPI Table 1: Average fare by airline (pre-calculated metric)
CREATE TABLE IF NOT EXISTS avg_fare_by_airline (
    airline VARCHAR(100) PRIMARY KEY,
    avg_fare DECIMAL(15,2),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- KPI Table 2: Most popular routes by booking count (pre-calculated metric)
CREATE TABLE IF NOT EXISTS popular_routes (
    route VARCHAR(200) PRIMARY KEY,
    booking_count INT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- KPI Table 3: Seasonal fare analysis - peak vs non-peak (pre-calculated metric)
CREATE TABLE IF NOT EXISTS seasonal_fare_analysis (
    seasonality VARCHAR(50) PRIMARY KEY,
    avg_fare DECIMAL(15,2),
    booking_count INT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
