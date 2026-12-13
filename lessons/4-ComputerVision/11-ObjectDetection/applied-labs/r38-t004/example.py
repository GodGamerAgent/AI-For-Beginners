"""Trace the intersection-over-union of two axis-aligned boxes."""


def trace_iou(box_a, box_b):
    """Return the geometry and IoU for boxes in (x_min, y_min, x_max, y_max) order."""
    a_left, a_top, a_right, a_bottom = box_a
    b_left, b_top, b_right, b_bottom = box_b

    width_a, height_a = a_right - a_left, a_bottom - a_top
    width_b, height_b = b_right - b_left, b_bottom - b_top
    if min(width_a, height_a, width_b, height_b) < 0:
        raise ValueError("each box must have x_min <= x_max and y_min <= y_max")
    area_a = width_a * height_a
    area_b = width_b * height_b

    left = max(a_left, b_left)
    top = max(a_top, b_top)
    right = min(a_right, b_right)
    bottom = min(a_bottom, b_bottom)
    overlap_width = max(0, right - left)
    overlap_height = max(0, bottom - top)
    intersection = overlap_width * overlap_height
    union = area_a + area_b - intersection
    iou = intersection / union if union else 0.0

    return {
        "size_a": (width_a, height_a),
        "size_b": (width_b, height_b),
        "area_a": area_a,
        "area_b": area_b,
        "overlap_bounds": (left, top, right, bottom),
        "overlap_size": (overlap_width, overlap_height),
        "intersection": intersection,
        "union": union,
        "iou": iou,
    }


if __name__ == "__main__":
    box_a = [0, 0, 2, 2]
    box_b = [1, 1, 3, 3]
    trace = trace_iou(box_a, box_b)
    print(f"Box A size={trace['size_a']}, area={trace['area_a']}")
    print(f"Box B size={trace['size_b']}, area={trace['area_b']}")
    print(f"Overlap bounds={trace['overlap_bounds']}, size={trace['overlap_size']}")
    print(f"Intersection={trace['intersection']}, union={trace['union']}")
    print(f"IoU={trace['iou']}")
