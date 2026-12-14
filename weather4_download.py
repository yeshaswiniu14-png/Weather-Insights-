# Weather App - Stage 4a: download one year of past weather and save it to a CSV
from datetime import date, timedelta

import pandas as pd
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"
FILE = "weather_history.csv"


def get_coordinates(city):
    """Turn a city name into (name, latitude, longitude), or None."""
    params = {"name": city, "count": 1, "language": "en"}
    response = requests.get(GEO_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    if "results" not in data:
        return None

    place = data["results"][0]
    return place["name"], place["latitude"], place["longitude"]


def get_history(latitude, longitude):
    """Fetch daily weather for the 365 days ending one week ago."""
    # The newest days may be incomplete, so we stop a week before today
    end = date.today() - timedelta(days=7)
    start = end - timedelta(days=364)

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max",
        "timezone": "auto",
    }
    response = requests.get(ARCHIVE_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


city = input("Which city's history do you want? ").strip()

try:
    place = get_coordinates(city)
    if place is None:
        print("I couldn't find that city. Check the spelling.")
        raise SystemExit
    name, lat, lon = place
    print(f"Downloading one year of weather for {name}...")
    data = get_history(lat, lon)
except requests.exceptions.RequestException:
    print("Could not reach the weather service. Check your internet.")
    raise SystemExit

# The API sends one list per column, which pandas turns into a table directly
df = pd.DataFrame(data["daily"])

df = df.rename(columns={
    "time": "date",
    "temperature_2m_max": "temp_max",
    "temperature_2m_min": "temp_min",
    "precipitation_sum": "rain_mm",
    "wind_speed_10m_max": "wind_max",
})
df.insert(0, "city", name)

df.to_csv(FILE, index=False)

print(f"\nSaved {len(df)} days to {FILE}")
print(df.head())
print("\nWeather data by Open-Meteo.com")