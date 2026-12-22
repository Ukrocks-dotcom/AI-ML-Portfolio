# Local verification record

Verified runtime: Python 3.12, NumPy 2.3.5, scikit-learn 1.8.0. Tests ran locally in the authoring environment. GitHub Actions and actual online LeetCode submissions have **not** been run.

| Suite | Local test count |
|---|---:|
| MeterWatch | 2 |
| RetailForecast | 3 |
| DocRetrieval | 5 |
| DigitVision | 3 |
| LeetCode Python | 26 |
| Total | 39 |

All passed. The 26 judge-format class snippets were additionally compiled. FastAPI tests exercised the root demo route and inference/search contract. Browser interactions with the finished local demos were not exercised; test clients verified the underlying routes. Model experiments generated each checked-in results.json; plots are regenerated from those files.
