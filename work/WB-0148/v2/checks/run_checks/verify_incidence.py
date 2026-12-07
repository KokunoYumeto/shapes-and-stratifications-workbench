"""Test truncation obstructions and the normal restriction from the definitions."""
from itertools import combinations, permutations

def rank_mod_two(columns):
    pivots = {}
    for v in columns:
        while v:
            pivot = v.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = v
                break
            v ^= pivots[pivot]
    return len(pivots)

def betti(vertices, maximum_cardinality):
    faces = [list(combinations(range(vertices), d)) if d <= maximum_cardinality else []
             for d in range(1, vertices+2)]
    boundary_ranks = [0]
    for level in range(1, len(faces)):
        rows = {simplex:i for i,simplex in enumerate(faces[level-1])}
        columns = [sum(1<<rows[face] for face in combinations(simplex, len(simplex)-1))
                   for simplex in faces[level]]
        boundary_ranks.append(rank_mod_two(columns))
    return [len(faces[i])-boundary_ranks[i]-boundary_ranks[i+1] for i in range(vertices)]

def isomorphic_arrows(f, g):
    # Natural isomorphism of two functors from the ordered pair 0<1.
    for source in permutations(range(len(f))):
        for target in permutations(range(2)):
            if all(target[f[i]] == g[source[i]] for i in range(len(f))):
                return True
    return False

if __name__ == '__main__':
    for n in range(5):
        v = n+3
        print('n', n, 'full', betti(v,v), 'omitted', betti(v,v-1))
    print('normal constant / identity:', isomorphic_arrows((0,0),(0,1)))
    print('normal constant zero / constant one:', isomorphic_arrows((0,0),(1,1)))
