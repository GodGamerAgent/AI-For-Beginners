"""Compare learning rates on one synthetic two-feature perceptron update."""


def weighted_score(weights, bias, features):
    return weights[0] * features[0] + weights[1] * features[1] + bias


def perceptron_step(weights, bias, features, target, learning_rate):
    """Return the initial prediction, updated weights, and updated bias."""
    if len(weights) != 2 or len(features) != 2:
        raise ValueError("weights and features must each have length 2")
    if type(target) is not int or target not in (0, 1):
        raise ValueError("target must be an integer 0 or 1")

    prediction = int(weighted_score(weights, bias, features) > 0)
    adjustment = learning_rate * (target - prediction)
    updated_weights = [
        weight + adjustment * feature
        for weight, feature in zip(weights, features)
    ]
    return prediction, updated_weights, bias + adjustment


def evaluate_rate(rate):
    """Return the update and measured effect for the same starting state at each rate."""
    weights, bias = [0, 0], 0
    features, target = [1, 2], 1
    prediction, new_weights, new_bias = perceptron_step(weights, bias, features, target, rate)
    score_after = weighted_score(new_weights, new_bias, features)
    movement = sum(abs(new - old) for new, old in zip(new_weights, weights)) + abs(new_bias - bias)
    return prediction, new_weights, new_bias, score_after, int(score_after > 0), movement


if __name__ == "__main__":
    for rate in (0.5, 1, 2):
        before, weights, bias, score, after, movement = evaluate_rate(rate)
        print(
            f"rate={rate}: prediction {before} -> {after}, weights={weights}, bias={bias}, "
            f"score={score:g}, parameter change={movement:g}"
        )
