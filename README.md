# Applied AI & ML portfolio

An AI-assisted learning portfolio with four runnable machine-learning / NLP projects and one interview-preparation collection. Each folder is self-contained; install its requirements and run the documented commands separately.

## Selected projects

| Project | Engineering focus | Measured demo result |
|---|---|---|
| [MeterWatch](meter-watch/) | anomaly scores, chronological splits, validation thresholds | F1 0.8537 on synthetic readings; simple baseline ties |
| [RetailForecast](retail-forecast/) | lag features, temporal backtesting, baseline evaluation | MAE 7.4503 vs 12.6233 on synthetic demand |
| [DocRetrieval](doc-retrieval/) | NLP, source attribution, safe abstention, FastAPI | both methods retrieve all 8 toy queries; not a general quality estimate |
| [DigitVision](digit-vision/) | image classification, scale comparison, stress tests, FastAPI | 99.11% clean benchmark accuracy, exploratory preprocessing variant |
| [LeetCode Python](leetcode-python/) | core DSA patterns, complexity and local tests | 26 locally tested solutions; not online submissions |

## How to explore
1. Open the chosen project README for its own reproducible commands.
2. Read main.py, the test files and LEARNING_GUIDE.md.
3. Re-run the evaluation, change a parameter, and explain why the results change.
4. Try the local FastAPI demos in DocRetrieval and DigitVision.
5. Commit your own improvements in small, specific commits.

## Quality
The Python modules are runnable without cloud credentials or paid APIs. Tests verify core functionality, input validation, leakage protections and endpoints. The GitHub Actions workflow runs the test suites independently. At packaging time, 39 local tests passed; CI has not been run on GitHub yet.

## Data and evaluation
MeterWatch and RetailForecast deliberately use seeded synthetic data. DocRetrieval uses eight original educational articles and eight authored queries, not a large benchmark. DigitVision uses the bundled scikit-learn optical digits dataset. See each README for measured metrics, evaluation limitations and follow-up work.

## Transparency
These are AI-assisted project implementations and educational examples prepared for learning. They should not be represented as independently built professional projects without the user's own work and understanding. There is no production deployment, clinical claim, guaranteed hiring outcome, or claim of accepted LeetCode submissions.
