# Toy Gene-Set Enrichment (Over-Representation Analysis)

**AI-assisted educational bioinformatics project — hypothetical IDs and modules only; not clinical.**

Learn how a selected list of gene IDs can be compared against a fixed, eligible background and fictional sets. Implement a right-tailed hypergeometric enrichment test, followed by Benjamini–Hochberg (BH) multiple-testing correction.

## 1. Problem and synthetic inputs

In over-representation analysis (ORA), the question is whether a set contains more selected genes than would be expected by randomly selecting the same number of genes from the eligible universe.

| Input | Size |
|---|---:|
| Eligible background | 100 hypothetical identifiers, HYP_001–HYP_100 |
| Foreground | 12 selected identifiers |
| Fictional modules | 6, named MODULE_ALPHA through MODULE_EPSILON and MODULE_ZERO |

The seed determines selection of IDs. Eight of the 12 foreground identifiers are deliberately selected from the 20-ID MODULE_ALPHA. MODULE_ZERO is formed from unselected IDs to demonstrate exactly zero overlap. This is a deliberately engineered teaching signal, not a real pathway analysis, and is not directly fed from the differential-expression project.

```mermaid
flowchart LR
    A[Eligible universe] --> D[Check IDs and membership]
    B[Selected IDs] --> D
    C[Fictional gene sets] --> D
    D --> E[Set intersection]
    E --> F[Hypergeometric upper-tail p-values]
    F --> G[BH across all modules]
    G --> H[Full table and chart]
```

## 2. Setup and usage

Use Python 3.12 if possible (verified with Python 3.12.16). Open a terminal in this directory.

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

No databases, external gene annotations or downloads are used except installing Python dependencies. Direct dependencies are pinned at tested versions. The `outputs/` folder contains seed-42 artifacts; use a new output directory for experiments.

## 3. Understand the mathematics

For each module, define:

- N = number of eligible background IDs.
- K = number of background IDs belonging to the module.
- n = number of selected foreground IDs.
- k = number of selected foreground IDs in that module (observed overlap).

Expected overlap under random sampling without replacement = n × K / N.
Fold enrichment = observed overlap / expected overlap. A value of 1 means the observed count equals the expectation; values above 1 suggest over-representation. It is not itself a p-value.

The hypergeometric random variable X counts the module members in a random selection of n IDs from N, with K module members in the universe. The one-sided p-value is P(X ≥ k). In SciPy, call `hypergeom.sf(k - 1, N, K, n)`. Using k−1 includes the observed count in the upper tail.

**Worked small example:** N=10, K=4, n=3, k=3. There are C(10,3)=120 possible equally likely foreground lists. All three foreground genes are in the module for C(4,3)=4 lists. The p-value is 4/120 ≈ 0.03333 and fold enrichment = 3/(3×4/10)=2.5. If k=2 instead, sum both the probabilities of 2 and 3 members; do not use only the probability of exactly 2.

**Correction:** Apply BH to raw p-values from every tested module, including zero-overlap entries. Sort, multiply by m/rank, reverse cumulative minimum, clip to 1 and restore order. BH controls false discovery rate under suitable dependence assumptions; overlapping sets can induce dependence, so universal control is not claimed.

## 4. Code logic

| Function | What it does | Python concept |
|---|---|---|
| `simulate_sets()` | Generate fictional background, planted foreground and modules | Lists, seeded random choice, dictionary |
| `checked_ids()` | Reject empty/duplicate identifiers | Set uniqueness and exceptions |
| `benjamini_hochberg()` | Rank and adjust p-values | NumPy sorting and cumulative min |
| `overrepresentation()` | Check subset relationships; count shared IDs and compute exact tail | Sets, intersection `&`, subset `<=`, SciPy |
| `plot_enrichment()` | Draw adjusted significance for all modules | Matplotlib horizontal bars |
| `run()` | Write data tables and JSON | Pandas, JSON, Pathlib |

### Measured example (seed 42, alpha 0.05)

MODULE_ALPHA has 8 selected members versus 2.4 expected (3.33-fold enrichment); BH-adjusted p ≈ 0.001220. It is the only rejected module at alpha 0.05. This is expected because the overlap was intentionally planted. Remaining modules have adjusted p=1 in this run.

![Toy gene-set enrichment chart](outputs/enrichment.png)

## 5. Files

- `main.py`: simulation and ORA CLI.
- `tests/test_main.py`: eight tests covering exact hand-calculated tails, zero overlaps, BH, input validation, seeded signals and outputs.
- `outputs/background.csv`, `foreground.csv`, `hypothetical_gene_sets.json`: fictional inputs.
- `outputs/enrichment.csv` and `enrichment.png`: complete corrected results including overlaps and IDs.

## 6. Limitations and learning exercise

The eligible background must represent IDs that could actually have been selected; an arbitrary whole-genome background can distort results. The hypergeometric test assumes random sampling under the null, and real selection biases or correlated genes can invalidate it. Real gene-sets may overlap and annotations can be incomplete. This is unranked over-representation analysis, not ranked-list GSEA, and the modules are not actual pathways or biological functions. No organism, patient, clinical, pathogen or sequence-design data are used.

**Practise:** Modify the seed, compare the results, and explain why zero-overlap modules remain in the BH correction. Try manually supplying a different fictional set and universe in a Python session, and predict the result before running the code.
