"""Educational synthetic gene-expression quality control and PCA."""
from __future__ import annotations
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save plots without needing a GUI.
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA


def simulate_counts(seed: int = 42) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return genes x samples counts and sample metadata; all IDs are fictional."""
    rng = np.random.default_rng(seed)
    genes = [f"HYP_{i:03d}" for i in range(1, 81)]
    samples = [f"SAMPLE_{i:02d}" for i in range(1, 15)]
    groups = ["A"] * 7 + ["B"] * 7

    # Each hypothetical gene has a different typical abundance.
    base = rng.lognormal(mean=3.5, sigma=0.5, size=len(genes))
    means = base[:, None] * rng.uniform(0.8, 1.2, size=len(samples))
    # Deliberately introduce a group-associated expression pattern.
    means[:15, 7:] *= 2.0
    means[15:30, 7:] *= 0.5
    # A deliberately shallow library is the first QC challenge.
    means[:, -2] *= 0.025
    counts = rng.poisson(means)
    # The second QC challenge has many missing (zero-count) features.
    counts[rng.choice(len(genes), size=62, replace=False), -1] = 0

    matrix = pd.DataFrame(counts, index=pd.Index(genes, name="gene_id"), columns=samples)
    metadata = pd.DataFrame({
        "sample_id": samples, "group": groups,
        "simulation_note": ["typical"] * 12 + ["injected_low_depth", "injected_dropout"],
    }).set_index("sample_id")
    return matrix, metadata


def validate_counts(counts: pd.DataFrame) -> None:
    """Require unique identifiers and a nonempty integer count matrix."""
    if counts.empty or not counts.index.is_unique or not counts.columns.is_unique:
        raise ValueError("Counts must be nonempty with unique gene and sample IDs.")
    values = counts.to_numpy(dtype=float)
    if not np.isfinite(values).all() or (values < 0).any() or (values % 1 != 0).any():
        raise ValueError("Counts must be finite nonnegative integers.")


def sample_qc(counts: pd.DataFrame, min_library: int = 500,
              min_detected_fraction: float = 0.5) -> pd.DataFrame:
    """Flag samples using transparent toy cutoffs, not group labels."""
    validate_counts(counts)
    if min_library <= 0 or not 0 < min_detected_fraction <= 1:
        raise ValueError("Use a positive minimum library size and detection fraction in (0, 1].")
    library_size = counts.sum(axis=0)
    detected = (counts > 0).sum(axis=0)
    fraction = detected / len(counts)
    low_depth = library_size < min_library
    low_detection = fraction < min_detected_fraction
    reasons = [
        ";".join(reason for reason, flag in (("low_depth", d), ("low_detection", f)) if flag)
        or "pass" for d, f in zip(low_depth, low_detection)
    ]
    return pd.DataFrame({
        "library_size": library_size, "detected_genes": detected,
        "detected_fraction": fraction, "pass_qc": ~(low_depth | low_detection),
        "reason": reasons,
    }).rename_axis("sample_id")


def cpm(counts: pd.DataFrame) -> pd.DataFrame:
    """Counts per million: correct for different total library sizes."""
    validate_counts(counts)
    sizes = counts.sum(axis=0)
    if (sizes == 0).any():
        raise ValueError("CPM is undefined for a zero-total library.")
    return counts.div(sizes, axis="columns") * 1_000_000


def fit_pca(counts: pd.DataFrame, qc: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Fit 2-component PCA on passing samples only, using log2(CPM + 1)."""
    validate_counts(counts)
    if not qc.index.is_unique or set(qc.index) != set(counts.columns):
        raise ValueError("QC rows must match sample IDs exactly.")
    passing = qc.reindex(counts.columns)["pass_qc"].astype(bool)
    accepted = counts.loc[:, passing]
    if accepted.shape[1] < 3 or accepted.shape[0] < 2:
        raise ValueError("Need at least three passing samples and two genes for 2D PCA.")

    # PCA expects samples as rows and genes as columns. Center genes, no unit scaling.
    logged = np.log2(cpm(accepted) + 1).T
    if np.allclose(logged.to_numpy(), logged.iloc[0].to_numpy()):
        raise ValueError("PCA requires variation between samples.")
    model = PCA(n_components=2, svd_solver="full")
    scores = model.fit_transform(logged)
    coordinates = pd.DataFrame(scores, index=logged.index, columns=["PC1", "PC2"])
    coordinates.index.name = "sample_id"
    variance = pd.DataFrame({"component": ["PC1", "PC2"],
                             "explained_variance_ratio": model.explained_variance_ratio_})
    return coordinates, variance


def plot_pca(coordinates: pd.DataFrame, variance: pd.DataFrame, groups: pd.Series,
             path: Path) -> None:
    """Plot passing samples only. Group labels are used for color, not fitting."""
    fig, ax = plt.subplots(figsize=(7.2, 5))
    palette = {"A": "#2463a7", "B": "#098b77"}
    for label in sorted(groups.loc[coordinates.index].unique()):
        part = coordinates.loc[groups.loc[coordinates.index] == label]
        ax.scatter(part["PC1"], part["PC2"], s=65, color=palette.get(label), label=f"Group {label}")
    for idx, row in coordinates.iterrows():
        ax.annotate(idx.replace("SAMPLE_", "S"), (row.PC1, row.PC2),
                    xytext=(4, 4), textcoords="offset points", fontsize=8)
    ratios = variance["explained_variance_ratio"]
    ax.set(xlabel=f"PC1 ({ratios.iloc[0]:.1%} variance)",
           ylabel=f"PC2 ({ratios.iloc[1]:.1%} variance)",
           title="PCA of QC-passing synthetic samples")
    ax.axhline(0, color="#bbb", linewidth=0.6)
    ax.axvline(0, color="#bbb", linewidth=0.6)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def run(output: Path, seed: int = 42) -> None:
    output.mkdir(parents=True, exist_ok=True)
    counts, metadata = simulate_counts(seed)
    qc = sample_qc(counts)
    coordinates, variance = fit_pca(counts, qc)
    counts.to_csv(output / "synthetic_counts.csv")
    metadata.to_csv(output / "sample_metadata.csv")
    qc.join(metadata).to_csv(output / "sample_qc.csv")
    coordinates.join(metadata[["group"]]).to_csv(output / "pca_scores.csv")
    variance.to_csv(output / "pca_variance.csv", index=False)
    plot_pca(coordinates, variance, metadata["group"], output / "pca.png")
    print(f"Synthetic samples: {len(qc)}; passing QC: {int(qc.pass_qc.sum())}")
    print(qc.loc[~qc.pass_qc, ["library_size", "detected_fraction", "reason"]].to_string())
    print(variance.to_string(index=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    run(args.output, args.seed)
