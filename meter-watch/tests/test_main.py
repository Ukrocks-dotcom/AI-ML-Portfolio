import unittest
import numpy as np
from main import simulate, run


class MeterWatchTests(unittest.TestCase):
    def test_data_split_and_repeatability(self):
        x, power, labels = simulate()
        self.assertEqual(x.shape, (2400, 4))
        self.assertTrue(np.all(labels[:1440] == 0))
        self.assertTrue(np.array_equal(power, simulate()[1]))

    def test_evaluation_metrics(self):
        result = run()
        self.assertEqual(result["rows"]["test"], 480)
        self.assertGreater(result["test_anomalies"], 0)
        for model in ("isolation_forest", "absolute_residual_baseline"):
            self.assertTrue(0 <= result[model]["f1"] <= 1)
            self.assertTrue(0 <= result[model]["roc_auc"] <= 1)


if __name__ == "__main__":
    unittest.main()
