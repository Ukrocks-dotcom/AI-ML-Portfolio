import unittest
import numpy as np
from main import dataset, train, predict_digit, evaluate


class DigitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.xtrain, cls.xtest, cls.ytrain, cls.ytest = dataset()
        cls.model = train(cls.xtrain, cls.ytrain)

    def test_inputs(self):
        self.assertIn(predict_digit(self.model, self.xtest[0]), range(10))
        with self.assertRaises(ValueError):
            predict_digit(self.model, np.zeros(63))
        with self.assertRaises(ValueError):
            predict_digit(self.model, np.full(64, np.nan))
        with self.assertRaises(ValueError):
            predict_digit(self.model, np.full(64, 100))

    def test_metrics_and_counts(self):
        report = evaluate()
        self.assertEqual(report["train_size"] + report["test_size"], 1797)
        self.assertGreater(report["fixed_scale_svc_accuracy"], report["majority_baseline_accuracy"])
        self.assertEqual(np.sum(report["confusion_matrix"]), report["test_size"])
        self.assertEqual(len(report["noise_stress_test"]), 5)


if __name__ == "__main__":
    unittest.main()
