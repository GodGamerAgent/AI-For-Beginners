import unittest

from example import binary_metrics


class BinaryMetricsTests(unittest.TestCase):
    def test_balanced_fixture(self):
        self.assertEqual(
            binary_metrics([1, 1, 0, 0], [1, 0, 1, 0]),
            ([[1, 1], [1, 1]], 0.5, 0.5),
        )

    def test_imbalanced_fixture_distinguishes_precision_from_recall(self):
        self.assertEqual(
            binary_metrics([1, 1, 1, 0], [1, 0, 0, 1]),
            ([[0, 1], [2, 1]], 0.5, 1 / 3),
        )

    def test_single_correct_positive(self):
        self.assertEqual(binary_metrics([1], [1]), ([[0, 0], [0, 1]], 1.0, 1.0))

    def test_no_predicted_positives(self):
        self.assertEqual(binary_metrics([1, 0], [0, 0]), ([[1, 0], [1, 0]], 0.0, 0.0))

    def test_no_actual_positives(self):
        self.assertEqual(binary_metrics([0, 0], [1, 0]), ([[1, 1], [0, 0]], 0.0, 0.0))

    def test_both_denominators_zero(self):
        self.assertEqual(binary_metrics([0], [0]), ([[1, 0], [0, 0]], 0.0, 0.0))

    def test_unequal_lengths(self):
        with self.assertRaisesRegex(ValueError, "same non-zero length"):
            binary_metrics([1, 0], [1])

    def test_empty_input(self):
        with self.assertRaisesRegex(ValueError, "same non-zero length"):
            binary_metrics([], [])

    def test_nonbinary_labels_in_either_input(self):
        for y_true, y_pred in [([2], [0]), ([0], [-1]), ([0], [1.0]), ([True], [0])]:
            with self.subTest(y_true=y_true, y_pred=y_pred):
                with self.assertRaisesRegex(ValueError, "integers 0 or 1"):
                    binary_metrics(y_true, y_pred)
