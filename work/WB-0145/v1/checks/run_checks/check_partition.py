"""Finite witness for the embedded cusp and the pure surface obstruction.
Run: python check_partition.py   (uses only the Python standard library).
"""
from itertools import combinations

POINTS = frozenset(range(5))
ENDPOINTS = {3: (0, 1), 4: (1, 2)}

def subsets(points):
    for n in range(len(points) + 1):
        for a in combinations(sorted(points), n):
            yield frozenset(a)

def all_partitions(points):
    if not points:
        yield ()
        return
    x = min(points)
    for p in all_partitions(points - {x}):
        yield (frozenset({x}),) + p
        for i, a in enumerate(p):
            yield p[:i] + (a | {x},) + p[i+1:]

def closure(s):
    return s.union(*(ENDPOINTS[e] for e in ENDPOINTS if e in s))

def singular(s, cusp):
    # Interiors of both arcs are regular. A point alone is smooth of dim 0.
    ans = set()
    for v in (0, 1, 2):
        if v not in s:
            continue
        arms = [e for e, ends in ENDPOINTS.items() if e in s and v in ends]
        if len(arms) == 1 or (cusp and v == 1 and len(arms) == 2):
            ans.add(v)
    return frozenset(ans)

def is_admissible(parts, cusp):
    unions = {s for s in subsets(POINTS) if all(a.issubset(s) or a.isdisjoint(s) for a in parts)}
    return all(closure(s) in unions and (closure(s) != s or singular(s, cusp) in unions) for s in unions)

def is_coarser(p, q):
    return all(any(b <= a for a in p) for b in q)

def test(cusp):
    pset = [p for p in all_partitions(POINTS) if is_admissible(p, cusp)]
    least = [p for p in pset if all(is_coarser(p, q) for q in pset)]
    assert len(least) == 1
    assert not is_admissible((POINTS,), cusp)
    result = sorted([sorted(a) for a in least[0]])
    print(('cusp' if cusp else 'interval'), result)
    assert frozenset(least[0]) == frozenset((singular(POINTS,cusp), POINTS-singular(POINTS,cusp)))

def incidence_components(edges):
    parts = [{v} for v in {v for e in edges for v in e}]
    for a,b in edges:
        touched = [p for p in parts if a in p or b in p]
        for p in touched: parts.remove(p)
        parts.append(set.union(*touched))
    return parts

test(False)
test(True)
witness_edges = [('P0','Q0'),('P0','Q1'),('P1','Q1'),('P2','Q1'),('P2','Q2')]
assert len(incidence_components(witness_edges)) == 1
print('components of weak-filtration overlap graph:',len(incidence_components(witness_edges)))
for k in (2,4):
    print('rank of cycle group for',k,'edges on the two link vertices:',k-2+1)
