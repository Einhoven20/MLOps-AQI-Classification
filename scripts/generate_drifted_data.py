import pandas as pd

df = pd.read_csv(
    "data/interim/cleaned_air_pollution_v2.csv"
)

drifted = df.sample(
    n=100,
    random_state=42
).copy()

drifted["pm2_5"] *= 3
drifted["pm10"] *= 2.5
drifted["co"] *= 2
drifted["temperature"] += 20

drifted.to_csv(
    "data/drifted_sample.csv",
    index=False
)

print(
    "Generated data/drifted_sample.csv"
)