# Compare learning rates for one perceptron update

The lesson uses a weighted sum, a step function, and a weight correction for misclassified examples. This synthetic lab encodes classes as `0` and `1`, includes a bias, and predicts `1` only for a strictly positive score. An exact zero predicts class `0`. The example observes one update and the same sample's score after it. It cannot estimate generalization or accuracy over a dataset.

From the repository root, run with Python 3 and its standard library.

~~~sh
python3 lessons/3-NeuralNetworks/03-Perceptron/applied-labs/r38-t009/example.py
~~~

Every run starts with weights `[0, 0]`, bias `0`, input `[1, 2]`, and target `1`. The learning rates are `0.5`, `1`, and `2`. Each rate starts from the original weights and bias.

~~~text
rate=0.5: prediction 0 -> 1, weights=[0.5, 1.0], bias=0.5, score=3, parameter change=2
rate=1: prediction 0 -> 1, weights=[1, 2], bias=1, score=6, parameter change=4
rate=2: prediction 0 -> 1, weights=[2, 4], bias=2, score=12, parameter change=8
~~~

The initial score is zero. For this missed positive the adjustment `rate * (target - prediction)` equals the rate. At rate 1, the weight correction is `1 * [1, 2]` and the bias correction is 1. The new score is `1 * 1 + 2 * 2 + 1 = 6`. Parameter change is the sum of the absolute changes to both weights and the bias, which is `1 + 2 + 1 = 4`.

All three settings correct the sample. A higher rate places the sample further above the decision threshold at the cost of a larger parameter change. Here doubling the rate doubles both the score and the total change while leaving the final class the same. This is an observation for the fixed input.

Run the checks from the repository root.

~~~sh
python3 -m unittest discover -s lessons/3-NeuralNetworks/03-Perceptron/applied-labs/r38-t009 -p "test_*.py"
~~~
