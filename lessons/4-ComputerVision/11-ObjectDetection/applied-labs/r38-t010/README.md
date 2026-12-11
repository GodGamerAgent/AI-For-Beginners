# Check three bounding-box overlap scenarios

The lesson uses intersection over union (IoU) to assess how precisely two bounding boxes line up. This exercise uses only synthetic coordinates and compares one pair at a time. It does not run an object detector, match classes, or compute average precision.

Boxes use `[x_min, y_min, x_max, y_max]` with finite coordinates. Areas are continuous, so edge lengths are coordinate differences. A minimum greater than its maximum raises `ValueError`, and equal endpoints give zero extent.

From the repository root, run with Python 3 and its standard library.

~~~sh
python3 lessons/4-ComputerVision/11-ObjectDetection/applied-labs/r38-t010/example.py
~~~

The fixture is `[0, 0, 2, 2]` and `[1, 1, 3, 3]`.

~~~text
IoU: 0.14285714285714285
~~~

## Applied questions and checked answers

1. **Predict an output.** What IoU do those two boxes give? The overlapping square is `[1, 1, 2, 2]` with area 1. The union is `4 + 4 - 1 = 7`. IoU is `1/7`. Check with `test_predict_output_for_partial_overlap`.
2. **Diagnose a failure.** Why does `[2, 0, 0, 2]` fail when compared with `[0, 0, 2, 2]`? Its horizontal endpoints are reversed. The validator raises `ValueError`. Supplying the intended `[0, 0, 2, 2]` gives a match with IoU `1.0`. Check with `test_diagnose_inverted_box_and_fix_coordinate_order`.
3. **Choose a boundary policy.** Should a line-shaped box such as `[1, 0, 1, 2]` be accepted? This lab accepts equal endpoints as zero area because the extent is well defined. The line has no area overlap with `[0, 0, 2, 2]` and gives `0.0`. Comparing two such lines gives zero union, for which the lab also returns `0.0` by policy. Check both cases with `test_choose_zero_area_boundary_policy`.

Run all the scenario checks from the repository root. Identical positive-area boxes, disjoint boxes, and edge contact are also covered.

~~~sh
python3 -m unittest discover -s lessons/4-ComputerVision/11-ObjectDetection/applied-labs/r38-t010 -p "test_*.py"
~~~
