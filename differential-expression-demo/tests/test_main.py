import tempfile
from pathlib import Path
import unittest
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind
from main import simulate_expression, benjamini_hochberg, analyze, run


class DifferentialExpressionTests(unittest.TestCase):
    def test_bh_hand_calculated_unsorted(self):
        np.testing.assert_allclose(benjamini_hochberg([.01, .04, .03, .002]),
                                   [.02, .04, .04, .008])

    def test_bh_monotonic_ties_and_bounds(self):
        p = np.array([.7, .01, .01, 1, 0, .4])
        q = benjamini_hochberg(p)
        self.assertTrue(np.all(np.diff(q[np.argsort(p)]) >= -1e-12))
        self.assertTrue(np.all(q >= p - 1e-12))
        self.assertTrue(np.all(q <= 1))
        self.assertEqual(q[1], q[2])
        self.assertEqual(q[4], 0)
        self.assertEqual(len(benjamini_hochberg([])), 0)

    def test_reject_invalid_p_values(self):
        for values in ([1.2], [-.1], [float("nan")], [[.1]]):
            with self.assertRaises(ValueError):
                benjamini_hochberg(values)

    def test_seed_reproducibility_and_shape(self):
        a, labels, truth = simulate_expression()
        b, labels2, truth2 = simulate_expression()
        pd.testing.assert_frame_equal(a, b)
        pd.testing.assert_series_equal(labels, labels2)
        pd.testing.assert_frame_equal(truth, truth2)
        self.assertEqual(a.shape, (60, 16))

    def test_welch_and_group_direction(self):
        matrix = pd.DataFrame([[1, 2, 3, 5, 7, 8]], index=["HYP_X"],
                              columns=["a1", "a2", "a3", "b1", "b2", "b3"])
        groups = pd.Series(["A"]*3 + ["B"]*3, index=matrix.columns)
        r = analyze(matrix, groups).iloc[0]
        expected = ttest_ind([5, 7, 8], [1, 2, 3], equal_var=False).pvalue
        self.assertAlmostEqual(r.p_value, expected)
        self.assertAlmostEqual(r.log2_difference_B_minus_A, 20/3 - 2)
        self.assertAlmostEqual(r.bh_adjusted_p, expected)

    def test_full_testing_family_and_injected_direction(self):
        matrix, groups, truth = simulate_expression()
        r = analyze(matrix, groups)
        self.assertEqual(set(r.index), set(matrix.index))
        np.testing.assert_allclose(r.bh_adjusted_p,
                                   benjamini_hochberg(r.p_value))
        self.assertTrue((r.loc[truth.index[:6], "log2_difference_B_minus_A"] > 0).all())
        self.assertTrue((r.loc[truth.index[6:12], "log2_difference_B_minus_A"] < 0).all())

    def test_constant_rows_conservative(self):
        matrix = pd.DataFrame([[1, 1, 2, 2]], index=["HYP_X"], columns=list("abcd"))
        labels = pd.Series(["A", "A", "B", "B"], index=matrix.columns)
        r = analyze(matrix, labels).iloc[0]
        self.assertEqual(r.test_status, "untestable_zero_variance")
        self.assertEqual(r.p_value, 1)
        self.assertFalse(r.bh_rejected)

    def test_labels_align_by_id_and_bad_labels_rejected(self):
        matrix, groups, _ = simulate_expression()
        pd.testing.assert_frame_equal(analyze(matrix, groups), analyze(matrix, groups[::-1]))
        with self.assertRaises(ValueError):
            analyze(matrix, groups.iloc[:-1])
        with self.assertRaises(ValueError):
            analyze(matrix, groups.replace({"A": "B"}))

    def test_run_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run(path)
            self.assertTrue((path / "volcano.png").stat().st_size > 0)
            results = pd.read_csv(path / "differential_expression.csv")
            self.assertEqual(len(results), 60)
            self.assertTrue(results.bh_adjusted_p.between(0, 1).all())


if __name__ == "__main__":
    unittest.main()
