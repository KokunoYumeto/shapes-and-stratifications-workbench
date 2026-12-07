"""Finite height-two lattices, their join maps, and disjunctive products."""
from itertools import product
from math import comb, factorial
import json


def join(x, y, top):
    if x == 0 or x == y:
        return y
    if y == 0:
        return x
    return top


def lower_value(x, y, top):
    return x == 0 or x == y or y == top


def join_map_check(n, m):
    top = m + 1
    maps = set()
    for values in product(range(top + 1), repeat=n):
        pairwise_joins = {join(values[i], values[j], top) for i in range(n) for j in range(i)}
        if len(pairwise_joins) == 1:
            maps.add(values)
    bottom, greatest = (0,) * n, (top,) * n
    def below(f, g):
        return all(lower_value(x, y, top) for x, y in zip(f, g))
    atoms = sum(all(g == bottom or g == f or not below(g, f) for g in maps) for f in maps if f != bottom)
    coatoms = sum(all(g == greatest or g == f or not below(f, g) for g in maps) for f in maps if f != greatest)
    assert atoms == n * m + factorial(max(n, m)) // factorial(abs(n - m))
    assert coatoms == n * m
    count = 1 + m * (n + 1) + n + sum(comb(n, k) * factorial(m) // factorial(m-k) for k in range(min(n, m)+1))
    assert len(maps) == count
    return {'n': n, 'm': m, 'maps': len(maps), 'atoms': atoms, 'coatoms': coatoms}


def order_product(n=4, m=4):
    full = (1 << (n * m)) - 1
    rows = [sum(1 << (i * m + j) for j in range(m)) for i in range(n)]
    cols = [sum(1 << (i * m + j) for i in range(n)) for j in range(m)]
    closed = {full}
    for row, col in product(rows, cols):
        cross = row | col
        closed |= {test & cross for test in closed}
    assert len(closed) == 2 + n + m + 2 * n * m + 2 * comb(n, 2) * comb(m, 2)
    biclosed = {a for a in range(full + 1) if all((a & s) == s or (a & s).bit_count() <= 1 for s in rows+cols)}
    assert len(biclosed) == 234 and closed < biclosed
    diag = sum(1 << (i * m+i) for i in range(3))
    assert diag in biclosed and diag not in closed
    return {'n': n, 'm': m, 'or_closed': len(closed), 'closed_fibres': len(biclosed),
            'three_diagonal_points_in_biclosed_only': True}


if __name__ == '__main__':
    print(json.dumps({'join_maps': [join_map_check(n, m) for n, m in [(3, 3), (4, 4), (3, 5), (5, 3)]],
                      'product': order_product()}, indent=2))
