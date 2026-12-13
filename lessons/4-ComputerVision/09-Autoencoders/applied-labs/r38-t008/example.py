"""Validate and normalize a synthetic batch of grayscale images."""


def normalize_batch(batch):
    """Return a fresh nested list with the same (images, rows, columns) shape."""
    if not isinstance(batch, (list, tuple)) or not batch:
        raise ValueError("batch must contain at least one image")

    first_image = batch[0]
    if not isinstance(first_image, (list, tuple)) or not first_image:
        raise ValueError("images must contain at least one row")
    first_row = first_image[0]
    if not isinstance(first_row, (list, tuple)) or not first_row:
        raise ValueError("rows must contain at least one pixel")

    height, width = len(first_image), len(first_row)
    normalized = []
    for image_index, image in enumerate(batch):
        if not isinstance(image, (list, tuple)) or len(image) != height:
            raise ValueError(f"image {image_index} must contain {height} rows")
        normalized_image = []
        for row_index, row in enumerate(image):
            if not isinstance(row, (list, tuple)) or len(row) != width:
                raise ValueError(f"image {image_index}, row {row_index} must contain {width} pixels")
            normalized_row = []
            for column_index, pixel in enumerate(row):
                if type(pixel) not in (int, float) or not 0 <= pixel <= 255:
                    raise ValueError(
                        f"pixel at ({image_index}, {row_index}, {column_index}) "
                        f"must be a number in 0..255, got {pixel!r}"
                    )
                normalized_row.append(pixel / 255)
            normalized_image.append(normalized_row)
        normalized.append(normalized_image)
    return normalized


if __name__ == "__main__":
    missing_pixel = [[[0, None], [128, 64]]]
    try:
        normalize_batch(missing_pixel)
    except ValueError as error:
        print(f"Rejected: {error}")

    batch = [[[0, 255], [128, 64]]]
    normalized = normalize_batch(batch)
    shape = (len(normalized), len(normalized[0]), len(normalized[0][0]))
    print(f"Recovered shape: {shape}")
    print(f"Normalized batch: {normalized}")
