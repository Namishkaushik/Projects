import requests
import pandas as pd

LAT, LON = 28.61, 77.21  # central Delhi

# Air quality (last 7 days)
aq = requests.get(
    "https://air-quality-api.open-meteo.com/v1/air-quality",
    params={
        "latitude": LAT, "longitude": LON,
        "hourly": "pm2_5,pm10,us_aqi",
        "past_days": 7, "forecast_days": 1,
        "timezone": "Asia/Kolkata",
    },
    timeout=30,
)
aq.raise_for_status()
aq_df = pd.DataFrame(aq.json()["hourly"])

# Wind (last 7 days)
wind = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": LAT, "longitude": LON,
        "hourly": "wind_speed_10m,wind_direction_10m",
        "past_days": 7, "forecast_days": 1,
        "timezone": "Asia/Kolkata",
    },
    timeout=30,
)
wind.raise_for_status()
wind_df = pd.DataFrame(wind.json()["hourly"])

# Merge on the hour
df = aq_df.merge(wind_df, on="time")
df["time"] = pd.to_datetime(df["time"])

print(df.shape)
print(df.head())
print(df.tail())
print(df.isna().sum())