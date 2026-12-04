"""Test quotient homology on spherical controls with exact mod-two chains."""
from itertools import combinations

def faces(simplex):
    return {a for k in range(1,len(simplex)+1) for a in combinations(sorted(simplex), k)}

def rank(vectors):
    pivots = {}
    for col in vectors:
        while col:
            top = col.bit_length() - 1
            if top in pivots:
                col ^= pivots[top]
            else:
                pivots[top] = col
                break
    return len(pivots)

def relative_betti(K,W,n):
    chains = [sorted(c for c in K-W if len(c)==k+1) for k in range(n+1)]
    ranks=[0]
    for k in range(1,n+1):
        idx={s:i for i,s in enumerate(chains[k-1])}
        columns=[]
        for c in chains[k]:
            columns.append(sum(1<<idx[d] for d in combinations(c,k) if d in idx))
        ranks.append(rank(columns))
    ranks.append(0)
    return [len(chains[i])-ranks[i]-ranks[i+1] for i in range(n+1)]

for n in (2,3,4,5):
    # Equator is the boundary of an n-simplex. Suspending gives an n-sphere.
    equator=faces(tuple(range(n+1))) - {tuple(range(n+1))}
    K=set(equator)
    for pole in (-2,-1):
        K.add((pole,))
        K.update((pole,)+c for c in equator)
    hemisphere={c for c in K if -2 not in c}
    good=relative_betti(K,hemisphere,n)
    bad=relative_betti(K,equator,n)
    assert good==[0]*n+[1] and bad==[0]*n+[2]
    print(f'n={n}: top quotient Betti number, disk {good[-1]}, equator {bad[-1]}')
