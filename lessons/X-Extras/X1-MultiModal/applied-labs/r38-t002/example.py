"""Evaluate fixed binary labels with a zero-denominator policy."""


def binary_metrics(y_true, y_pred):
    """Return counts with rows for true labels and columns for predictions.

    Supply non-empty, equally long sequences of integer labels 0 and 1.
    Either metric returns 0.0 if its denominator is zero.
    """
    if len(y_true) != len(y_pred) or len(y_true) == 0:
        raise ValueError("label lists must have the same non-zero length")

    matrix = [[0, 0], [0, 0]]
    for actual, predicted in zip(y_true, y_pred):
        if any(type(label) is not int or label not in (0, 1)
               for label in (actual, predicted)):
            raise ValueError("labels must be integers 0 or 1")
        matrix[actual][predicted] += 1

    (tn, fp), (fn, tp) = matrix
    predicted_positives = tp + fp
    actual_positives = tp + fn
    precision = tp / predicted_positives if predicted_positives else 0.0
    recall = tp / actual_positives if actual_positives else 0.0
    return matrix, precision, recall


if __name__ == "__main__":
    y_true = [1, 1, 0, 0]
    y_pred = [1, 0, 1, 0]
    matrix, precision, recall = binary_metrics(y_true, y_pred)
    (tn, fp), (fn, tp) = matrix
    print(f"Confusion matrix: {matrix}")
    print(f"TP={tp}, FN={fn}, FP={fp}, TN={tn}")
    print(f"Precision={precision}, recall={recall}")
