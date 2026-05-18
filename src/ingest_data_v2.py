import requests
import json
import os
from zoneinfo import ZoneInfo
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

LOCATIONS = [

    # SOUTH EAST ASIA (5)
    {"name": "Jakarta", "lat": -6.2, "lon": 106.8},
    {"name": "Bangkok", "lat": 13.75, "lon": 100.5},
    {"name": "Singapore", "lat": 1.35, "lon": 103.82},
    {"name": "KualaLumpur", "lat": 3.14, "lon": 101.69},
    {"name": "Manila", "lat": 14.6, "lon": 120.98},

    # SOUTH AMERICA (5)
    {"name": "SaoPaulo", "lat": -23.55, "lon": -46.63},
    {"name": "RioDeJaneiro", "lat": -22.91, "lon": -43.17},
    {"name": "BuenosAires", "lat": -34.6, "lon": -58.38},
    {"name": "Lima", "lat": -12.05, "lon": -77.04},
    {"name": "Bogota", "lat": 4.71, "lon": -74.07},

    # ASIA NON-SEA (10)
    {"name": "Beijing", "lat": 39.9, "lon": 116.4},
    {"name": "Shanghai", "lat": 31.23, "lon": 121.47},
    {"name": "Tokyo", "lat": 35.68, "lon": 139.69},
    {"name": "Seoul", "lat": 37.56, "lon": 126.97},
    {"name": "Delhi", "lat": 28.61, "lon": 77.2},
    {"name": "Mumbai", "lat": 19.07, "lon": 72.88},
    {"name": "Karachi", "lat": 24.86, "lon": 67.01},
    {"name": "Tehran", "lat": 35.69, "lon": 51.39},
    {"name": "Riyadh", "lat": 24.71, "lon": 46.67},
    {"name": "Dubai", "lat": 25.2, "lon": 55.27},

    # EUROPE (10)
    {"name": "London", "lat": 51.51, "lon": -0.13},
    {"name": "Paris", "lat": 48.85, "lon": 2.35},
    {"name": "Berlin", "lat": 52.52, "lon": 13.4},
    {"name": "Madrid", "lat": 40.42, "lon": -3.7},
    {"name": "Rome", "lat": 41.9, "lon": 12.5},
    {"name": "Amsterdam", "lat": 52.37, "lon": 4.9},
    {"name": "Brussels", "lat": 50.85, "lon": 4.35},
    {"name": "Vienna", "lat": 48.21, "lon": 16.37},
    {"name": "Prague", "lat": 50.08, "lon": 14.43},
    {"name": "Warsaw", "lat": 52.23, "lon": 21.01},

    # NORTH AMERICA (10)
    {"name": "NewYork", "lat": 40.71, "lon": -74.01},
    {"name": "LosAngeles", "lat": 34.05, "lon": -118.24},
    {"name": "Chicago", "lat": 41.88, "lon": -87.63},
    {"name": "Houston", "lat": 29.76, "lon": -95.37},
    {"name": "Phoenix", "lat": 33.45, "lon": -112.07},
    {"name": "Toronto", "lat": 43.65, "lon": -79.38},
    {"name": "Vancouver", "lat": 49.28, "lon": -123.12},
    {"name": "MexicoCity", "lat": 19.43, "lon": -99.13},
    {"name": "Miami", "lat": 25.76, "lon": -80.19},
    {"name": "SanFrancisco", "lat": 37.77, "lon": -122.42},

    # AFRICA (5)
    {"name": "Cairo", "lat": 30.04, "lon": 31.24},
    {"name": "Lagos", "lat": 6.52, "lon": 3.38},
    {"name": "Nairobi", "lat": -1.29, "lon": 36.82},
    {"name": "Johannesburg", "lat": -26.2, "lon": 28.04},
    {"name": "CapeTown", "lat": -33.92, "lon": 18.42},

    # AUSTRALIA (5)
    {"name": "Sydney", "lat": -33.87, "lon": 151.21},
    {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
    {"name": "Brisbane", "lat": -27.47, "lon": 153.03},
    {"name": "Perth", "lat": -31.95, "lon": 115.86},
    {"name": "Adelaide", "lat": -34.93, "lon": 138.6},
]

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)


def fetch_air(lat, lon):
    url = "http://api.openweathermap.org/data/2.5/air_pollution"
    return requests.get(url, params={"lat": lat, "lon": lon, "appid": API_KEY}).json()


def fetch_weather(lat, lon):
    url = "https://api.openweathermap.org/data/2.5/weather"
    return requests.get(url, params={"lat": lat, "lon": lon, "appid": API_KEY}).json()


def main():
    timestamp = datetime.now(ZoneInfo("Asia/Jakarta")).strftime("%Y%m%d_%H%M%S")

    for loc in LOCATIONS:
        name = loc["name"]
        lat = loc["lat"]
        lon = loc["lon"]

        print(f"Fetching: {name}")

        air = fetch_air(lat, lon)
        weather = fetch_weather(lat, lon)

        air_file = RAW_DIR / f"air_pollution_v2_{name}_{timestamp}.json"
        weather_file = RAW_DIR / f"weather_v2_{name}_{timestamp}.json"

        with open(air_file, "w") as f:
            json.dump(air, f)

        with open(weather_file, "w") as f:
            json.dump(weather, f)

    print("Selesai semua lokasi!")


if __name__ == "__main__":
    main()