"""Exploratory differential expression on fictional log2-scale measurements."""
from __future__ import annotations
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind


def simulate_expression(seed: int = 42) -> tuple[pd.DataFrame, pd.Series, pd.DataFrame]:
    """Make independent simulated samples, with known effects for learning."""
    rng = np.random.default_rng(seed)
    genes = [f"HYP_{i:03d}" for i in range(1, 61)]
    samples = [f"A_{i:02d}" for i in range(1, 9)] + [f"B_{i:02d}" for i in range(1, 9)]
    labels = np.array(["A"] * 8 + ["B"] * 8)
    baseline = rng.normal(7, 1, size=len(genes))
    noise_sd = rng.uniform(.35, .75, size=len(genes))
    effect = np.zeros(len(genes))
    effect[:6] = 1.8  # Hypothetical increase in group B.
    effect[6:12] = -1.8  # Hypothetical decrease in group B.
    # Deliberately use continuous log2-scale values, NOT raw sequencing counts.
    values = baseline[:, None] + effect[:, None] * (labels == "B") + rng.normal(
        0, noise_sd[:, None], size=(len(genes), len(samples)))
    matrix = pd.DataFrame(values, index=pd.Index(genes, name="gene_id"), columns=samples)
    groups = pd.Series(labels, index=samples, name="group").rename_axis("sample_id")
    truth = pd.DataFrame({"true_log2_difference": effect, "injected_effect": effect != 0}, index=matrix.index)
    return matrix, groups, truth


def benjamini_hochberg(p_values) -> np.ndarray:
    """Return BH-adjusted p-values in the original order."""
    p = np.asarray(p_values, dtype=float)
    if p.ndim != 1 or not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("Pass a one-dimensional array of finite p-values in [0, 1].")
    if len(p) == 0:
        return p.copy()

    # Sort from smallest to largest. Sorted index i has rank i + 1.
    order = np.argsort(p, kind="stable")
    ranks = np.arange(1, len(p) + 1)
    raw_adjusted = p[order] * len(p) / ranks
    # Walk backwards, ensuring the adjusted values cannot decrease with rank.
    monotone = np.minimum.accumulate(raw_adjusted[::-1])[::-1]
    adjusted = np.empty_like(p)
    adjusted[order] = np.minimum(monotone, 1.0)
    return adjusted


def analyze(matrix: pd.DataFrame, groups: pd.Series, alpha: float = .05) -> pd.DataFrame:
    """Compare group B vs A with two-sided Welch tests and BH correction."""
    if not 0 < alpha < 1:
        raise ValueError("alpha must be in (0, 1).")
    if matrix.empty or not matrix.index.is_unique or not matrix.columns.is_unique:
        raise ValueError("Matrix must be nonempty with unique gene and sample IDs.")
    if not np.isfinite(matrix.to_numpy(dtype=float)).all():
        raise ValueError("Expression values must be finite.")
    if not groups.index.is_unique or set(groups.index) != set(matrix.columns):
        raise ValueError("Group sample IDs must match expression columns exactly.")
    aligned = groups.reindex(matrix.columns)
    if set(aligned) != {"A", "B"} or any((aligned == label).sum() < 2 for label in ("A", "B")):
        raise ValueError("Need exactly A and B, each with at least two independent samples.")

    records = []
    for gene_id, row in matrix.iterrows():
        a = row.loc[aligned == "A"].to_numpy(dtype=float)
        b = row.loc[aligned == "B"].to_numpy(dtype=float)
        effect = float(np.mean(b) - np.mean(a))  # B minus A on the log2 scale.
        # If both groups have zero variance, the Welch statistic is undefined.
        # Keep that gene in the multiple-testing family with conservative p=1.
        if np.all(a == a[0]) and np.all(b == b[0]):
            p, status = 1.0, "untestable_zero_variance"
        else:
            test = ttest_ind(b, a, equal_var=False, alternative="two-sided")
            p = float(test.pvalue)
            status = "tested"
            if not np.isfinite(p):
                p, status = 1.0, "untestable_nonfinite"
        records.append({
            "gene_id": gene_id, "mean_A": float(a.mean()), "mean_B": float(b.mean()),
            "log2_difference_B_minus_A": effect, "p_value": p, "test_status": status,
        })

    result = pd.DataFrame(records).set_index("gene_id")
    # Adjust across all genes, including non-significant and untestable rows.
    result["bh_adjusted_p"] = benjamini_hochberg(result["p_value"])
    result["bh_rejected"] = (result["bh_adjusted_p"] <= alpha) & (result["test_status"] == "tested")
    # A descriptive effect-size flag, not a separate significance claim.
    result["abs_effect_ge_0_75"] = result["log2_difference_B_minus_A"].abs() >= .75
    return result.sort_values(["bh_adjusted_p", "p_value"], kind="stable")


def plot_volcano(result: pd.DataFrame, alpha: float, path: Path) -> None:
    """Visualize effect size and -log10 of the adjusted p-value."""
    fig, ax = plt.subplots(figsize=(7.2, 5))
    y = -np.log10(result["bh_adjusted_p"].clip(lower=np.finfo(float).tiny))
    colors = np.where(result["bh_rejected"], "#0b897a", "#9ca7b6")
    ax.scatter(result["log2_difference_B_minus_A"], y, c=colors, alpha=.85, s=35)
    ax.axhline(-np.log10(alpha), linestyle="--", color="#415b76", label=f"BH threshold = {alpha}")
    ax.axvline(0, color="#aaa", linewidth=.8)
    ax.set(xlabel="Mean log2 expression difference (B − A)",
           ylabel="−log10(BH-adjusted p-value)",
           title="Exploratory simulated differential expression")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def run(output: Path, seed: int = 42, alpha: float = .05) -> None:
    output.mkdir(parents=True, exist_ok=True)
    matrix, groups, truth = simulate_expression(seed)
    result = analyze(matrix, groups, alpha)
    matrix.to_csv(output / "synthetic_log2_expression.csv")
    groups.to_csv(output / "sample_groups.csv")
    truth.to_csv(output / "simulation_truth.csv")
    result.to_csv(output / "differential_expression.csv")
    plot_volcano(result, alpha, output / "volcano.png")
    print(f"Genes in testing family: {len(result)}; BH rejections at {alpha:g}: {int(result.bh_rejected.sum())}")
    print(result[["log2_difference_B_minus_A", "p_value", "bh_adjusted_p", "bh_rejected"]].head(5).to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--alpha", type=float, default=.05)
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    run(args.output, args.seed, args.alpha)
