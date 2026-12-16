"""Fresh eight-symbol interval-orthoset computation from the relation formulas."""
from itertools import combinations
import json
L=range(4);less={(0,2),(0,3),(1,2),(1,3)}
le=lambda x,y:x==y or (x,y) in less
E=[('P',x) for x in L]+[('I',x,y) for x,y in sorted(less)]
def orth(x,y):
 if x[0]==y[0]=='P':return (x[1],y[1]) in less or (y[1],x[1]) in less
 if x[0]=='I' and y[0]=='P':return orth(y,x)
 if x[0]=='P':return le(x[1],y[1]) or le(y[2],x[1])
 return le(x[2],y[1]) or le(y[2],x[1])
n=len(E);N=[sum(1<<j for j,y in enumerate(E) if orth(x,y)) for x in E]
def polar(a):
 t=(1<<n)-1
 for i in range(n):
  if a>>i&1:t &= N[i]
 return t
cl=lambda a:polar(polar(a))
closed=[a for a in range(1<<n) if cl(a)==a]
cliques=[a for a in range(1<<n) if all(orth(E[i],E[j]) for i,j in combinations(range(n),2) if a>>i&1 and a>>j&1)]
maximal=[a for a in cliques if all(not(a!=b and a&b==a) for b in cliques)]
normal=all((a & ~(N[i]|N[j]))!=0 or orth(E[i],E[j]) for a in maximal for i,j in combinations(range(n),2))
supp=all((cl(a)&polar(b))==cl(a&~b) for a in cliques for b in range(1<<n) if b&a==b)
A=1<<2;C=(1<<2)|(1<<3)
assert len(closed)==20 and normal and supp and cl(A)==A and cl(C)==C and (C&polar(A))==0
print(json.dumps({'symbols':E,'neighborhoods':N,'closed_subsets':closed,'maximal_cliques':maximal,'normal':normal,'all_clique_support_identities':supp,'orthomodular_failure':{'A':A,'C':C,'C_meet_A_perp':C&polar(A),'A_join_difference':cl(A|(C&polar(A)))}},indent=2))
