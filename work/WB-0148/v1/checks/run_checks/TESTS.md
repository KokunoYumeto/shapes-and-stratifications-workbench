# Finite checks for the tube paper

Both programs use only the Python 3 standard library. On 3 December 2026 each was copied by itself into a new, otherwise empty temporary directory, run there with python3, and its stdout compared byte-for-byte with the supplied .out file. Both returned exit status zero. No input datasets or certificates from outside the delivery are required.

```sh
python3 verify_incidence.py
python3 verify_graphs.py
```

The incidence output gives Betti numbers over F₂ in ascending degree for a simplex and its boundary, then the two normal-arrow isomorphism tests. The graph output gives g, m, number of graph classes, number of unordered distinct pairs with no common refinement, with a greatest common refinement, and with common refinements but no greatest one. See the two .out files for all values. The small cases in the proof are checked by their contraction table as well.
