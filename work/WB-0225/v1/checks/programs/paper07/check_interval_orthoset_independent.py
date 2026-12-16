"""Independent exhaustive check of the interval-orthoset packet.

Written from the definitions supplied by the root agent, before consulting
the proposed proofs. Enumerates every naturally labelled poset through n=5;
each finite poset has a linear extension, so this covers every isomorphism
type in those orders. Run with Python 3; no external packages required.
"""
from itertools import combinations
import json

def posets(n):
    pairs=list(combinations(range(n),2))
    for m in range(1<<len(pairs)):
        le=[1<<i for i in range(n)]
        for k,(i,j) in enumerate(pairs):
            if m>>k&1:le[i]|=1<<j
        if all(not(le[i]>>j&1) or le[j]&~le[i]==0
               for i in range(n) for j in range(n)):
            yield le

def check(le):
    n=len(le);lt=lambda i,j:i!=j and bool(le[i]>>j&1)
    symbols=[(i,i) for i in range(n)]+[(i,j) for i in range(n) for j in range(n) if lt(i,j)]
    def orth(s,t):
        a,b=s;c,d=t
        if a==b and c==d:return lt(a,c) or lt(c,a)
        if a==b:return bool(le[a]>>c&1) or bool(le[d]>>a&1)
        if c==d:return bool(le[c]>>a&1) or bool(le[b]>>c&1)
        return bool(le[b]>>c&1) or bool(le[d]>>a&1)
    neighbors=[sum(1<<j for j,t in enumerate(symbols) if orth(s,t)) for s in symbols]
    full=(1<<len(symbols))-1
    def polar(a):
        r=full
        while a:
            b=a&-a;a-=b;r &= neighbors[b.bit_length()-1]
        return r
    closed={full}
    for v in neighbors:closed|={x&v for x in closed}
    polars={x:polar(x) for x in closed}
    witness=None
    for a in closed:
        for b in closed:
            if a!=b and a&~b==0 and b&polars[a]==0:
                witness=(a,b);break
        if witness:break
    om=witness is None
    conditional=True
    for a,b in combinations(range(n),2):
        upper=[c for c in range(n) if le[a]>>c&1 and le[b]>>c&1]
        lower=[c for c in range(n) if le[c]>>a&1 and le[c]>>b&1]
        if upper and not any(all(le[c]>>d&1 for d in upper) for c in upper):conditional=False
        if lower and not any(all(le[d]>>c&1 for d in lower) for c in lower):conditional=False
    assert om==conditional,(le,om,conditional,witness)
    core=[i for i in range(n) if any(lt(i,j) or lt(j,i) for j in range(n))]
    core_chain=all(lt(i,j) or lt(j,i) for i,j in combinations(core,2))
    atoms=[a for a in closed if a and not any(b and b!=a and b&~a==0 for b in closed)]
    boolean=all(a&~polars[b]==0 for a,b in combinations(atoms,2))
    assert boolean==core_chain,(le,boolean,core_chain)
    return len(closed),om,boolean

report=[]
for n in range(6):
    count=oms=booleans=maxclosed=0
    for le in posets(n):
        size,om,boolean=check(le)
        count+=1;oms+=om;booleans+=boolean;maxclosed=max(maxclosed,size)
    report.append(dict(order=n,naturally_labelled_posets=count,
                       orthomodular=oms,boolean=booleans,max_closed_sets=maxclosed))
print(json.dumps({'all_checks':True,'results':report,
 'limits':'Exhaustive finite checks through order five; not a proof for arbitrary finite posets.'},indent=2))
