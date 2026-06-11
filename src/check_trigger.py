import json
from pathlib import Path

import pandas as pd

THRESHOLD = 0.95
DRIFT_THRESHOLD = 0.30
MIN_SAMPLE_SIZE = 50

# PERFORMANCE TRIGGER

with open("metrics.json", "r") as f:
    metrics = json.load(f)

accuracy = metrics["accuracy"]

print(f"[INFO] Current Accuracy : {accuracy:.4f}")
print(f"[INFO] Threshold        : {THRESHOLD:.4f}")

triggered = False

if accuracy < THRESHOLD:
    print(
        f"[TRIGGER] Accuracy {accuracy:.4f} below threshold "
        f"{THRESHOLD:.4f}. Retraining initiated."
    )
    triggered = True

# DATA DRIFT TRIGGER

reference_file = Path(
    "data/interim/cleaned_air_pollution_v2.csv"
)

incoming_file = Path(
    "data/drifted_sample.csv"
)

if incoming_file.exists():

    reference_df = pd.read_csv(reference_file)
    incoming_df = pd.read_csv(incoming_file)

    if len(incoming_df) < MIN_SAMPLE_SIZE:

        print(
            f"[INFO] Incoming dataset only contains "
            f"{len(incoming_df)} samples."
        )

        print(
            "[INFO] Not enough samples for reliable "
            "drift detection."
        )

    else:

        numeric_cols = [
            col
            for col in incoming_df.columns
            if col in reference_df.columns
            and incoming_df[col].dtype != "object"
        ]

        drift_detected = False

        for col in numeric_cols:

            ref_mean = reference_df[col].mean()
            new_mean = incoming_df[col].mean()

            if ref_mean == 0:
                continue

            relative_shift = (
                abs(new_mean - ref_mean)
                / abs(ref_mean)
            )

            if relative_shift > DRIFT_THRESHOLD:

                print(
                    f"[DRIFT] {col} shifted by "
                    f"{relative_shift:.2%}"
                )

                drift_detected = True

        if drift_detected:

            print(
                "[TRIGGER] Data drift detected. "
                "Retraining initiated."
            )

            triggered = True

if not triggered:

    print(
        "[INFO] No retraining trigger activated."
    )