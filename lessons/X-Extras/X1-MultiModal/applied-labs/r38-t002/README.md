# Evaluate fixed binary predictions

The lesson picks an image label from CLIP's scores. This lab uses synthetic binary predictions and known labels to show what happens after label selection. It covers metric arithmetic on a tiny fixture. Model inference, multiclass evaluation, and measuring performance on a dataset are outside the scope.

From the repository root, run with Python 3 and its standard library.

```sh
python3 lessons/X-Extras/X1-MultiModal/applied-labs/r38-t002/example.py
```

The fixed labels are `y_true = [1, 1, 0, 0]` and `y_pred = [1, 0, 1, 0]`. Each position represents the same example in both lists. The confusion matrix uses true labels for rows and predicted labels for columns, in order `0, 1`. Its layout is `[[TN, FP], [FN, TP]]`.

```text
Confusion matrix: [[1, 1], [1, 1]]
TP=1, FN=1, FP=1, TN=1
Precision=0.5, recall=0.5
```

In the balanced fixture, the true labels contain two positives and two negatives. Precision divides TP by the number of predicted positives, `TP + FP`. Recall divides TP by the number of actual positives, `TP + FN`. The counts can differ when the predictions and true labels have different class balances. This lab uses `0.0` as the fallback exactly when the corresponding denominator is zero. With a positive denominator, it uses ordinary division, even when the numerator is zero.

| Case | True labels | Predicted labels | Expected result |
| --- | --- | --- | --- |
| Smallest valid positive match | `[1]` | `[1]` | Precision and recall both `1.0` |
| Imbalanced labels | `[1, 1, 1, 0]` | `[1, 0, 0, 1]` | Precision `1/2`, recall `1/3` |
| No predicted positives | `[1, 0]` | `[0, 0]` | Precision `0.0` by policy, recall `0.0 / 1` |
| No actual positives | `[0, 0]` | `[1, 0]` | Precision `0.0 / 1`, recall `0.0` by policy |
| Neither kind of positive | `[0]` | `[0]` | Both denominators are zero and both metrics are `0.0` |
| Unequal lengths | `[1, 0]` | `[1]` | `ValueError` |
| Empty pair | `[]` | `[]` | `ValueError` |
| Invalid label | `[2]` | `[0]` | `ValueError` |

Run the checks from the repository root.

```sh
python3 -m unittest discover -s lessons/X-Extras/X1-MultiModal/applied-labs/r38-t002 -p "test_*.py"
```
