# Weather App - Step 3: 7-day forecast with analyst-style insights
import statistics
from datetime import datetime

import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# The API describes weather with numeric codes (WMO standard)
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Fog",
    51: "Light drizzle",
    53: "Drizzle",
    55: "Heavy drizzle",
    61: "Light rain",
    63: "Rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Rain showers",
    82: "Violent showers",
    95: "Thunderstorm",
    96: "Thunderstorm, hail",
    99: "Thunderstorm, hail",
}


def describe(code):
    """Turn a weather code into words."""
    return WEATHER_CODES.get(code, "Unknown")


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
    """Fetch current weather AND a 7-day forecast in one request."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
        "forecast_days": 7,
        "timezone": "auto",
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def build_days(daily):
    """Turn the API's separate lists into one list of day dictionaries."""
    days = []
    for i in range(len(daily["time"])):
        date = datetime.strptime(daily["time"][i], "%Y-%m-%d")
        days.append({
            "name": date.strftime("%a %d %b"),
            "min": daily["temperature_2m_min"][i],
            "max": daily["temperature_2m_max"][i],
            "rain": daily["precipitation_probability_max"][i] or 0,
            "code": daily["weather_code"][i],
        })
    return days


def print_forecast(days, unit):
    print(f"\n{'Day':<12}{'Low':>6}{'High':>7}{'Rain':>7}   Conditions")
    print("-" * 52)
    for d in days:
        print(f"{d['name']:<12}{d['min']:>6.1f}{d['max']:>7.1f}{d['rain']:>6}%   {describe(d['code'])}")
    print(f"(temperatures in {unit})")


def print_insights(days, unit):
    """Explain what the forecast means, like an analyst would."""
    print("\n----- WHAT THIS MEANS -----")

    hottest = max(days, key=lambda d: d["max"])
    coolest = min(days, key=lambda d: d["min"])
    avg_high = statistics.mean([d["max"] for d in days])

    print(f"* Hottest day: {hottest['name']} at {hottest['max']:.1f}{unit}")
    print(f"* Coolest night: {coolest['name']} at {coolest['min']:.1f}{unit}")
    print(f"* Average daytime high this week: {avg_high:.1f}{unit}")

    # Trend: compare the first 3 days with the last 3 days
    early = statistics.mean([d["max"] for d in days[:3]])
    late = statistics.mean([d["max"] for d in days[-3:]])
    change = late - early
    if change > 2:
        print(f"* Warming trend: the end of the week is about {change:.1f}{unit} hotter than the start.")
    elif change < -2:
        print(f"* Cooling trend: the end of the week is about {abs(change):.1f}{unit} cooler than the start.")
    else:
        print("* Temperatures stay fairly steady through the week.")

    # Rain: count days with a 50%+ chance
    rainy = [d for d in days if d["rain"] >= 50]
    if rainy:
        names = ", ".join(d["name"] for d in rainy)
        print(f"* Rain is likely on {len(rainy)} of {len(days)} days ({names}). Carry an umbrella!")
    else:
        print("* No day has a 50%+ chance of rain. Umbrella not needed.")


def main():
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
        unit = units["temperature_2m"]

        print(f"\nWeather in {name}, {country}")
        print(f"Now: {current['temperature_2m']}{unit}, "
              f"humidity {current['relative_humidity_2m']}{units['relative_humidity_2m']}, "
              f"wind {current['wind_speed_10m']} {units['wind_speed_10m']}")

        days = build_days(data["daily"])
        print_forecast(days, unit)
        print_insights(days, unit)
        print("\nWeather data by Open-Meteo.com")


if __name__ == "__main__":
    main()