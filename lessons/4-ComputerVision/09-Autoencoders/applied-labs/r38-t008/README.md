# Validate and normalize an image batch

An autoencoder takes an image as input and tries to reconstruct it. This local lab checks a preprocessing step for synthetic grayscale images. It covers shape and pixel range before an image would be passed into the network. It does not train an autoencoder or measure reconstruction quality.

From the repository root, run with Python 3 and its standard library.

~~~sh
python3 lessons/4-ComputerVision/09-Autoencoders/applied-labs/r38-t008/example.py
~~~

The first input is `[[[0, None], [128, 64]]]`. The next input provides pixel `255` in that position, giving `[[[0, 255], [128, 64]]]`.

~~~text
Rejected: pixel at (0, 0, 1) must be a number in 0..255, got None
Recovered shape: (1, 2, 2)
Normalized batch: [[[0.0, 1.0], [0.5019607843137255, 0.25098039215686274]]]
~~~

The batch has shape `(N, H, W)` for image count, rows per image, and pixels per row. Each dimension must be nonempty and all images and rows must agree on their dimensions. The error locates a missing pixel at image 0, row 0, column 1 using zero-based indexes. A caller must supply a valid value before retrying. Negative pixels, pixels above `255`, and missing or nonnumeric pixels raise `ValueError`.

Every valid integer or float pixel is divided by `255`. This keeps its position and maps the endpoints `0` and `255` to `0.0` and `1.0`. The function builds a fresh output and never edits its input. The rejected batch therefore leaves no state for the next valid call to clean up.

Run the checks from the repository root.

~~~sh
python3 -m unittest discover -s lessons/4-ComputerVision/09-Autoencoders/applied-labs/r38-t008 -p "test_*.py"
~~~
