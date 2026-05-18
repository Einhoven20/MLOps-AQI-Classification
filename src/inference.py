import mlflow.pyfunc
import pandas as pd

# load model (pakai version terbaru pipeline)
model = mlflow.pyfunc.load_model("models:/aqi-classifier/5")  # sesuaikan versi

# load data
df = pd.read_csv("data/interim/cleaned_air_pollution_v2.csv")

# ambil sample (KEEP location!)
sample = df.drop(columns=["aqi", "timestamp"]).iloc[[0]]

# predict
pred = model.predict(sample)

print("Prediction:", pred)