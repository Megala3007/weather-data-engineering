import os
import requests
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# PostgreSQL connection
engine = create_engine(
    f"postgresql://postgres:{DB_PASSWORD}@localhost:5432/weather_dw"
)

# Cities to fetch
cities = [
    "Chennai",
    "Mumbai",
    "Bangalore",
    "Delhi",
    "Hyderabad"
]

records = []

for city in cities:
    try:

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={API_KEY}&units=metric"
        )

        response = requests.get(url)

        data = response.json()

        if response.status_code != 200:
            print(f"Failed to fetch data for {city}")
            print(data)
            continue

        record = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "weather": data["weather"][0]["main"]
        }

        records.append(record)

        print(f"Fetched data for {city}")

    except Exception as e:
        print(f"Error processing {city}: {e}")

# Create DataFrame
df = pd.DataFrame(records)

# Save CSV backup
df.to_csv("weather.csv", index=False)

print("\nCSV file created successfully")
print(df)

# Load into PostgreSQL
df.to_sql(
    "weather_raw",
    engine,
    if_exists="append",
    index=False
)

print("\nData loaded into PostgreSQL successfully")
print("ETL completed successfully!")