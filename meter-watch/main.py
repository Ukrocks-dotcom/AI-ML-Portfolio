"""Context-aware monitoring for simulated electricity-meter readings."""
import argparse
import json
from pathlib import Path

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import Ridge
from sklearn.metrics import average_precision_score, precision_recall_fscore_support, roc_auc_score


def simulate(n=2400, seed=42):
    """Return chronological features, measurements, and injected anomaly labels."""
    rng = np.random.default_rng(seed)
    hour = np.arange(n) % 24
    day = np.arange(n) // 24
    temperature = 23 + 7 * np.sin(2 * np.pi * (hour - 7) / 24) + rng.normal(0, 1, n)
    weekend = (day % 7 >= 5).astype(int)
    # Predictable daily and weekly patterns + random measurement noise.
    x = np.column_stack([
        np.sin(2 * np.pi * hour / 24), np.cos(2 * np.pi * hour / 24),
        temperature, weekend,
    ])
    power = 4 + 1.6 * x[:, 0] - .9 * x[:, 1] + .12 * (temperature - 23) - .6 * weekend
    power += rng.normal(0, .25, n)
    labels = np.zeros(n, dtype=int)
    # Train window stays clean. Inject both spikes and drops after it.
    start = int(n * .6)
    selected = rng.choice(np.arange(start, n), size=max(1, int((n - start) * .06)), replace=False)
    labels[selected] = 1
    power[selected] += rng.choice([-1, 1], size=len(selected)) * rng.uniform(1.2, 3.0, len(selected))
    return x, power, labels


def model_features(baseline, x, power):
    residual = power - baseline.predict(x)
    return np.column_stack([residual, np.abs(residual)])


def score_metrics(y, scores, threshold):
    predictions = (scores > threshold).astype(int)
    precision, recall, f1, _ = precision_recall_fscore_support(
        y, predictions, average="binary", zero_division=0
    )
    return {
        "precision": round(float(precision), 4), "recall": round(float(recall), 4),
        "f1": round(float(f1), 4), "roc_auc": round(float(roc_auc_score(y, scores)), 4),
        "average_precision": round(float(average_precision_score(y, scores)), 4),
        "flagged": int(predictions.sum()), "threshold": round(float(threshold), 6),
    }


def run(seed=42):
    x, power, labels = simulate(seed=seed)
    a, b = int(len(x) * .6), int(len(x) * .8)
    # Fit expected consumption ONLY on the initial historical window.
    baseline = Ridge(alpha=1.0).fit(x[:a], power[:a])
    z = model_features(baseline, x, power)
    forest = IsolationForest(n_estimators=150, random_state=seed, contamination="auto")
    forest.fit(z[:a])
    # Larger score means more anomalous. Set thresholds from validation normals only.
    raw = -forest.score_samples(z)
    absolute = z[:, 1]
    normal = labels[a:b] == 0
    t_ml = np.quantile(raw[a:b][normal], .98)
    t_simple = np.quantile(absolute[a:b][normal], .98)
    # Evaluate once on the untouched final window; no test-based tuning.
    return {
        "data": "synthetic, not a real utility dataset", "seed": seed,
        "rows": {"train": a, "validation": b - a, "test": len(x) - b},
        "test_anomalies": int(labels[b:].sum()),
        "isolation_forest": score_metrics(labels[b:], raw[b:], t_ml),
        "absolute_residual_baseline": score_metrics(labels[b:], absolute[b:], t_simple),
        "warning": "This demo is for learning, not operational alerts.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("results.json"))
    args = parser.parse_args()
    report = run(args.seed)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
