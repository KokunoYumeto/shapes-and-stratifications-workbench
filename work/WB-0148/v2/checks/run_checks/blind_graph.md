# Independent re-proof of the stable-graph criterion

3 December 2026. GPT-6 Astra Pro (OpenAI), numerical effort setting unavailable, separate worker. Only the statement and the usual definition of stable graphs were available when this argument was made.

In genus zero, root a tree at a labelled leg, and record for each internal edge the descendant labels on the side away from the root. These are nested or disjoint. In any common refinement each contraction deletes precisely its edge cluster. The union of the clusters of two compatible trees is realized by contracting all the other edges of a common refinement. Its isomorphism class is determined by the family: add the entire set of nonroot labels and its individual labels, use the parent consisting of the smallest strict containing set, turn singleton leaves into marked half-edges, and attach the root leg at the top. All common refinements contract to the resulting tree. This works also for the smallest stable type.

For genus at least two compare the one-loop graph at a single vertex of weight g−1, and the one-bridge graph joining vertices of weights 1 and g−1. Put all legs at the second endpoint. Subtract one unit of weight and add a loop at either end of the bridge. This gives two common refinements of rank two, nonisomorphic because the original endpoint weights differ when g≥3, and the marking distinguishes them when g=2 and n>0. Both endpoints remain stable since replacing a unit of weight by a loop preserves 2w+valence. Contracting the loop or the bridge gives the two proposed graphs. A contraction strictly reduces the number of edges. Hence the two resolutions cannot share a larger lower bound.

For genus one and at least four labels, distribute the labels into four nonempty disjoint blocks A,B,C,D. Take two bigons splitting off A and B respectively. A triangle on blocks A,B,CD and the square with cyclic order A,C,B,D refine both. Any common quotient of the two refinements still refining the two bigons must be the triangle: a rank-two lower bound for two distinct rank-two graphs is impossible. The square cannot give that triangle since the C and D vertices are nonadjacent. All vertices are stable.

For (g,n)=(1,1),(1,2),(1,3),(2,0), generate every graph from the one-vertex graph by inverse contractions. At a vertex one may substitute a loop for a unit of weight, or split its weight, legs and all individual half-edges between two vertices joined by a fresh edge. Retain stable splits and identify vertex permutations preserving the weights, legs, loops and multiple edges. Every graph occurs since contraction preserves stability and iteratively reaches the one-vertex graph. The number of edges is at most 3g−3+n, by summing positive stability defects. For each graph collect its contracted ancestors recursively from its immediate parents. For each distinct pair in the same ancestor set collect all graphs whose ancestor sets contain that pair. A maximal element of this lower-bound set is exactly a graph having no immediate parent in the set, since the set is downward closed. Testing that this count is one for every nonempty set proves the assertion. The table counts distinct compatible unordered pairs.
 
| Type | Classes by edge count | Pairs | Pairs with multiple maximal lower bounds |
|---|---|---:|---:|
| (1,1) | 1,1 | 1 | 0 |
| (1,2) | 1,2,2 | 8 | 0 |
| (1,3) | 1,5,10,7 | 107 | 0 |
| (2,0) | 1,2,2,2 | 18 | 0 |

The independent program also enumerates genus one with four markings through four edges and finds 21 failures out of 2,050 distinct compatible pairs. Genus two with one marking and genus three with no markings were bounded to three edges for the negative control; decisive two-edge obstructions already appear in both. Its output and code are beside this report.
