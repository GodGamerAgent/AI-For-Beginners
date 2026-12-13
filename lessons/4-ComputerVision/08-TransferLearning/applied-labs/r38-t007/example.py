"""Fit a missing-value mean on training data and reuse it for validation."""

from statistics import mean


def fit_mean(training):
    """Learn the mean from the observed training values."""
    observed = [value for value in training if value is not None]
    if not observed:
        raise ValueError("training must contain at least one observed value")
    return float(mean(observed))


def fill_missing(values, fitted_mean):
    """Fill None using the fitted value, preserving every observed value."""
    return [fitted_mean if value is None else value for value in values]


if __name__ == "__main__":
    training = [2, None, 4]
    validation = [100, None]
    fitted_mean = fit_mean(training)
    print(f"Training mean: {fitted_mean}")
    print(f"Validation after filling: {fill_missing(validation, fitted_mean)}")
