# Trace a single perceptron update

This local lab uses a synthetic two-feature sample to practice the weighted sum introduced in the lesson. It covers one update of a single binary perceptron. The lesson's multilayer network, backpropagation, and training over a dataset are outside the scope.

From the repository root, run with Python 3 and its standard library.

```sh
python3 lessons/3-NeuralNetworks/04-OwnFramework/applied-labs/r38-t003/example.py
```

The fixed inputs are weights `[0, 0]`, bias `0`, features `[1, 2]`, target `1`, and learning rate `1`.

```text
Initial score=0, prediction=0
Updated weights=[1, 2], bias=1
```

The score is `w1 * x1 + w2 * x2 + bias`. A strictly positive score predicts `1`. An exact zero ties and predicts `0`, as does a negative score. The update uses `adjustment = learning_rate * (target - prediction)`. Add `adjustment * feature` to each corresponding weight, and add `adjustment` to the bias. A correct prediction gives an adjustment of zero.

## Compare with hand-calculated results

For the fixed inputs the score is `0 * 1 + 0 * 2 + 0 = 0`, so the tie rule gives prediction `0`. The adjustment is `1 * (1 - 0) = 1`. The weights become `[0 + 1 * 1, 0 + 1 * 2] = [1, 2]` and the bias becomes `0 + 1 = 1`.

The tests compare the implementation to this table using the same feature vector `[1, 2]` in every row.

| Initial weights | Bias | Target | Learning rate | Initial score | Prediction | Updated weights | Updated bias |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `[0, 0]` | 0 | 1 | 1 | 0 | 0 | `[1, 2]` | 1 |
| `[1, 2]` | 1 | 1 | 1 | 6 | 1 | `[1, 2]` | 1 |
| `[-1, 0]` | 0 | 0 | 1 | -1 | 0 | `[-1, 0]` | 0 |
| `[1, 2]` | 1 | 0 | 1 | 6 | 1 | `[0, 0]` | 0 |
| `[0, 0]` | 0 | 1 | 0.5 | 0 | 0 | `[0.5, 1.0]` | 0.5 |

Pass two numeric weights and two numeric features with a numeric bias and learning rate. A vector of a different length or a target other than integer `0` or `1` raises `ValueError`.

Run the checks from the repository root.

```sh
python3 -m unittest discover -s lessons/3-NeuralNetworks/04-OwnFramework/applied-labs/r38-t003 -p "test_*.py"
```
