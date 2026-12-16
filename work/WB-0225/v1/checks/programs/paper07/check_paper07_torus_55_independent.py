"""Fresh finite certificate for a torus face poset with a formal top cell.

Written from the periodic 3 by 3 grid construction before opening the
target's C06 proof or certificate. This checks one specified finite object.
It does not prove a universal regular-CW characterization.
"""
from collections import defaultdict
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
import json
import sympy as sp


def vertex(i, j):
    return 3 * (i % 3) + (j % 3)


triangles = []
for i in range(3):
    for j in range(3):
        a, b = vertex(i, j), vertex(i + 1, j)
        c, d = vertex(i + 1, j + 1), vertex(i, j + 1)
        triangles.extend([(a, b, c), (a, c, d)])
assert len({frozenset(t) for t in triangles}) == 18
edges = sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)})
assert len(edges) == 27
edge_index = {e: i for i, e in enumerate(edges)}
d1 = sp.zeros(9, len(edges))
for j, (a, b) in enumerate(edges):
    d1[a, j], d1[b, j] = -1, 1
d2 = sp.zeros(len(edges), len(triangles))
for j, (a, b, c) in enumerate(triangles):
    for u, v in [(a, b), (b, c), (c, a)]:
        d2[edge_index[tuple(sorted((u, v)))], j] += 1 if u < v else -1
assert d1 * d2 == sp.zeros(9, 18)
assert d2 * sp.ones(18, 1) == sp.zeros(27, 1)
assert all(sum(d2[i, j] != 0 for j in range(18)) == 2 for i in range(27))

vertices = [frozenset([v]) for v in range(9)]
face_edges = [frozenset(e) for e in edges]
face_triangles = [frozenset(t) for t in triangles]
faces = vertices + face_edges + face_triangles
top = 'omega'
cells = faces + [top]


def less(a, b):
    if a == top:
        return False
    return b == top or a < b


def component_count(points):
    remaining = set(points)
    count = 0
    while remaining:
        count += 1
        seed = remaining.pop()
        queue = [seed]
        while queue:
            p = queue.pop()
            adjacent = {q for q in remaining if less(p, q) or less(q, p)}
            remaining.difference_update(adjacent)
            queue.extend(adjacent)
    return count


links = []
for c in cells:
    points = [d for d in cells if less(c, d) or less(d, c)]
    count = component_count(points)
    assert count == 1
    links.append({'cell': c if c == top else sorted(c),
                  'vertices_in_order_complex_link': len(points),
                  'components': count})
for c in face_triangles + [top]:
    assert component_count([d for d in cells if less(d, c)]) == 1

rank1, rank2 = d1.rank(), d2.rank()
assert (rank1, rank2) == (8, 17)
betti = [9-rank1, 27-rank1-rank2, 18-rank2]
assert betti == [1, 2, 1]
report = {
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'One independently specified finite construction; no inherited certificate read.',
    'construction': '3x3 periodic square grid, each square split along its increasing diagonal; formal top cell added.',
    'counts_by_dimension': [9, 27, 18, 1],
    'total_unoriented_cells': len(cells),
    'oriented_triangles': triangles,
    'boundary_matrix_ranks_over_Q': [rank1, rank2],
    'torus_betti_numbers_over_Q': betti,
    'each_edge_has_two_oppositely_signed_triangles': True,
    'signed_diamond_equations': True,
    'boundaries_of_cells_in_dimensions_at_least_two_connected': True,
    'all_order_complex_vertex_links_connected': True,
    'link_checks': links,
}
out = Path(__file__).resolve().parents[1] / 'notes' / 'paper07_torus_55_independent.json'
out.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k: v for k, v in report.items() if k not in ['link_checks', 'oriented_triangles']}, indent=2))
