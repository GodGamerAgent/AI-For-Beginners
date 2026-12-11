import unittest

from example import evaluate_rate, perceptron_step


class PerceptronExperimentTests(unittest.TestCase):
    def test_controlled_comparison_matches_hand_calculations(self):
        for rate, expected in [
            (0.5, (0, [0.5, 1.0], 0.5, 3.0, 1, 2.0)),
            (1, (0, [1, 2], 1, 6, 1, 4)),
            (2, (0, [2, 4], 2, 12, 1, 8)),
        ]:
            with self.subTest(rate=rate):
                self.assertEqual(evaluate_rate(rate), expected)

    def test_zero_score_predicts_zero_and_correct_prediction_needs_no_update(self):
        self.assertEqual(perceptron_step([2, -1], 0, [1, 2], 0, 1), (0, [2, -1], 0))

    def test_false_positive_moves_weights_in_opposite_direction(self):
        self.assertEqual(perceptron_step([1, 2], 1, [1, 2], 0, 1), (1, [0, 0], 0))

    def test_invalid_shape_and_target(self):
        for weights, features, target, message in [
            ([0], [1, 2], 1, "each have length 2"),
            ([0, 0], [1, 2, 3], 1, "each have length 2"),
            ([0, 0], [1, 2], 2, "target must be an integer 0 or 1"),
        ]:
            with self.subTest(weights=weights, features=features, target=target):
                with self.assertRaisesRegex(ValueError, message):
                    perceptron_step(weights, 0, features, target, 1)
