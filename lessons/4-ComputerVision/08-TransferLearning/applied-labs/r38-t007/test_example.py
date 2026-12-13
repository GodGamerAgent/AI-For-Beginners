from pathlib import Path
import subprocess
import sys
import unittest

from example import fill_missing, fit_mean


class MeanImputationTests(unittest.TestCase):
    def test_documented_example_runs_as_a_script(self):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("example.py"))],
            check=True, capture_output=True, text=True,
        )
        self.assertEqual(
            result.stdout,
            "Training mean: 3.0\nValidation after filling: [100, 3.0]\n",
        )
        self.assertEqual(result.stderr, "")

    def test_all_missing_validation_uses_the_same_mean(self):
        fitted_mean = fit_mean([2, None, 4])
        self.assertEqual(fill_missing([None, None], fitted_mean), [3.0, 3.0])

    def test_empty_validation_and_observed_zero(self):
        fitted_mean = fit_mean([None, 0])
        self.assertEqual(fill_missing([], fitted_mean), [])
        self.assertEqual(fill_missing([0, 7, None], fitted_mean), [0, 7, 0.0])

    def test_all_missing_or_empty_training_is_rejected(self):
        for training in ([None, None], []):
            with self.subTest(training=training):
                with self.assertRaisesRegex(ValueError, "at least one observed value"):
                    fit_mean(training)
