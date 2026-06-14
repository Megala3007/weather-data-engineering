import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:2430@localhost:5432/weather_dw"
)

df = pd.read_csv("weather.csv")

df.to_sql(
    "weather_raw",
    engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully!")