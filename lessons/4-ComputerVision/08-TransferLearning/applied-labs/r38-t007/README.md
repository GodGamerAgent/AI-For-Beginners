# Fit a missing-value mean on training data

The transfer-learning lesson shows how a learned component can be reused on new inputs. This local example applies reuse to preprocessing one synthetic numeric feature. It demonstrates where a fitted statistic comes from and how to apply it to held-out data. It does not load a network or measure model accuracy.

From the repository root, run with Python 3 and its standard library.

~~~sh
python3 lessons/4-ComputerVision/08-TransferLearning/applied-labs/r38-t007/example.py
~~~

The training observations are `[2, None, 4]` and validation is `[100, None]`. Here `None` marks a missing value.

~~~text
Training mean: 3.0
Validation after filling: [100, 3.0]
~~~

1. Fit on training. Ignore `None` and average the observed values, giving `(2 + 4) / 2 = 3`.
2. Store that statistic. When transforming validation, retain observed `100` and put the stored `3.0` at the missing position.
3. Reuse the same statistic when all validation observations are missing. Validation estimates its own mean of `100` only if the fitting step is accidentally run there, which uses held-out information and changes preprocessing between splits.

An all-missing or empty training sequence raises `ValueError`. Neither has an observed value from which a mean can be computed.

The regression test runs the same example script in a fresh Python process and asserts its exact output. Run the checks from the repository root.

~~~sh
python3 -m unittest discover -s lessons/4-ComputerVision/08-TransferLearning/applied-labs/r38-t007 -p "test_*.py"
~~~
