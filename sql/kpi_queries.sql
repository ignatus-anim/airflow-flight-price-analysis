-- sql/kpi_queries.sql
-- KPI calculation queries for flight price analysis

-- Clear existing data
DELETE FROM avg_fare_by_airline;
DELETE FROM popular_routes;
DELETE FROM seasonal_fare_analysis;

-- 1. Average Fare by Airline
INSERT INTO avg_fare_by_airline (airline, avg_fare)
SELECT airline, AVG(total_fare_bdt) as avg_fare
FROM flight_data
GROUP BY airline;

-- 2. Most Popular Routes (Source-Destination pairs)
INSERT INTO popular_routes (route, booking_count)
SELECT CONCAT(source, '-', destination) as route, COUNT(*) as booking_count
FROM flight_data
GROUP BY source, destination
ORDER BY booking_count DESC;

-- 3. Seasonal Fare Analysis
INSERT INTO seasonal_fare_analysis (seasonality, avg_fare, booking_count)
SELECT seasonality, AVG(total_fare_bdt) as avg_fare, COUNT(*) as booking_count
FROM flight_data
GROUP BY seasonality;
