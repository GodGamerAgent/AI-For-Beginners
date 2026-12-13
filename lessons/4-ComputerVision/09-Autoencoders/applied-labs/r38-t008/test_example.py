import unittest

from example import normalize_batch


class NormalizeBatchTests(unittest.TestCase):
    def test_required_fixture_preserves_shape_input_and_endpoints(self):
        batch = [[[0, 255], [128, 64]]]
        result = normalize_batch(batch)
        self.assertEqual(result, [[[0.0, 1.0], [128 / 255, 64 / 255]]])
        self.assertEqual((len(result), len(result[0]), len(result[0][0])), (1, 2, 2))
        self.assertEqual(batch, [[[0, 255], [128, 64]]])

    def test_missing_pixel_then_recovery_in_same_process(self):
        with self.assertRaisesRegex(ValueError, r"pixel at \(0, 0, 1\).*got None"):
            normalize_batch([[[0, None], [128, 64]]])
        self.assertEqual(
            normalize_batch([[[0, 255], [128, 64]]]),
            [[[0.0, 1.0], [128 / 255, 64 / 255]]],
        )

    def test_numeric_batch_with_two_images(self):
        self.assertEqual(
            normalize_batch([[[0, 127.5]], [[255, 0]]]),
            [[[0.0, 0.5]], [[1.0, 0.0]]],
        )

    def test_invalid_numeric_range(self):
        for pixel in (-1, 256, float("nan"), float("inf")):
            with self.subTest(pixel=pixel):
                with self.assertRaisesRegex(ValueError, r"number in 0\.\.255"):
                    normalize_batch([[[pixel]]])

    def test_invalid_shapes(self):
        for batch, message in [
            ([], "batch must contain at least one image"),
            ([[]], "images must contain at least one row"),
            ([[[]]], "rows must contain at least one pixel"),
            ([[[0, 1], [2]]], "row 1 must contain 2 pixels"),
            ([[[0], [1]], [[2]]], "image 1 must contain 2 rows"),
        ]:
            with self.subTest(batch=batch):
                with self.assertRaisesRegex(ValueError, message):
                    normalize_batch(batch)
