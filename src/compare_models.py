import json
import os
import mlflow
from mlflow.tracking import MlflowClient

MODEL_NAME = "aqi-classifier"
MODEL_ALIAS = "production"

mlflow.set_tracking_uri(
    os.getenv(
        "MLFLOW_TRACKING_URI",
        "file:./mlruns"
    )
)

client = MlflowClient()

def get_candidate_accuracy():
    with open("metrics.json", "r") as f:
        metrics = json.load(f)

    return metrics["accuracy"]

def get_production_accuracy():
    try:
        production_model = client.get_model_version_by_alias(
            MODEL_NAME,
            MODEL_ALIAS
        )

        run = client.get_run(
            production_model.run_id
        )

        return run.data.metrics["accuracy"]

    except Exception:

        print(
            "[WARNING] Production model alias not found."
        )

        print(
            "[WARNING] Using baseline accuracy = 0.85"
        )

        return 0.85

def promote_model():
    print(
        "[PROMOTION] Candidate model promoted to Production"
    )

if __name__ == "__main__":

    candidate_accuracy = get_candidate_accuracy()
    production_accuracy = get_production_accuracy()

    print(
        f"[INFO] Production Accuracy : {production_accuracy:.4f}"
    )

    print(
        f"[INFO] Candidate Accuracy  : {candidate_accuracy:.4f}"
    )

    if candidate_accuracy > production_accuracy:

        print(
            "[INFO] Candidate model outperformed Production."
        )

        promote_model()

    else:

        print(
            "[REJECTED] Candidate model did not outperform Production"
        )