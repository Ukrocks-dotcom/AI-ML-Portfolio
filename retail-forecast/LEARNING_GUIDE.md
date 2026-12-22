# RetailForecast — interview and code walkthrough

## 1. Problem and input/output
Input: history of daily demand and a known promotion schedule. Output: estimated units for tomorrow and a held-out backtest report.

## 2. Code map
- simulate: create chronology, random promotions, weekly/annual seasonality, trend and random demand noise. NumPy arithmetic and arrays.
- features: given a history whose length equals the current day, construct demand lags (1, 7, 14), rolling weekly mean, cyclical day encodings and promotion flag. Slices, list construction, average.
- build_training_data: loop over days, construct feature rows using only earlier observations; return numeric matrix and target array. List comprehension and slicing.
- run: split by date, fit a regressor, predict each unseen day using actual historical observations, calculate metrics and save a JSON-ready dictionary. For loop, fit/predict, zip, dictionary.
- CLI: argparse and pathlib write evaluation output.

## 3. ML concepts
- Regression predicts a continuous quantity, not a class.
- Lag 7 = observation seven days ago. Cyclical sine/cosine features make adjacent weekdays close even across the week boundary.
- Gradient boosting adds small trees to correct the previous model's errors. Histogram binning speeds split calculation.
- Seasonal naive is the value seven days earlier; it gives a meaningful non-ML baseline.
- MAE averages absolute errors in units. RMSE squares errors before averaging, giving large errors more influence. For actual [10,20], predicted [12,17], MAE = (2+3)/2 = 2.5.
- Leakage occurs if features accidentally use today's or future demand; the mutation test proves changing future values cannot change training rows.

## 4. Interview
- Why not use train_test_split shuffle? Time-series data has temporal order.
- What is rolling one-day evaluation? Predict a day, reveal its actual value, and use it for the next forecast.
- Why not claim multi-day performance? This protocol assumes fresh actuals are observed every day.
- Why does the synthetic model improve? The data has systematic promotion and calendar patterns that the naive baseline misses.

## 5. Practice
Add a promotion-aware linear-regression baseline, compare MAE on the same test split, and explain what changed. Real deployment needs real-demand data and forecasting uncertainty.
