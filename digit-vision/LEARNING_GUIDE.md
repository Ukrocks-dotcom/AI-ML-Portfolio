# DigitVision — interview and code walkthrough

## 1. Problem
Input: 64 numbers representing an 8 by 8 optical digit image. Output: a predicted class from 0 to 9.

## 2. Code logic
- dataset: loads bundled sklearn digits, then uses a stratified train/test partition. Tuple unpacking, random_state, arrays.
- scale_pixels: divides every pixel by 16. NumPy vectorized arithmetic makes the base range [0,1].
- train: builds a preprocessing + SVC pipeline, then calls fit on training only. Classes, functions, method chaining, conditional expressions.
- predict_digit: converts to array, validates shape and finite values, checks range, reshapes to one sample and predicts. Exceptions, boolean checks, shape, reshape.
- evaluate: compares fixed-scale and standard-scale SVC with a dummy baseline, computes confusion matrix and tests injected noise. Dictionaries, loops, arrays, JSON.
- api.py: initializes model in a lifespan context manager, validates input using Pydantic, returns JSON and uses HTTP 422 for invalid data.
- demo.html: toggles each pixel and submits the 64-element array to the local server.

## 3. Machine learning concepts
- A support vector classifier seeks boundaries between classes; the RBF kernel models nonlinear boundaries. SVC handles multiclass using one-vs-one internally.
- Standardization subtracts the mean and divides by the standard deviation. Very small nonzero standard deviations can magnify noisy border pixels.
- Fixed-range scaling is appropriate when pixel values have a known fixed range. It avoids magnifying low-variance features in this setting.
- Stratification preserves class proportions approximately; test results are not training accuracy.
- Accuracy = correct / total. Macro F1 averages the ten class-specific F1 values equally. A confusion matrix identifies which digits are confused.
- Noise stress testing measures sensitivity to one specific artificial perturbation. It does not guarantee robustness to handwriting styles, rotations or cameras.

## 4. Interview
- Why did standardization underperform with noise? Because small pixel variance may amplify perturbations.
- Why is the fixed-scale experiment exploratory? It was added after reviewing the first test, so independent data is necessary to confirm the finding.
- Why API validation? Prevent mismatched feature dimensions and unsupported pixel scale.
- How to progress? Add writer-level splits, independent datasets and a CNN baseline; validate conversion of actual drawn images.

## 5. Practice
Run the experiment, change the noise distribution and seed, inspect confusion matrices, and implement an additional baseline such as K-nearest neighbors. Explain the differences rather than cherry-picking results.
