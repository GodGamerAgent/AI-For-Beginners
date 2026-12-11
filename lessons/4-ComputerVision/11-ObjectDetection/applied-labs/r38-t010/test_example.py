import unittest

from example import intersection_over_union


class IoUScenarioTests(unittest.TestCase):
    def test_predict_output_for_partial_overlap(self):
        self.assertAlmostEqual(intersection_over_union([0, 0, 2, 2], [1, 1, 3, 3]), 1 / 7)

    def test_diagnose_inverted_box_and_fix_coordinate_order(self):
        reference = [0, 0, 2, 2]
        with self.assertRaisesRegex(ValueError, "inverted box"):
            intersection_over_union([2, 0, 0, 2], reference)
        self.assertEqual(intersection_over_union([0, 0, 2, 2], reference), 1.0)
        with self.assertRaisesRegex(ValueError, "inverted box"):
            intersection_over_union(reference, [0, 2, 2, 0])

    def test_choose_zero_area_boundary_policy(self):
        line_box = [1, 0, 1, 2]
        self.assertEqual(intersection_over_union(line_box, [0, 0, 2, 2]), 0.0)
        self.assertEqual(intersection_over_union(line_box, line_box), 0.0)

    def test_identical_disjoint_and_touching_boxes(self):
        first = [0, 0, 2, 2]
        for second, expected in [
            ([0, 0, 2, 2], 1.0),
            ([3, 3, 5, 5], 0.0),
            ([2, 0, 4, 2], 0.0),
        ]:
            with self.subTest(second=second):
                self.assertEqual(intersection_over_union(first, second), expected)
