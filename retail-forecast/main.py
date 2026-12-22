"""One-day-ahead demand forecasting with leakage-safe lag features."""
import argparse
import json
from pathlib import Path
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


def simulate(n=730, seed=42):
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    promo = rng.binomial(1, .18, n)
    # Scheduled promotions are known in advance, but future sales are not.
    seasonal = 20 * np.sin(2 * np.pi * t / 7)
    annual = 9 * np.sin(2 * np.pi * t / 365)
    demand = 100 + .035 * t + seasonal + annual + 24 * promo + rng.normal(0, 6, n)
    return np.maximum(0, np.rint(demand)).astype(int), promo


def features(history, day, promo):
    """Only observed days < day can appear in a feature."""
    if day < 14 or len(history) != day:
        raise ValueError("Require at least 14 prior days and no current/future demand")
    return [
        history[-1], history[-7], history[-14], np.mean(history[-7:]),
        np.sin(2 * np.pi * day / 7), np.cos(2 * np.pi * day / 7),
        np.sin(2 * np.pi * day / 365), np.cos(2 * np.pi * day / 365), promo,
    ]


def build_training_data(demand, promo, end):
    x = [features(demand[:day], day, promo[day]) for day in range(14, end)]
    return np.array(x), demand[14:end]


def metrics(actual, predicted):
    return {
        "mae_units": round(float(mean_absolute_error(actual, predicted)), 4),
        "rmse_units": round(float(np.sqrt(mean_squared_error(actual, predicted))), 4),
    }


def run(seed=42):
    demand, promo = simulate(seed=seed)
    split = int(len(demand) * .8)
    x_train, y_train = build_training_data(demand, promo, split)
    model = HistGradientBoostingRegressor(max_iter=150, max_depth=4, random_state=seed)
    model.fit(x_train, y_train)
    y_true, y_model, y_naive = [], [], []
    # Rolling, one-step test: yesterday's actual is known before today's forecast.
    for day in range(split, len(demand)):
        row = features(demand[:day], day, promo[day])
        y_model.append(max(0.0, float(model.predict([row])[0])))
        y_naive.append(int(demand[day - 7]))
        y_true.append(int(demand[day]))
    tomorrow = len(demand)
    next_prediction = max(0.0, float(model.predict([features(demand, tomorrow, 0)])[0]))
    return {
        "data": "synthetic daily retail demand", "seed": seed,
        "test_protocol": "chronological split; rolling one-day-ahead; fixed model",
        "train_examples": len(y_train), "test_days": len(y_true),
        "gradient_boosting": metrics(y_true, y_model),
        "seasonal_naive": metrics(y_true, y_naive),
        "next_day_no_promotion": round(next_prediction, 2),
        "first_14_test_days": [
            {"day": split+i, "actual": a, "model": round(m,2), "naive": b}
            for i, (a,m,b) in enumerate(zip(y_true[:14], y_model[:14], y_naive[:14]))
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("results.json"))
    args = parser.parse_args()
    report = run(args.seed)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
