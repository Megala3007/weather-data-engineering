# Weather Data Engineering Pipeline

## Project Overview

This project is an end-to-end data engineering pipeline that extracts weather data from the OpenWeather API, transforms it using Python, stores it in PostgreSQL, and visualizes insights through Power BI.

## Architecture

OpenWeather API → Python ETL → PostgreSQL → SQL Analytics Layer → Power BI Dashboard

## Technologies Used

* Python
* PostgreSQL
* SQLAlchemy
* OpenWeather API
* Power BI
* Windows Task Scheduler
* Git & GitHub

## Features

* Automated weather data extraction
* Multi-city weather monitoring
* PostgreSQL data storage
* SQL-based analytics layer
* Power BI dashboard reporting
* Scheduled daily execution

## Cities Monitored

* Chennai
* Mumbai
* Bengaluru
* Hyderabad
* Delhi

## Database Tables

### weather_raw

Stores raw weather data collected from the API.

Columns:

* city
* temperature
* humidity
* pressure
* weather
* load_time

### weather_analytics

Stores aggregated weather metrics by city.

Columns:

* city
* avg_temperature
* avg_humidity
* avg_pressure

## Dashboard

The Power BI dashboard includes:

* Average Temperature (°C)
* Average Humidity (%)
* Average Pressure (hPa)
* Temperature by City
* Humidity by City
* Temperature Trend Over Time
* Weather Records Table

## Automation

The ETL pipeline is automated using Windows Task Scheduler and can run daily without manual intervention.

## Future Enhancements

* Apache Airflow orchestration
* dbt transformations
* Docker containerization
* Cloud deployment (AWS/Azure/GCP)
* Historical trend analytics
