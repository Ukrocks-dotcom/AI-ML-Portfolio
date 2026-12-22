# RetailForecast
**Leakage-aware, one-day-ahead retail demand planning**

Python · NumPy · scikit-learn · gradient boosting · time-series backtesting

## Problem
A retail planner wants to anticipate tomorrow's demand using past sales and scheduled promotions.

```mermaid
flowchart LR
A[Daily history] --> B[Lags and cyclic features]
B --> C[Chronological training]
C --> D[Fixed gradient boosting model]
D --> E[Rolling 1-day forecasts]
E --> F[MAE and RMSE]
G[Last week's same day] --> F
```

## Run
From this folder, Python 3.11+:
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py --seed 42
```

## Evaluation
The generator creates 730 simulated days. Features use demand known before the forecast day, plus a known promotion flag and cyclical calendar terms. The final 146 days form the held-out rolling one-step test; the model is not tuned on them.

| Model | MAE (units) | RMSE (units) |
|---|---:|---:|
| Same weekday last week | 12.6233 | 16.3387 |
| Histogram gradient boosting | 7.4503 | 9.0946 |

![Forecast and observed demand](results.png)

MAE is 41.0% lower than the seasonal-naive baseline on this synthetic dataset. The result does not establish performance on real shops.

## Implementation
- `main.py` — simulation, chronological feature creation, fitting, evaluation, example next-day demand
- `tests/` — lag correctness, future-mutation leakage check, report shape
- `results.json` — reproducible report
- `LEARNING_GUIDE.md` — explanation and interview questions

## Limitations
One-step predictions assume yesterday's actual demand is observed and tomorrow's promotion is known. Multi-day forecasts, stockouts, demand uncertainty, returns and real-world retail validation are not implemented.
