from pathlib import Path

import pandas as pd


def test_cleaned_dataset_exists_and_not_empty():
    dataset_path = Path("data/interim/cleaned_air_pollution_v2.csv")

    assert dataset_path.exists()

    df = pd.read_csv(dataset_path)
    assert not df.empty


def test_cleaned_dataset_has_required_columns():
    dataset_path = Path("data/interim/cleaned_air_pollution_v2.csv")

    df = pd.read_csv(dataset_path)

    required_columns = [
        "aqi",
        "pm2_5",
        "pm10",
        "temperature",
        "humidity",
        "location",
    ]

    for column in required_columns:
        assert column in df.columns