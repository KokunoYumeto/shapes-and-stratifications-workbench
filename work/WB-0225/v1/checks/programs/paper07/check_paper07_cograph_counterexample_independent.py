"""Fresh finite search from poset and polar definitions; no source certificate read."""
from itertools import combinations,product
import json

def polar(mask,neighbors,n):
 out=(1<<n)-1
 for i in range(n):
  if mask>>i&1:out &= neighbors[i]
 return out

def support_lattice(neighbors,n):
 return [a for a in range(1<<n) if polar(polar(a,neighbors,n),neighbors,n)==a]

def boolean(neighbors,n,closed):
 cl=lambda a:polar(polar(a,neighbors,n),neighbors,n)
 return all((a & cl(b|c)) == cl((a&b)|(a&c)) for a,b,c in product(closed,repeat=3))

def induced_p4(neighbors,n):
 for ss in combinations(range(n),4):
  degrees=[sum(bool(neighbors[x]>>y&1) for y in ss) for x in ss]
  if sorted(degrees)==[1,1,2,2]:return list(ss)
 return None

n=5;pairs=list(combinations(range(n),2));witness=None
for mask in range(1<<len(pairs)):
 rel={(a,b) for k,(a,b) in enumerate(pairs) if mask>>k&1}
 if any((a,c) not in rel for a,b in rel for bb,c in rel if b==bb):continue
 neighbors=[sum(1<<j for j in range(n) if (i,j) in rel or (j,i) in rel) for i in range(n)]
 p4=induced_p4(neighbors,n)
 if p4 is None:continue
 closed=support_lattice(neighbors,n)
 if boolean(neighbors,n,closed):
  witness={'n':n,'strict_relations':sorted(rel),'neighborhoods':neighbors,'closed_subsets':closed,'induced_p4_vertices':p4,'verification':'all subset polars, closure and all distributivity triples checked'};break
if witness is None:raise AssertionError('no witness')
print(json.dumps(witness,indent=2))
