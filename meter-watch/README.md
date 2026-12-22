# MeterWatch
**Context-aware anomaly detection for simulated electricity meters**

Python · NumPy · scikit-learn · Ridge regression · Isolation Forest

## Problem
Daily demand changes with temperature and time. A fixed consumption limit can flag normal demand. MeterWatch learns the expected reading, then inspects the residual (actual minus expected).

```mermaid
flowchart LR
A[Simulate hourly readings] --> B[Chronological split]
B --> C[Ridge expected power]
C --> D[Residual features]
D --> E[Isolation Forest]
D --> F[Absolute residual baseline]
E --> G[Validation thresholds]
F --> G
G --> H[Held-out metrics]
```

## Reproduce locally

From this folder, Python 3.11+:

```bash
python -m venv .venv
# Activate: macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py --seed 42
```

## Evaluation
Synthetic data (2,400 hourly readings), chronological 60/20/20 split.
Thresholds use the 98th percentile of validation **normal** examples. There are 35 injected test anomalies.

| Method | Precision | Recall | F1 | ROC AUC |
|---|---:|---:|---:|---:|
| Absolute residual | 0.7447 | 1.0000 | 0.8537 | 1.0000 |
| Isolation Forest | 0.7447 | 1.0000 | 0.8537 | 0.9989 |

![Held-out method comparison](results.png)

**Finding:** the simpler residual baseline matches F1 and does slightly better in ranking on this synthetic scenario. This is an honest negative result for the more complex model, not evidence that Isolation Forest is universally inferior.

## Repository
- `main.py`: simulation, feature engineering, fitting and evaluation
- `tests/`: reproducibility and metric sanity tests
- `results.json`: full measured output
- `LEARNING_GUIDE.md`: explanation, interview prep and extensions

## Limitations
Simulated labels are available for calibration; real meters may not have clean labels. No utility data, streaming ingestion, drift detection, or operational validation is claimed. Intended as a learning experiment, not an installed monitoring system.
