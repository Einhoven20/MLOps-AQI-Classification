import json


def evaluate_model():
    with open("metrics.json", "r") as metrics_file:
        metrics = json.load(metrics_file)

    accuracy = metrics["accuracy"]
    threshold = 0.70

    if accuracy >= threshold:
        print("Model passed validation")
    else:
        raise Exception("Model failed validation")


if __name__ == "__main__":
    evaluate_model()