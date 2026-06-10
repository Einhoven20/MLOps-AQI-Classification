import os
import json
import pandas as pd
import mlflow
import mlflow.sklearn

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "file:./mlruns")
mlflow.set_tracking_uri(TRACKING_URI)

def train_model(n_estimators, max_depth):

    df = pd.read_csv("data/interim/cleaned_air_pollution_v2.csv")

    # Feature & target
    X = df.drop(columns=["aqi", "timestamp"])
    y = df["aqi"]

    # Kolom kategorikal
    categorical_cols = ["location"]

    # Preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
        ],
        remainder="passthrough"
    )

    # Pipeline
    model = Pipeline(steps=[
        ("preprocess", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42
        ))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    with mlflow.start_run():

        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average="weighted")

        with open("metrics.json", "w") as metrics_file:
            json.dump({"accuracy": acc, "f1_score": f1}, metrics_file)

        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)

        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("f1_score", f1)

        mlflow.sklearn.log_model(
            sk_model=model,
            artifact_path="model",
            registered_model_name="aqi-classifier"
        )

        print(f"Accuracy: {acc}")
        print(f"F1 Score: {f1}")


if __name__ == "__main__":

    experiments = [
        (75, 4),
        (150, 8),
        (350, 15),
    ]

    for n_estimators, max_depth in experiments:
        train_model(n_estimators, max_depth)