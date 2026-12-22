"""Handwritten digit classifier with a held-out split and noise stress test."""
import argparse
import json
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.svm import SVC


def dataset(seed=42):
    data = load_digits()
    return train_test_split(data.data, data.target, test_size=.25, stratify=data.target,
                            random_state=seed)


def scale_pixels(x):
    # The dataset defines its pixel range as 0..16; use a fixed scale.
    return np.asarray(x, dtype=float) / 16.0


def train(x, y, standard=False):
    # Compare standardizing each pixel with a fixed, bounded pixel scale.
    scaler = StandardScaler() if standard else FunctionTransformer(scale_pixels)
    return Pipeline([("scale", scaler), ("svc", SVC(C=3, gamma="scale"))]).fit(x, y)


def predict_digit(model, pixels):
    pixels = np.asarray(pixels, dtype=float)
    if pixels.shape not in ((64,), (8, 8)) or not np.isfinite(pixels).all():
        raise ValueError("Expected 64 finite pixels or an 8x8 array")
    if np.any(pixels < 0) or np.any(pixels > 16):
        raise ValueError("Pixel values must be in the [0,16] dataset scale")
    return int(model.predict(pixels.reshape(1, 64))[0])


def evaluate(seed=42):
    x_train, x_test, y_train, y_test = dataset(seed)
    model = train(x_train, y_train)
    standard = train(x_train, y_train, standard=True)
    dummy = DummyClassifier(strategy="most_frequent").fit(x_train, y_train)
    predicted = model.predict(x_test)
    rng = np.random.default_rng(seed)
    robust = []
    for sigma in [0., .5, 1., 2., 4.]:
        noisy = np.clip(x_test + rng.normal(0, sigma, x_test.shape), 0, 16)
        robust.append({
            "noise_std": sigma,
            "fixed_scale_accuracy": round(float(accuracy_score(y_test, model.predict(noisy))), 4),
            "standard_scale_accuracy": round(float(accuracy_score(y_test, standard.predict(noisy))), 4),
        })
    return {
        "data": "scikit-learn bundled optical handwritten digits dataset (8x8 grayscale)",
        "seed": seed, "train_size": len(y_train), "test_size": len(y_test),
        "fixed_scale_svc_accuracy": round(float(accuracy_score(y_test, predicted)), 4),
        "fixed_scale_svc_macro_f1": round(float(f1_score(y_test, predicted, average="macro")), 4),
        "standard_scale_svc_accuracy": round(float(accuracy_score(y_test, standard.predict(x_test))), 4),
        "majority_baseline_accuracy": round(float(accuracy_score(y_test, dummy.predict(x_test))), 4),
        "confusion_matrix": confusion_matrix(y_test, predicted, labels=list(range(10))).tolist(),
        "noise_stress_test": robust,
        "protocol_note": "Exploratory robustness comparison: fixed scaling added after observing poor standardized-pixel performance under noise; requires independent confirmation.",
        "example": {"actual": int(y_test[0]), "predicted": predict_digit(model, x_test[0]),
                    "pixels": x_test[0].reshape(8,8).astype(int).tolist()},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("results.json"))
    args = parser.parse_args()
    result = evaluate(args.seed)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
