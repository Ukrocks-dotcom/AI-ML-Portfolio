# MeterWatch — interview and code walkthrough

## 1. Main idea
Estimate what an electricity reading should look like. Compare the expected and actual values. An unusual difference may indicate something worth investigating.

## 2. Code logic
| Function | What it does | Python concept |
|---|---|---|
| simulate | Generates hours, temperature and weekend values, noisy demand, injected deviations | NumPy arrays, slicing, random seed, element-wise arithmetic |
| model_features | Builds signed and absolute residuals | Functions, vectors, column_stack |
| score_metrics | Turns scores into alert labels and calculates performance | Boolean masks, dictionaries, sklearn metrics |
| run | Splits chronology, trains on past only, calibrates on validation, evaluates future | Index slicing, model fit/predict, quantiles |
| CLI block | Reads seed and output path then writes a JSON report | argparse, pathlib, json, `if __name__ == "__main__"` |

## 3. ML concepts
- Ridge regression estimates expected power by minimizing squared error plus an L2 penalty on its coefficients.
- Residual = actual power − predicted power. Example: expected 5.0, measured 8.0 gives +3.0.
- Isolation Forest isolates unusual points with random tree splits. Shorter average path lengths suggest something unusual.
- A 98th percentile normal-validation threshold sets an approximately 2% high-score rate on that calibration window, not a guaranteed future rate.
- Precision = TP/(TP+FP), recall = TP/(TP+FN), F1 = harmonic mean.
- ROC AUC measures relative ranking over thresholds. Average precision focuses on the precision-recall tradeoff.

## 4. Interview
- Why chronological rather than random split? Future readings must not influence training or threshold selection.
- Why a baseline? To check whether ML adds value; here it did not improve F1.
- Is an anomaly a fault? Not necessarily. A reading could reflect genuine demand.
- How would you improve it? Collect labeled historical meter data, test drift, handle missing values and deploy shadow-mode alerts.

## 5. Practice
Change the anomaly rate or noise level in simulate, run a new experiment, and explain any difference from results.json. Do not report synthetic metrics as real utility performance.
