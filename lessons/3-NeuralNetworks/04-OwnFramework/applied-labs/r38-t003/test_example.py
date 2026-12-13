import unittest

from example import perceptron_step


class PerceptronStepTests(unittest.TestCase):
    def test_matches_hand_calculated_table(self):
        cases = [
            ("zero tie, missed positive", ([0, 0], 0, [1, 2], 1, 1), (0, 0, [1, 2], 1)),
            ("positive, correct", ([1, 2], 1, [1, 2], 1, 1), (6, 1, [1, 2], 1)),
            ("negative, correct", ([-1, 0], 0, [1, 2], 0, 1), (-1, 0, [-1, 0], 0)),
            ("positive, false positive", ([1, 2], 1, [1, 2], 0, 1), (6, 1, [0, 0], 0)),
            ("zero tie, half rate", ([0, 0], 0, [1, 2], 1, 0.5), (0, 0, [0.5, 1.0], 0.5)),
        ]
        for description, inputs, expected in cases:
            with self.subTest(case=description):
                self.assertEqual(perceptron_step(*inputs), expected)

    def test_preserves_input_weights(self):
        weights = [0, 0]
        perceptron_step(weights, 0, [1, 2], 1)
        self.assertEqual(weights, [0, 0])

    def test_wrong_vector_lengths(self):
        for weights, features in [([0], [1, 2]), ([0, 0], [1, 2, 3])]:
            with self.subTest(weights=weights, features=features):
                with self.assertRaisesRegex(ValueError, "each have length 2"):
                    perceptron_step(weights, 0, features, 1)

    def test_nonbinary_target(self):
        with self.assertRaisesRegex(ValueError, "target must be an integer 0 or 1"):
            perceptron_step([0, 0], 0, [1, 2], 2)
