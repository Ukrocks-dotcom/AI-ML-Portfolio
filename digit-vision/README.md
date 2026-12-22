# DigitVision
**Handwritten digit classification with a robustness experiment**

Python · computer vision · SVM · scikit-learn · FastAPI

An 8 × 8 grayscale digit classifier. Explore how preprocessing choices affect both clean accuracy and noisy-input robustness.

```mermaid
flowchart LR
A[Optical digit data] --> B[Stratified 75/25 split]
B --> C[Train SVC pipelines]
C --> D[Fixed-scale and standard-scale models]
D --> E[Clean test and noise stress test]
D --> F[JSON API and interactive demo]
```

## Run
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py --seed 42
uvicorn api:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ to toggle pixels and get a prediction, or http://127.0.0.1:8000/docs to try the endpoint.

### API contract
POST `/predict` accepts `{"pixels": [...]}` with exactly 64 numbers in [0,16] and returns an integer digit from 0 to 9. Wrong shape or scale returns HTTP 422.

## Measured results
Data: 1,797 optical handwritten samples supplied by scikit-learn's `load_digits`; 1,347 training and 450 test examples. Each image is 8 × 8, and pixels lie in [0,16].

| Model | Clean test accuracy |
|---|---:|
| Majority class | 10.22% |
| StandardScaler + SVC | 98.00% |
| Fixed /16 scaling + SVC | 99.11% |

![Noise stress-test comparison](results.png)

**Insight:** on this split, per-feature standardization strongly amplifies injected noise in some low-variance border pixels. Fixed-range scaling avoids this effect. The fixed-scaling variant was explored **after observing** the initial noise results, so this is an exploratory, potentially optimistic comparison, not a confirmatory independent test.

## Implementation
- `main.py` — data split, models, confusion matrix and stress test
- `api.py` — validated local inference
- `demo.html` — 8 × 8 interactive input
- `tests/` — input validation, metrics and endpoint tests
- `results.json` — measured outputs
- `LEARNING_GUIDE.md` — code and interview concepts

## Limitations
This is a small educational benchmark, not MNIST or real scanned-document recognition. Hand-drawn binary pixels from the browser can differ substantially from training data. Independent writer-level data, model calibration and deployment security remain future work.
