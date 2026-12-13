import unittest

from example import trace_iou


class BoxOverlapTests(unittest.TestCase):
    def test_partial_overlap_trace(self):
        self.assertEqual(
            trace_iou([0, 0, 2, 2], [1, 1, 3, 3]),
            {
                "size_a": (2, 2),
                "size_b": (2, 2),
                "area_a": 4,
                "area_b": 4,
                "overlap_bounds": (1, 1, 2, 2),
                "overlap_size": (1, 1),
                "intersection": 1,
                "union": 7,
                "iou": 1 / 7,
            },
        )

    def test_overlap_fixtures_and_invariants(self):
        box_a = [0, 0, 2, 2]
        cases = [
            ("partial", [1, 1, 3, 3], 1, 7, 1 / 7),
            ("identical", [0, 0, 2, 2], 4, 4, 1.0),
            ("disjoint", [3, 1, 5, 3], 0, 8, 0.0),
            ("edge contact", [2, 1, 4, 3], 0, 8, 0.0),
            ("contained", [0.5, 0.5, 1.5, 1.5], 1.0, 4.0, 0.25),
            ("zero-width box", [1, 0, 1, 2], 0, 4, 0.0),
        ]
        for name, box_b, intersection, union, iou in cases:
            with self.subTest(case=name):
                trace = trace_iou(box_a, box_b)
                self.assertEqual(
                    trace["union"] + trace["intersection"],
                    trace["area_a"] + trace["area_b"],
                )
                self.assertAlmostEqual(trace["iou"] * trace["union"], trace["intersection"])
                self.assertAlmostEqual(trace_iou(box_b, box_a)["iou"], trace["iou"])
                self.assertEqual(
                    (trace["intersection"], trace["union"], trace["iou"]),
                    (intersection, union, iou),
                )

    def test_zero_area_union_fallback(self):
        trace = trace_iou([1, 0, 1, 2], [1, 0, 1, 2])
        self.assertEqual((trace["intersection"], trace["union"], trace["iou"]), (0, 0, 0.0))

    def test_inverted_coordinates_in_either_box(self):
        valid = [0, 0, 2, 2]
        for box_a, box_b in [([2, 0, 0, 2], valid), (valid, [0, 2, 2, 0])]:
            with self.subTest(box_a=box_a, box_b=box_b):
                with self.assertRaisesRegex(ValueError, "x_min <= x_max and y_min <= y_max"):
                    trace_iou(box_a, box_b)
