from itertools import combinations, combinations_with_replacement, permutations, product
from collections import defaultdict
import sys

def canon(w,l,e):
    m=len(w)
    choices=[]
    for p in permutations(range(m)):
        wp=tuple(w[p.index(i)] for i in range(m))
        lp=tuple(l[p.index(i)] for i in range(m))
        ep=tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in e))
        choices.append((wp,lp,ep))
    return min(choices)

def expansions(A):
    W,L,E=A; m=len(W)
    for v in range(m):
        w=list(W)
        if w[v]:
            w[v]-=1
            yield canon(w,L,E+((v,v),))
        lbits=[k for k in range(max(L).bit_length()) if L[v]>>k&1]
        h=[(i,t) for i,e in enumerate(E) for t,j in enumerate(e) if j==v]
        for ww in range(W[v]+1):
          for bits in range(2**(len(lbits)+len(h))):
            ww2=W[v]-ww; c=bits.bit_count()
            if 2*ww+c+1<=2 or 2*ww2+len(h)+len(lbits)-c+1<=2:continue
            w=list(W)+[ww];w[v]=ww2
            s=sum((1<<k) for i,k in enumerate(lbits) if bits>>i&1)
            l=list(L)+[s];l[v]^=s
            e=[list(pair) for pair in E]
            for i,(k,t) in enumerate(h,len(lbits)):
                if bits>>i&1:e[k][t]=m
            yield canon(w,l,e+[[m,v]])

def gen(g,n,limit=None):
    A=((g,),((1<<n)-1,),()); nxt={A}; desc={A:{A}}; parents=defaultdict(set)
    layers=[]
    for k in range(1, (3*g-3+n if limit is None else limit)+2):
      layers.append(len(nxt))
      if limit is not None and k>limit:break
      nx=set()
      for a in nxt:
        for b in set(expansions(a)):
            nx.add(b);parents[b].add(a)
            desc.setdefault(b,{b}).update(desc[a])
      nxt=nx
    return layers,desc,parents

def test(g,n):
    lim=3 if (g,n) in [(2,1),(3,0)] else None
    lay,de,pa=gen(g,n,lim)
    print((g,n),lay)
    ds=defaultdict(set)
    for x,s in de.items():
       for a,b in combinations(sorted(s),2):ds[a,b].add(x)
    bad=[]
    for (a,b),low in ds.items():
       maximals={x for x in low if not (pa[x]&low)}
       if len(maximals)>1:bad.append((a,b,maximals))
    print('compatible distinct pairs',len(ds),'failures',len(bad))
    if bad:
      def score(triple):
        a,b,ls=triple
        return max(len(x[2]) for x in ls),sum(len(x[0]) for x in [a,b,*ls]),a,b
      for a,b,ls in sorted(bad,key=score)[:5]:
         print('  A B',a,b,'refinements',sorted(ls))
if __name__=='__main__':
    for g,n in [(1,1),(1,2),(1,3),(2,0),(1,4),(2,1),(3,0)]:test(g,n)
