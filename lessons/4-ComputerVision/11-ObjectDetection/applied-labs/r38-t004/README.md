# Trace bounding-box intersection over union

The Object Detection lesson uses IoU to quantify localization overlap. This lab computes and traces IoU for synthetic rectangles supplied as coordinates. It covers pairwise geometry. Model inference, class matching, and Average Precision are outside the scope.

From the repository root, run with Python 3 and its standard library.

```sh
python3 lessons/4-ComputerVision/11-ObjectDetection/applied-labs/r38-t004/example.py
```

Each box uses `[x_min, y_min, x_max, y_max]` with finite coordinates. Width and height are coordinate differences, with no extra pixel added. A minimum greater than its corresponding maximum raises `ValueError`. Equal endpoints are valid and give zero extent along that axis.

The fixed inputs are `[0, 0, 2, 2]` and `[1, 1, 3, 3]`.

```text
Box A size=(2, 2), area=4
Box B size=(2, 2), area=4
Overlap bounds=(1, 1, 2, 2), size=(1, 1)
Intersection=1, union=7
IoU=0.14285714285714285
```

1. Subtract the minimum coordinates from the maxima to get both box sizes, then multiply each width by its height for its area.
2. The candidate overlap bounds use the larger minimum and smaller maximum on each axis. Clamp each overlap extent to zero if the bounds cross. Edge contact naturally gives a zero extent.
3. Multiply the overlap width and height for the intersection area. Compute the union as the sum of both box areas minus the intersection, because that area is counted twice in the sum.
4. Divide the intersection by the union to get `1 / 7`. For a zero-area union, this lab returns `0.0`.

The tests check that `union + intersection = area_a + area_b` and, for a positive union, that `IoU * union` equals the intersection within floating-point tolerance. Swapping the boxes preserves IoU. Identical positive-area boxes give `1.0`. Disjoint and edge-touching boxes give `0.0`.

Run the checks from the repository root.

```sh
python3 -m unittest discover -s lessons/4-ComputerVision/11-ObjectDetection/applied-labs/r38-t004 -p "test_*.py"
```
