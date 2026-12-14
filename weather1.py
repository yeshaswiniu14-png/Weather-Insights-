# Weather App - Step 1: fetch live weather for Bengaluru
import requests

URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 12.97,
    "longitude": 77.59,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
}

try:
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.exceptions.RequestException:
    print("Could not reach the weather service. Check your internet.")
    raise SystemExit

current = data["current"]
units = data["current_units"]

print("Weather in Bengaluru")
print("Temperature:", current["temperature_2m"], units["temperature_2m"])
print("Humidity:", current["relative_humidity_2m"], units["relative_humidity_2m"])
print("Wind:", current["wind_speed_10m"], units["wind_speed_10m"])
print("\nWeather data by Open-Meteo.com")