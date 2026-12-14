# Weather App - Step 2: search any city
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city):
    """Turn a city name into (name, country, latitude, longitude), or None."""
    params = {"name": city, "count": 1, "language": "en"}
    response = requests.get(GEO_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    if "results" not in data:
        return None

    place = data["results"][0]
    return place["name"], place.get("country", ""), place["latitude"], place["longitude"]


def get_weather(latitude, longitude):
    """Fetch the current weather for a pair of coordinates."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto",
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


print("===== WEATHER APP =====")

while True:
    city = input("\nEnter a city (or type quit): ").strip()

    if city.lower() == "quit":
        print("Goodbye!")
        break
    if city == "":
        print("Please type a city name.")
        continue

    try:
        place = get_coordinates(city)
        if place is None:
            print("I couldn't find that city. Check the spelling.")
            continue

        name, country, lat, lon = place
        data = get_weather(lat, lon)
    except requests.exceptions.RequestException:
        print("Could not reach the weather service. Check your internet.")
        continue

    current = data["current"]
    units = data["current_units"]

    print(f"\nWeather in {name}, {country}")
    print(f"Temperature: {current['temperature_2m']} {units['temperature_2m']}")
    print(f"Humidity:    {current['relative_humidity_2m']} {units['relative_humidity_2m']}")
    print(f"Wind:        {current['wind_speed_10m']} {units['wind_speed_10m']}")
    print("\nWeather data by Open-Meteo.com")