"""Run one prediction and update for a two-feature perceptron."""


def perceptron_step(weights, bias, features, target, learning_rate=1):
    """Return the initial score and prediction, then the updated weights and bias."""
    if len(weights) != 2 or len(features) != 2:
        raise ValueError("weights and features must each have length 2")
    if type(target) is not int or target not in (0, 1):
        raise ValueError("target must be an integer 0 or 1")

    score = weights[0] * features[0] + weights[1] * features[1] + bias
    prediction = int(score > 0)
    adjustment = learning_rate * (target - prediction)
    updated_weights = [
        weight + adjustment * feature
        for weight, feature in zip(weights, features)
    ]
    updated_bias = bias + adjustment
    return score, prediction, updated_weights, updated_bias


if __name__ == "__main__":
    weights, bias = [0, 0], 0
    features, target, learning_rate = [1, 2], 1, 1
    score, prediction, updated_weights, updated_bias = perceptron_step(
        weights, bias, features, target, learning_rate
    )
    print(f"Initial score={score}, prediction={prediction}")
    print(f"Updated weights={updated_weights}, bias={updated_bias}")
