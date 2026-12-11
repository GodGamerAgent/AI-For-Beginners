"""Compare two synthetic axis-aligned boxes by area overlap."""


def box_area(box):
    """Validate the endpoint order and return the box area."""
    x_min, y_min, x_max, y_max = box
    if x_min > x_max or y_min > y_max:
        raise ValueError("inverted box: minimum coordinate exceeds its maximum")
    return (x_max - x_min) * (y_max - y_min)


def intersection_over_union(first, second):
    """Return IoU for two (x_min, y_min, x_max, y_max) boxes."""
    area_first = box_area(first)
    area_second = box_area(second)

    overlap_width = max(0, min(first[2], second[2]) - max(first[0], second[0]))
    overlap_height = max(0, min(first[3], second[3]) - max(first[1], second[1]))
    intersection = overlap_width * overlap_height
    union = area_first + area_second - intersection
    return intersection / union if union else 0.0


if __name__ == "__main__":
    first = [0, 0, 2, 2]
    second = [1, 1, 3, 3]
    print(f"IoU: {intersection_over_union(first, second)}")
