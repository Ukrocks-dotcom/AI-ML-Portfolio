# Exploratory Differential Expression

**AI-assisted educational bioinformatics project — simulated log2 expression; not clinical.**

Compare two fictional groups gene by gene, estimate the expression difference, calculate Welch's two-sided t-test p-values and correct for multiple testing with Benjamini–Hochberg (BH). This is a contained statistics exercise, not a raw-count RNA-seq differential-expression pipeline.

## 1. Data and workflow

- 60 hypothetical gene IDs (HYP_001–HYP_060).
- 16 independent simulated samples (8 A and 8 B).
- Continuous log2-scale values: simulated baseline + group effect + normal random noise.
- Six genes have an injected difference of +1.8, six −1.8, and 48 zero.
- The separately exported simulation truth lets a learner check the experiment. It is not used to calculate tests or choose the significance threshold.

```mermaid
flowchart LR
    A[Seeded log2 matrix] --> B[Align group labels by ID]
    B --> C[Calculate B minus A]
    B --> D[Welch tests for all genes]
    D --> E[BH multiple-testing correction]
    C --> F[Full results and volcano plot]
    E --> F
```

## 2. Setup and usage

Use Python 3.12 if possible (verified with Python 3.12.16). In a terminal opened in this directory:

**Windows / PowerShell:**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py --seed 42 --alpha 0.05 --output my_run
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py --seed 42 --alpha 0.05 --output my_run
python -m unittest discover -s tests -v
```

Dependencies are pinned at tested direct versions, not a complete transitive lock. No external data or APIs are needed. Seed-42 example outputs are included. The default output folder is `outputs/`; use `my_run` to avoid replacing the packaged examples.

## 3. Statistical concepts, from scratch

### Effect size

For one gene, calculate mean(B) − mean(A), using the simulated log2 scale. Example: A = [1, 2, 3], B = [5, 7, 8]. Mean A = 2; mean B = 6.6667; difference = +4.6667. A positive value means higher average log2 expression in B. It is a difference of mean log values, equivalent to a log2 ratio of geometric means if the input is a true log2 transform of positive measurements; it is not the ratio of arithmetic means.

### Welch's two-sided t-test

The null hypothesis is equal population means. The statistic divides the sample mean difference by its estimated standard error:

```text
t = (mean_B - mean_A) / sqrt(var_B / n_B + var_A / n_A)
```

Sample variances use n−1 degrees of freedom. Welch's method estimates the effective degrees of freedom and does not assume equal group variances. SciPy returns the two-sided p-value. A p-value is not the probability the null is true. The simulated independent, approximately normal log2 values are an appropriate teaching example.

### Why adjust p-values?

Testing 60 genes independently at 0.05 can give false positives even if all null hypotheses are true. BH controls the expected false discovery proportion under its applicable assumptions (such as independence or suitable positive dependence); it is not an individual probability of error.

1. Sort the m raw p-values from smallest to largest.
2. Multiply the p-value at rank i by m/i.
3. Take the cumulative minimum backwards, cap at 1, then restore original order.
4. Compare the adjusted p-values to a pre-chosen alpha.

Worked example of 4 tests, original order:

| Raw p | BH-adjusted p |
|---:|---:|
| 0.010 | 0.020 |
| 0.040 | 0.040 |
| 0.030 | 0.040 |
| 0.002 | 0.008 |

All 60 rows enter the testing family, including untestable rows (both groups constant or nonfinite statistic), conservatively represented with p=1. The `bh_rejected` column is the corrected test decision. The separate `abs_effect_ge_0_75` field is descriptive only; selecting based on both effect and adjusted p-value is not claimed to preserve the same FDR guarantee.

## 4. Code logic

| Function | What it does | Coding concept |
|---|---|---|
| `simulate_expression()` | Create fictional baseline, noise, group labels and planted differences | NumPy broadcasting, Series, DataFrame |
| `benjamini_hochberg()` | Sort p-values, apply rank-based scaling and reverse minimum | Index arrays, argsort, accumulate, vectorization |
| `analyze()` | Match labels by sample ID, compare each row using Welch, correct all p-values | Loop, pandas indexing, SciPy, dictionary, validation |
| `plot_volcano()` | Plot effect vs −log10(adjusted p), color rejections | Matplotlib, NumPy |
| `run()` | Save inputs, truth and results | CSV IO, Pathlib, argparse |

### Measured example (seed 42, alpha 0.05)

12 of 60 gene-level hypotheses were rejected after BH correction; in this deliberately easy simulation, all 12 injected effects were recovered and all 48 zero-effect genes were not rejected. This result is one run, not estimated real-world sensitivity or evidence of FDR control.

![Volcano plot of the simulated comparisons](outputs/volcano.png)

Read the x-axis to see direction and effect size, the y-axis to see adjusted statistical evidence. The dashed horizontal line marks alpha = 0.05 on the transformed scale.

## 5. Files

- `main.py` — simulated data, Welch + BH, visualization.
- `tests/test_main.py` — nine tests: hand-calculated BH, ties, input rejection, known Welch calculation, direction, full family correction, constant row handling, metadata alignment, export.
- `outputs/synthetic_log2_expression.csv` and `sample_groups.csv` — fictional input.
- `outputs/simulation_truth.csv` — injected effects for evaluation.
- `outputs/differential_expression.csv` and `volcano.png` — analysis output.

## 6. Limitations and practice

Small, independent, normally simulated groups have deliberately strong signal. Welch's test here does not model raw sequencing counts, dispersion, batch, covariates, paired samples or repeated measures. Real count-based workflows require suitable normalization, experimental design and count-aware statistics. No gene is a real biomarker, no biological or clinical interpretation is supported, and none of the inputs come from patients.

**Practise:** Change alpha to 0.01 or 0.10 and compare rejections using a different output folder. Explain why changing alpha is not equivalent to changing the effect size. Change the seed and evaluate whether every injected effect is recovered; do not cherry-pick a favorable run.
