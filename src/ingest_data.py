import requests
import json
import os
from zoneinfo import ZoneInfo
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# CONFIG
API_KEY = os.getenv("OPENWEATHER_API_KEY")
LAT = -7.9666  # Malang
LON = 112.6326

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

# FUNCTION
def fetch_air_pollution():
    url = "http://api.openweathermap.org/data/2.5/air_pollution"
    params = {"lat": LAT, "lon": LON, "appid": API_KEY}
    response = requests.get(url, params=params)
    return response.json()

def fetch_weather():
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"lat": LAT, "lon": LON, "appid": API_KEY}
    response = requests.get(url, params=params)
    return response.json()

# MAIN INGESTION
def main():
    timestamp = datetime.now(ZoneInfo("Asia/Jakarta")).strftime("%Y%m%d_%H%M%S")

    air_data = fetch_air_pollution()
    weather_data = fetch_weather()

    # simpan ke file
    air_file = RAW_DIR / f"air_pollution_{timestamp}.json"
    weather_file = RAW_DIR / f"weather_{timestamp}.json"

    with open(air_file, "w") as f:
        json.dump(air_data, f, indent=2)

    with open(weather_file, "w") as f:
        json.dump(weather_data, f, indent=2)

    print("Data berhasil disimpan:")
    print(air_file)
    print(weather_file)

if __name__ == "__main__":
    main()