import math
import tempfile
from pathlib import Path
import unittest
import numpy as np
import pandas as pd
from main import simulate_sets, benjamini_hochberg, overrepresentation, run


class EnrichmentTests(unittest.TestCase):
    def test_seed_reproducibility(self):
        self.assertEqual(simulate_sets(42), simulate_sets(42))

    def test_hand_calculated_hypergeometric_tail(self):
        u = list("abcdefghij")
        f = list("abc")
        r = overrepresentation(u, f, {"MODULE_X": list("abcd")})
        row = r.iloc[0]
        self.assertEqual(row.observed_overlap, 3)
        self.assertAlmostEqual(row.expected_overlap, 1.2)
        self.assertAlmostEqual(row.fold_enrichment, 2.5)
        self.assertAlmostEqual(row.p_value, math.comb(4, 3) / math.comb(10, 3))
        self.assertAlmostEqual(row.bh_adjusted_p, row.p_value)

    def test_tail_includes_all_larger_overlaps(self):
        u = list("abcdefghij")
        r = overrepresentation(u, list("abe"), {"MODULE_X": list("abcd")})
        p = (math.comb(4, 2)*math.comb(6, 1) + math.comb(4, 3)) / math.comb(10, 3)
        self.assertEqual(r.iloc[0].observed_overlap, 2)
        self.assertAlmostEqual(r.iloc[0].p_value, p)

    def test_zero_overlap_in_testing_family(self):
        u = list("abcdefghij")
        r = overrepresentation(u, list("abc"), {"MODULE_X": list("abcd"), "MODULE_ZERO": list("ef")})
        self.assertEqual(r.loc["MODULE_ZERO", "p_value"], 1)
        self.assertEqual(r.loc["MODULE_ZERO", "fold_enrichment"], 0)
        self.assertAlmostEqual(r.loc["MODULE_X", "bh_adjusted_p"], 2*4/120)

    def test_bh_reference_values(self):
        np.testing.assert_allclose(benjamini_hochberg([.01, .04, .03, .002]),
                                   [.02, .04, .04, .008])
        with self.assertRaises(ValueError):
            benjamini_hochberg([float("nan")])

    def test_reject_duplicates_and_invalid_universe(self):
        cases = [
            (["a", "a", "b"], ["a"], {"X": ["a"]}),
            (["a", "b"], ["a", "a"], {"X": ["a"]}),
            (["a", "b"], ["a"], {"X": ["a", "a"]}),
            (["a", "b"], ["z"], {"X": ["a"]}),
            (["a", "b"], ["a"], {"X": ["z"]}),
            (["a", "b"], [], {"X": ["a"]}),
            (["a", "b"], ["a"], {"X": []}),
        ]
        for args in cases:
            with self.subTest(args=args), self.assertRaises(ValueError):
                overrepresentation(*args)

    def test_hypothetical_signal_and_all_modules(self):
        u, f, sets = simulate_sets()
        r = overrepresentation(u, f, sets)
        self.assertEqual(set(r.index), set(sets))
        self.assertEqual(r.loc["MODULE_ALPHA", "observed_overlap"], 8)
        self.assertEqual(r.loc["MODULE_ZERO", "observed_overlap"], 0)
        np.testing.assert_allclose(r.bh_adjusted_p, benjamini_hochberg(r.p_value))
        self.assertTrue(r.loc["MODULE_ALPHA", "bh_rejected"])

    def test_run_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            run(path)
            self.assertTrue((path / "enrichment.png").stat().st_size > 0)
            table = pd.read_csv(path / "enrichment.csv")
            self.assertEqual(len(table), 6)
            self.assertTrue(table.bh_adjusted_p.between(0, 1).all())


if __name__ == "__main__":
    unittest.main()
