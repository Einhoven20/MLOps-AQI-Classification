import json

THRESHOLD = 0.95

with open("metrics.json", "r") as f:
    metrics = json.load(f)

accuracy = metrics["accuracy"]

print(f"[INFO] Current Accuracy : {accuracy:.4f}")
print(f"[INFO] Threshold        : {THRESHOLD:.4f}")

if accuracy < THRESHOLD:
    print(
        f"[TRIGGER] Accuracy {accuracy:.4f} below threshold {THRESHOLD:.4f}. Retraining initiated."
    )
else:
    raise SystemExit(
        f"[NO TRIGGER] Accuracy {accuracy:.4f} above threshold."
    )