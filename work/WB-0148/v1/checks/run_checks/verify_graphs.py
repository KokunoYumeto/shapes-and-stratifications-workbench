"""Enumerate connected stable labelled graphs and test all conditional meets."""
from itertools import combinations_with_replacement, permutations, product

def canonical(weights, legs, edges):
    """Lexicographically least representation among all vertex relabellings."""
    options = []
    for renaming in permutations(range(len(weights))):
        new_weights = [0] * len(weights)
        for old, new in enumerate(renaming):
            new_weights[new] = weights[old]
        new_edges = tuple(sorted(tuple(sorted((renaming[i], renaming[j]))) for i,j in edges))
        options.append((tuple(new_weights), tuple(renaming[i] for i in legs), new_edges))
    return min(options)

def connected(v, edges):
    seen = {0}
    for step in range(v - 1):
        for i, j in edges:
            if i in seen or j in seen:
                seen.update((i, j))
    return len(seen) == v

def all_graphs(g, n):
    graphs = set()
    for v in range(1, 2 * g - 1 + n):
        pairs = list(combinations_with_replacement(range(v), 2))
        for weights in product(range(g + 1), repeat=v):
            count = g - sum(weights) + v - 1
            if sum(weights) > g:
                continue
            for edges in combinations_with_replacement(pairs, count):
                if not connected(v, edges):
                    continue
                degrees = [sum(e.count(i) for e in edges) for i in range(v)]
                for legs in product(range(v), repeat=n):
                    if all(2 * w + degrees[i] + legs.count(i) >= 3 for i,w in enumerate(weights)):
                        graphs.add(canonical(weights, legs, edges))
    return graphs

def contractions(graph):
    weights, legs, edges = graph
    result = set()
    for k, (a,b) in enumerate(edges):
        reduced = edges[:k] + edges[k+1:]
        w = list(weights)
        if a == b:
            w[a] += 1
            result.add(canonical(w, legs, reduced))
        else:
            w[a] += w[b]
            del w[b]
            renumber = [(a if i == b else i - (i > b)) for i in range(len(weights))]
            result.add(canonical(w, [renumber[i] for i in legs],
                                [(renumber[i], renumber[j]) for i,j in reduced]))
    return result

def analyze(g,n):
    ordered = sorted(all_graphs(g,n), key=lambda graph:(len(graph[2]), graph))
    ranks = {value:i for i,value in enumerate(ordered)}
    ancestors = []
    for index, graph in enumerate(ordered):
        closure = {index}
        for coarser in contractions(graph):
            closure |= ancestors[ranks[coarser]]
        ancestors.append(closure)
    counts = [0,0,0]
    for i in range(len(ordered)):
        for j in range(i):
            common = [k for k, row in enumerate(ancestors) if i in row and j in row]
            greatest = [k for k in common if all(k in ancestors[h] for h in common)]
            counts[0 if not common else 1 if greatest else 2] += 1
    return len(ordered), *counts

if __name__ == '__main__':
    cases = [(1,1),(1,2),(1,3),(2,0),(1,4)]
    for case in cases:
        print(*case, *analyze(*case))
