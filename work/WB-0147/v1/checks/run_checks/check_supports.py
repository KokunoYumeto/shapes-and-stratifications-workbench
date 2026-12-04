"""Compare polar lattices built from adjacency matrices, using Python's standard library."""
from itertools import combinations
import json

def orders(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        le = {(i,i) for i in range(n)}
        le.update(pair for k,pair in enumerate(pairs) if mask & (1 << k))
        if all((a,d) in le for a,b in le for c,d in le if b == c):
            yield le

def matrix(vertices, orth):
    return [sum(1 << j for j,y in enumerate(vertices) if orth(x,y)) for x in vertices]

def polar(mask, rows):
    common = (1 << len(rows)) - 1
    for i,row in enumerate(rows):
        if mask & (1 << i):
            common &= row
    return common

def closed_sets(rows):
    # Every polar is an intersection of (zero or more) vertex neighbourhoods.
    current = {(1 << len(rows)) - 1}
    for row in rows:
        current |= {x & row for x in current}
    return current

def conditional(n, le):
    def has_joins(order):
        for a,b in combinations(range(n),2):
            upper = [v for v in range(n) if (a,v) in order and (b,v) in order]
            if upper and not any(all((u,v) in order for v in upper) for u in upper):
                return False
        return True
    return has_joins(le) and has_joins({(b,a) for a,b in le})

def relations(n, le):
    pieces = [(i,i) for i in range(n)] + sorted((i,j) for i,j in le if i<j)
    def orth(s,t):
        return s!=t and ((s[1],t[0]) in le or (t[1],s[0]) in le)
    rows = matrix(pieces,orth)
    return pieces,rows

def split(n, le):
    return {(a,b) for a in range(2*n) for b in range(2*n)
            if (a//2,b//2) in le and (a//2 != b//2 or a%2 <= b%2)}

def inspect(n,le):
    pieces,rows=relations(n,le)
    closed=closed_sets(rows)
    polars={x:polar(x,rows) for x in closed}
    om=all(y & polars[x] for x in closed for y in closed if x!=y and not x & ~y)
    bo=all(not x & ~polars[y] for x in closed for y in closed if not x & y)
    active={v for a,b in le if a!=b for v in (a,b)}
    assert om==conditional(n,le)
    assert bo==all((a,b) in le or (b,a) in le for a,b in combinations(active,2))
    spl=split(n,le)
    quot=sorted((a,b) for a,b in spl if a!=b)
    qrows=matrix(quot,lambda s,t:(s[1],t[0]) in spl or (t[1],s[0]) in spl)
    qclosed=closed_sets(qrows)
    img=[quot.index((2*a,2*a+1) if a==b else (2*a+1,2*b)) for a,b in pieces]
    def trace(x):
        return sum(1<<i for i,j in enumerate(img) if x & (1<<j))
    assert len(qclosed)==len(closed) and {trace(q) for q in qclosed}==closed
    assert all(trace(polar(q,qrows))==polars[trace(q)] for q in qclosed)
    # On bounded P test the explicit even-chain block images against the closure system.
    if n and all((0,v) in le and (v,n-1) in le for v in range(n)):
        images=set()
        for length in range(0,2*n+1,2):
            for chain in combinations(range(2*n),length):
                if any((a,b) not in spl for a,b in zip(chain,chain[1:])):
                    continue
                blocks=list(zip(chain[::2],chain[1::2]))
                z=sum(1<<i for i,(a,b) in enumerate(quot)
                      if any((u,a) in spl and (b,v) in spl for u,v in blocks))
                assert z in qclosed
                images.add(z)
        assert all(any(x & (1<<i) and not x & ~q for x in images)
                   for q in qclosed for i in range(len(quot)) if q & (1<<i))
    return om,bo,len(closed)

def eight_stratum_figure():
    vertices = 'abXpewhg'
    primitive_edges = {frozenset(pair) for pair in
                       ('ab','ap','bp','ae','bw','pw','eh','hg','gw','Xa','Xb','Xw')}
    principal = {x: {x} for x in vertices}
    principal['X'] = {'a', 'b', 'X'}

    def disjoint_figures(x, y):
        left, right = principal[x], principal[y]
        return left.isdisjoint(right) and all(
            frozenset((u, v)) in primitive_edges for u in left for v in right
        )

    rows = matrix(vertices, disjoint_figures)
    def mask(values):
        return sum(1 << vertices.index(x) for x in set(values))
    def closure(value):
        return polar(polar(value, rows), rows)

    assert rows[vertices.index('X')] == 0
    open_parts = {
        x: closure(mask(principal[x])) & polar(mask(principal[x] - {x}), rows)
        for x in vertices
    }
    assert all(open_parts[x] == mask('p' if x == 'X' else x) for x in vertices)
    def support(figure_indices):
        value = 0
        for x in figure_indices:
            value |= open_parts[x]
        return closure(value)

    assert support('abX') & polar(support('a'), rows) == mask('bpe')
    assert support('bX') == mask('bp')
    assert support('aX') == mask('apw') and support('ab') == mask('abw')
    assert support('aX') & support('ab') == mask('aw')
    assert support('a') == mask('a')
    return {'closed_sets': len(closed_sets(rows)), 'relative_complement_fails': True,
            'nonempty_meet_fails': True}

def main():
    totals={}
    for n in range(5):
        results=[inspect(n,le) for le in orders(n)]
        totals[n]={"orders":len(results),"orthomodular":sum(x[0] for x in results),
                   "boolean":sum(x[1] for x in results)}
    crown={(i,i) for i in range(4)}|{(0,2),(0,3),(1,2),(1,3)}
    assert inspect(4,crown)==(False,False,20)
    def grid_test(with_origin):
        points=[(a,b) for a in (-1,0,1) for b in (-1,0,1)
                if with_origin or (a,b)!=(0,0)]
        def le(a,b):
            return a[0]<=b[0] and a[1]<=b[1]
        qs=[(x,y) for x in points for y in points if x!=y and le(x,y)]
        rows=matrix(qs,lambda s,t:le(s[1],t[0]) or le(t[1],s[0]))
        closed=closed_sets(rows)
        polars={x:polar(x,rows) for x in closed}
        return {"closed_sets":len(closed),"orthomodular":
                all(y & polars[x] for x in closed for y in closed if x!=y and not x & ~y)}
    grid,deleted=grid_test(True),grid_test(False)
    assert grid['orthomodular'] and not deleted['orthomodular']
    print(json.dumps({"counts":totals,"eight_stratum_figure":eight_stratum_figure(),"grid":grid,"finite_punctured_grid":deleted,"crown_supports":20,"false_universal_orthomodularity_rejected":True},sort_keys=True,indent=2))
if __name__=="__main__":
    main()
