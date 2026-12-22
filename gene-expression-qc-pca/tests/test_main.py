import tempfile
from pathlib import Path
import unittest
import numpy as np
import pandas as pd
from main import simulate_counts, sample_qc, cpm, fit_pca, run


class QCPcaTests(unittest.TestCase):
    def test_seed_reproducibility(self):
        a, m = simulate_counts(42)
        b, n = simulate_counts(42)
        pd.testing.assert_frame_equal(a, b)
        pd.testing.assert_frame_equal(m, n)
        self.assertEqual(a.shape, (80, 14))

    def test_qc_known_values(self):
        counts = pd.DataFrame({"good": [300, 200, 0, 0], "sparse": [600, 0, 0, 0],
                               "shallow": [1, 1, 1, 1]})
        qc = sample_qc(counts, 500, .5)
        self.assertEqual(qc.loc["good", "library_size"], 500)
        self.assertEqual(qc.loc["good", "detected_fraction"], .5)
        self.assertTrue(qc.loc["good", "pass_qc"])
        self.assertEqual(qc.loc["sparse", "reason"], "low_detection")
        self.assertEqual(qc.loc["shallow", "reason"], "low_depth")

    def test_injected_bad_samples_flagged(self):
        counts, meta = simulate_counts()
        qc = sample_qc(counts)
        bad = set(meta.index[meta.simulation_note != "typical"])
        self.assertEqual(set(qc.index[~qc.pass_qc]), bad)

    def test_cpm_total_and_known_ratios(self):
        counts = pd.DataFrame({"a": [1, 3], "b": [2, 6]})
        normalized = cpm(counts)
        np.testing.assert_allclose(normalized.sum(axis=0), 1e6)
        np.testing.assert_allclose(normalized.a, [250000, 750000])
        np.testing.assert_allclose(normalized.a, normalized.b)

    def test_invalid_counts_and_zero_library(self):
        for bad in (-1, 1.2, float("nan")):
            with self.assertRaises(ValueError):
                sample_qc(pd.DataFrame({"a": [1, bad]}))
        with self.assertRaises(ValueError):
            cpm(pd.DataFrame({"zero": [0, 0]}))

    def test_pca_excludes_failed_qc(self):
        counts, _ = simulate_counts()
        qc = sample_qc(counts)
        scores, eigen = fit_pca(counts, qc)
        self.assertEqual(set(scores.index), set(qc.index[qc.pass_qc]))
        self.assertEqual(scores.shape, (12, 2))
        np.testing.assert_allclose(scores.mean(), 0, atol=1e-10)
        self.assertGreater(eigen.explained_variance_ratio.iloc[0], 0)
        self.assertLessEqual(eigen.explained_variance_ratio.sum(), 1 + 1e-12)

    def test_pca_rejects_insufficient_passes(self):
        counts, _ = simulate_counts()
        qc = sample_qc(counts)
        qc["pass_qc"] = False
        with self.assertRaises(ValueError):
            fit_pca(counts, qc)

    def test_run_exports_reproducible_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run(path)
            self.assertTrue((path / "pca.png").stat().st_size > 0)
            self.assertEqual(len(pd.read_csv(path / "sample_qc.csv")), 14)
            self.assertEqual(len(pd.read_csv(path / "pca_scores.csv")), 12)


if __name__ == "__main__":
    unittest.main()
