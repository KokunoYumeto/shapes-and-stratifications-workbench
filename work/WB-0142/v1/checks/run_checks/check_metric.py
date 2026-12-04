"""Exact checks for the three finite calculations in the Lipschitz paper."""
from fractions import Fraction as F
from itertools import product
import json


def distance(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def variation(values):
    return sum(abs(b - a) for a, b in zip(values, values[1:]))


def tent(radius, centre, x):
    return max(F(0), radius * (1 - radius) - distance(centre, x))


def variation_check():
    # All polygonal lines on a common four-point grid, with three ordinates.
    lines = list(product((F(0), F(1, 2), F(1)), repeat=4))
    failures = 0
    constant_zero_fails = 0
    for first, second in product(lines, repeat=2):
        gap = abs(variation(first) - variation(second))
        bound = distance(first, second)
        failures += gap > 2 * 3 * bound
        constant_zero_fails += gap > 0
    assert failures == 0 and constant_zero_fails > 0
    return {'line_pairs': len(lines) ** 2, 'failures': failures,
            'zero_constant_counterexamples': constant_zero_fails}


def sharpness_check():
    samples = []
    for m, j in product((1, 2, 3, 5), (2, 4, 8)):
        r = F(1, 2 ** j)
        after_power = r ** m
        width = after_power * (1 - after_power)
        first, second = (F(1), F(0)), (F(1), width)
        p, q = tuple(r * x for x in first), tuple(r * x for x in second)
        d = distance(p, q)
        defect = tent(after_power, first, first) - tent(after_power, second, first)
        assert d == r * width and defect == width
        # Forward supremum defect / original parameter distance diverges as 1/r.
        assert defect / d == 1 / r
        samples.append({'m': m, 'radius': str(r), 'height': str(width),
                        'parameter_distance': str(d), 'lipschitz_ratio': str(defect / d)})
    return samples


def nested_face_check():
    # For every compatible pair of coordinate faces, exhibit one common point
    # and check the two-step bound on a fixed rational witness grid.
    coordinates = (F(0), F(1, 4), F(1, 2), F(1))
    d = 3
    faces = list(product((None, F(0), F(1)), repeat=d))
    points = {f: list(product(*[coordinates if x is None else (x,) for x in f])) for f in faces}
    tested = 0
    for f, g in product(faces, repeat=2):
        if any(x is not None and y is not None and x != y for x, y in zip(f, g)):
            continue
        for p, q in product(points[f], points[g]):
            z = tuple(x if x is not None else y if y is not None else a
                      for x, y, a in zip(f, g, p))
            assert z in points[f] and z in points[g]
            assert max(distance(p, z), distance(q, z)) <= distance(p, q)
            tested += 1
    return {'ambient_dimension': d, 'face_point_pairs': tested}


if __name__ == '__main__':
    print(json.dumps({'total_variation': variation_check(), 'radial_power': sharpness_check(),
                      'polyhedral_pasting': nested_face_check()}, indent=2))
