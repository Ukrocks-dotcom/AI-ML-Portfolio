"""Toy over-representation analysis with hypothetical gene identifiers only."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import hypergeom


def simulate_sets(seed: int = 42) -> tuple[list[str], list[str], dict[str, list[str]]]:
    """Create a fictional background, query list and six hypothetical modules."""
    rng = np.random.default_rng(seed)
    universe = [f"HYP_{i:03d}" for i in range(1, 101)]
    alpha = universe[:20]
    outside = universe[20:]
    # Deliberately put eight of twelve foreground IDs inside MODULE_ALPHA.
    foreground = sorted(list(rng.choice(alpha, 8, replace=False))
                        + list(rng.choice(outside, 4, replace=False)))
    remaining = sorted(set(universe) - set(foreground))
    gene_sets = {
        "MODULE_ALPHA": alpha,
        "MODULE_BETA": sorted(rng.choice(universe, 18, replace=False).tolist()),
        "MODULE_GAMMA": sorted(rng.choice(universe, 25, replace=False).tolist()),
        "MODULE_DELTA": sorted(rng.choice(universe, 12, replace=False).tolist()),
        "MODULE_EPSILON": sorted(rng.choice(universe, 30, replace=False).tolist()),
        "MODULE_ZERO": remaining[:10],  # Deliberately zero overlap.
    }
    return universe, foreground, gene_sets


def checked_ids(values, name: str) -> set[str]:
    """Require nonempty unique IDs rather than silently dropping duplicates."""
    if isinstance(values, str):
        raise ValueError(f"{name} must be a collection of IDs, not a single string.")
    items = list(values)
    if not items or any(not isinstance(v, str) or not v for v in items):
        raise ValueError(f"{name} must contain nonempty strings.")
    result = set(items)
    if len(result) != len(items):
        raise ValueError(f"{name} has duplicate identifiers.")
    return result


def benjamini_hochberg(p_values) -> np.ndarray:
    """BH adjustment across the complete family of tested modules."""
    p = np.asarray(p_values, dtype=float)
    if p.ndim != 1 or not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("Pass a one-dimensional list of finite p-values in [0,1].")
    if len(p) == 0:
        return p.copy()
    order = np.argsort(p, kind="stable")
    raw = p[order] * len(p) / np.arange(1, len(p)+1)
    # Enforce nondecreasing adjusted p-values with increasing rank.
    adjusted_sorted = np.minimum.accumulate(raw[::-1])[::-1]
    out = np.empty_like(p)
    out[order] = np.minimum(adjusted_sorted, 1)
    return out


def overrepresentation(background, foreground, gene_sets: dict[str, list[str]],
                       alpha: float = .05) -> pd.DataFrame:
    """One-sided hypergeometric ORA: probability of >= observed overlap."""
    if not 0 < alpha < 1:
        raise ValueError("alpha must be in (0, 1).")
    universe = checked_ids(background, "background")
    selected = checked_ids(foreground, "foreground")
    if not selected <= universe:
        raise ValueError("Every foreground ID must belong to the eligible background.")
    if not gene_sets or any(not isinstance(k, str) or not k for k in gene_sets):
        raise ValueError("Supply at least one nonempty module name.")

    N, n = len(universe), len(selected)  # Total eligible genes, foreground size.
    records = []
    for name, raw_set in gene_sets.items():
        members = checked_ids(raw_set, name)
        if not members <= universe:
            raise ValueError(f"{name} contains IDs outside the eligible background.")
        K = len(members)  # Number of background genes in this module.
        shared = selected & members  # Set intersection; no double counting.
        k = len(shared)
        # sf(k-1) = Pr(X >= k), including the observed count in the upper tail.
        p = float(hypergeom.sf(k - 1, N, K, n))
        expected = n * K / N
        records.append({
            "module": name, "background_size": N, "foreground_size": n,
            "module_size": K, "observed_overlap": k, "expected_overlap": expected,
            "fold_enrichment": k / expected, "p_value": p,
            "overlap_ids": ";".join(sorted(shared)),
        })

    result = pd.DataFrame(records).set_index("module")
    # Include zero-overlap and non-significant modules in correction.
    result["bh_adjusted_p"] = benjamini_hochberg(result["p_value"])
    result["bh_rejected"] = result["bh_adjusted_p"] <= alpha
    return result.sort_values(["bh_adjusted_p", "p_value"], kind="stable")


def plot_enrichment(result: pd.DataFrame, alpha: float, path: Path) -> None:
    ordered = result.sort_values("bh_adjusted_p", ascending=False)
    evidence = -np.log10(ordered["bh_adjusted_p"].clip(lower=np.finfo(float).tiny))
    fig, ax = plt.subplots(figsize=(7.2, 4.7))
    ax.barh(ordered.index, evidence, color=np.where(ordered.bh_rejected, "#0b897a", "#a0afbf"))
    ax.axvline(-np.log10(alpha), linestyle="--", color="#415b76", label=f"BH threshold = {alpha}")
    ax.set(xlabel="−log10(BH-adjusted p-value)", title="Toy module over-representation")
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def run(output: Path, seed: int = 42, alpha: float = .05) -> None:
    output.mkdir(parents=True, exist_ok=True)
    background, foreground, gene_sets = simulate_sets(seed)
    results = overrepresentation(background, foreground, gene_sets, alpha)
    pd.DataFrame({"gene_id": background}).to_csv(output / "background.csv", index=False)
    pd.DataFrame({"gene_id": foreground}).to_csv(output / "foreground.csv", index=False)
    (output / "hypothetical_gene_sets.json").write_text(json.dumps(gene_sets, indent=2) + "\n")
    results.to_csv(output / "enrichment.csv")
    plot_enrichment(results, alpha, output / "enrichment.png")
    print(f"Eligible background: {len(background)}; foreground: {len(foreground)}; tested modules: {len(gene_sets)}")
    print(results[["observed_overlap", "expected_overlap", "fold_enrichment",
                   "bh_adjusted_p", "bh_rejected"]].to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--alpha", type=float, default=.05)
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    run(args.output, args.seed, args.alpha)
