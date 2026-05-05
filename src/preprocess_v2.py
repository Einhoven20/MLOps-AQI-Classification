import json
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
INTERIM_DIR = Path("data/interim")
INTERIM_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = INTERIM_DIR / "cleaned_air_pollution_v2.csv"


def preprocess():
    air_files = sorted(RAW_DIR.glob("air_pollution_v2_*.json"))

    rows = []

    for air_file in air_files:
        parts = air_file.stem.split("_")

        # format: air_pollution_v2_<location>_<timestamp>
        location = parts[3]
        timestamp = parts[4] + "_" + parts[5]

        weather_file = RAW_DIR / f"weather_v2_{location}_{timestamp}.json"

        if not weather_file.exists():
            print(f"Skip: {air_file.name}")
            continue

        with open(air_file) as f:
            air = json.load(f)

        with open(weather_file) as f:
            weather = json.load(f)

        air_data = air["list"][0]
        comp = air_data["components"]

        rows.append({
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
            "location": location,
        })

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Total data: {len(df)}")
    print(f"Saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    preprocess()