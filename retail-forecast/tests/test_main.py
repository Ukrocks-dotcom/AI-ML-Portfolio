import unittest
import numpy as np
from main import features, simulate, build_training_data, run


class ForecastTests(unittest.TestCase):
    def test_time_order_and_lags(self):
        series = np.arange(20)
        row = features(series[:14], 14, 1)
        self.assertEqual(row[:3], [13, 7, 0])
        self.assertEqual(row[3], 10)
        with self.assertRaises(ValueError):
            features(series, 14, 1)

    def test_future_change_cannot_change_training_rows(self):
        sales, promo = simulate()
        x, y = build_training_data(sales, promo, 100)
        sales[100:] = 9999
        x2, y2 = build_training_data(sales, promo, 100)
        np.testing.assert_array_equal(x, x2)
        np.testing.assert_array_equal(y, y2)

    def test_report(self):
        result = run()
        self.assertEqual(result["test_days"], 146)
        self.assertGreaterEqual(result["gradient_boosting"]["mae_units"], 0)
        self.assertGreaterEqual(result["next_day_no_promotion"], 0)


if __name__ == "__main__":
    unittest.main()
