#!/bin/bash
# setup.sh - Initialize databases and tables

echo "Setting up databases..."

# Load environment variables
source .env

# Setup MySQL
echo "Creating MySQL database and tables..."
mysql -h $MYSQL_HOST -P $MYSQL_PORT -u $MYSQL_USER -p$MYSQL_PASSWORD < sql/create_staging_table.sql

# Setup PostgreSQL  
echo "Creating PostgreSQL database and tables..."
# Create database (PostgreSQL doesn't support IF NOT EXISTS for databases)
PGPASSWORD=$POSTGRES_PASSWORD createdb -h $POSTGRES_HOST -p $POSTGRES_PORT -U $POSTGRES_USER $POSTGRES_DATABASE 2>/dev/null || echo "Database may already exist"

# Create tables
PGPASSWORD=$POSTGRES_PASSWORD psql -h $POSTGRES_HOST -p $POSTGRES_PORT -U $POSTGRES_USER -d $POSTGRES_DATABASE < sql/create_analytics_tables.sql

echo "Database setup completed!"
