import json
import pandas as pd
from pathlib import Path
import os

RAW_DIR = Path("data/raw")
INTERIM_DIR = Path("data/interim")
INTERIM_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = INTERIM_DIR / "cleaned_air_pollution.csv"


def process_latest_file(prefix):
    files = sorted(RAW_DIR.glob(f"{prefix}_*.json"))
    return files[-1] if files else None


def preprocess():
    air_file = process_latest_file("air_pollution")
    weather_file = process_latest_file("weather")

    if not air_file or not weather_file:
        print("Data belum tersedia")
        return

    # LOAD JSON
    with open(air_file) as f:
        air = json.load(f)

    with open(weather_file) as f:
        weather = json.load(f)

    # FLATTEN
    air_data = air["list"][0]
    comp = air_data["components"]

    data = {
        "timestamp": air_data["dt"],
        "aqi": air_data["main"]["aqi"],
        "pm2_5": comp["pm2_5"],
        "pm10": comp["pm10"],
        "co": comp["co"],
        "no2": comp["no2"],
        "o3": comp["o3"],
        "temperature": weather["main"]["temp"],
        "humidity": weather["main"]["humidity"],
        "pressure": weather["main"]["pressure"],
        "wind_speed": weather["wind"]["speed"],
    }

    df = pd.DataFrame([data])

    # APPEND KE CSV
    if OUTPUT_FILE.exists():
        df.to_csv(OUTPUT_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(OUTPUT_FILE, index=False)

    print(f"Data berhasil ditambahkan ke: {OUTPUT_FILE}")


if __name__ == "__main__":
    preprocess()