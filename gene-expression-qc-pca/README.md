# Gene Expression QC & PCA

**AI-assisted educational bioinformatics project — entirely synthetic; not clinical.**

A miniature workflow that teaches quality control (QC), library-size normalization and principal component analysis (PCA) without any real biological samples. All gene and sample IDs are hypothetical.

## 1. What problem does it solve?

An expression matrix records measurements for many genes across samples. A sample with very few total counts or many zero-count genes may be unreliable for a demonstration analysis. This project flags two intentionally simulated bad samples, normalizes the remaining counts, and visualizes them in two dimensions.

| Step | Input | Output |
|---|---|---|
| Simulate | Seed 42 | 80 hypothetical genes × 14 samples with nonnegative integer counts |
| Sample QC | Counts | Library size, detected fraction, QC flags and reasons |
| Normalize | Passing samples | Counts per million (CPM), then log2(CPM + 1) |
| PCA | Samples × genes | PC1 and PC2 scores and explained variance |
| Visualize | PCA coordinates | Labeled scatter plot |

```mermaid
flowchart LR
    A[Seeded count matrix] --> B[Sample QC]
    B --> C[Retain passing samples]
    C --> D[CPM plus log2]
    D --> E[Transpose and center]
    E --> F[PCA and scatter plot]
```

## 2. Setup and run

Use Python 3.12 if possible (verified with Python 3.12.16). Open a terminal in this project's directory. No network is needed after dependencies are installed.

**Windows / PowerShell:**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py --seed 42 --output my_run
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py --seed 42 --output my_run
python -m unittest discover -s tests -v
```

Change the seed to generate a different fictional experiment. The bundled `outputs/` folder is the seed-42 example. Using `--output my_run` preserves it. Direct dependencies are pinned to the versions used in testing; this is not a full transitive dependency lock.

## 3. Learning the concepts

**Gene-expression matrix.** Each row is one fictional gene; each column is one simulated sample. Counts are made by drawing Poisson random variables from artificial means. The group difference and QC anomalies are deliberately engineered.

**Library size.** Sum all counts in a sample. The data-dependent term “library” here refers to total observed counts, not Python libraries.

**Detected fraction.** Number of genes with count greater than zero divided by number of genes in the matrix. For counts [300, 200, 0, 0], there are 2 detected genes out of 4, or 50%.

**QC rule.** Flag a sample if library size is below 500 OR detected fraction is below 0.5. Exactly 500 counts and exactly 50% pass these toy cutoffs. Real cutoffs need context; these are chosen only for the simulated example.

**CPM normalization.** For one count x in a sample with total T, CPM = x / T × 1,000,000. For [1, 3], total=4, so CPM=[250,000, 750,000]. The log2(CPM + 1) transform reduces the influence of very large values and handles zeros.

**PCA.** An unsupervised technique: center each feature and project samples onto directions with maximum variance. PC1 explains the largest fraction of variance; PC2 is orthogonal to PC1 and explains the next largest fraction. PCA needs samples as rows, so the gene × sample matrix is transposed. This implementation does not standardize individual genes to unit variance. Group labels are used only for coloring after fitting.

## 4. Code walkthrough

| Function | Logic | Python concept |
|---|---|---|
| `simulate_counts()` | Make stable IDs, random counts and deliberately poor samples | NumPy generator, arrays, broadcasting, DataFrame |
| `validate_counts()` | Reject negative, fractional, missing or duplicate observations | Boolean arrays, exceptions |
| `sample_qc()` | Sum each column, count nonzero entries, assign flags | Pandas aggregation, comparisons, bitwise Boolean logic |
| `cpm()` | Divide each column by its own positive total | Vectorized division and column alignment |
| `fit_pca()` | Select passing samples, log-transform, transpose, fit 2 PCs | Slicing, NumPy, scikit-learn fit_transform |
| `plot_pca()` | Make a scatter plot plus group labels | Matplotlib, loop |
| `run()` | Produce CSVs and plot in a chosen folder | Pathlib, file IO, argparse |

### Example seed-42 run (measured)

- 14 simulated samples, 12 passing QC.
- SAMPLE_13: library size 75, detected fraction 0.550 — low depth.
- SAMPLE_14: library size 663, detected fraction 0.225 — low detection.
- PC1 explains about 65.38% of variance; PC2 about 7.00%.
- The groups separate because an expression pattern was planted in the generator. This is not biological discovery or a validated classifier.

![Seed-42 PCA of the passing fictional samples](outputs/pca.png)

## 5. Files and outputs

- `main.py`: reproducible generator and analysis CLI.
- `tests/test_main.py`: eight tests covering reproducibility, known QC rules, CPM, invalid counts, PCA exclusion, insufficient samples and file generation.
- `outputs/synthetic_counts.csv`, `sample_metadata.csv`: fictional inputs.
- `outputs/sample_qc.csv`: QC table with flags and injected anomaly labels.
- `outputs/pca_scores.csv`, `pca_variance.csv`, `pca.png`: results.

## 6. Limitations and practice

- This is a small synthetic Poisson count simulation, not a real-world RNA expression pipeline.
- CPM adjusts total count but does not address every composition bias. QC flags do not diagnose technical errors.
- Both deliberately poor samples belong to group B, leaving 7 A vs 5 B; QC-induced imbalance is a possible bias in real studies.
- PCA is descriptive, sensitive to normalization and batch effects. PC signs may flip across numerical environments without changing the geometry.
- No patient samples, clinical interpretation, real biomarkers or sequence information.

**Practise:** Change the QC cutoffs, explain why specific samples pass or fail, and compare the PCA with seed 43. Explain the difference between feature count, sample count, and explained variance in an interview.
