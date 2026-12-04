"""Exact finite controls for attachments, marked paths, and the radial rank map."""
from fractions import Fraction as F
from itertools import permutations, product
import json


def combinations(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in combinations(total-first, length-1):
            yield (first,) + tail


def height_test():
    # A tetrahedron with a zero edge and two unequal positive vertex heights.
    heights = (0, 0, 3, 5)
    epsilon = F(1, 2)
    count = 0
    for raw in combinations(18, 4):
        x = tuple(F(t,18) for t in raw)
        h = sum(w * a for w, a in zip(x, heights))
        if not 0 < h <= 2*epsilon:
            continue
        w = sum(x[:2])
        y = (x[0]/w, x[1]/w, 0, 0)
        b = tuple(yi + epsilon/h*(xi-yi) for xi,yi in zip(x,y))
        assert min(b)>=0 and sum(b)==1
        assert sum(w*a for w,a in zip(b,heights))==epsilon
        assert tuple(yi+h/epsilon*(bi-yi) for bi,yi in zip(b,y))==x
        # When a zero or positive coordinate is absent it stays absent.
        assert all(bi==0 for bi,xi in zip(b,x) if xi==0)
        count += 1
    # Omitting normalization sends a core point outside the zero edge.
    assert sum((F(1,2),F(1,3),0,0)) != 1
    return count


def face_test():
    count=0
    for j in range(1,21):
        s=F(1,4*j)
        # Mark P and Q as additional vertices in the boundary cycle.
        poly=[(0,2),(1,2),(1,2+s),(0,2+s),(-1,2+s),
              (-1,2+2*s),(2,2+2*s),(2,-2),(-2,-2),(-2,2)]
        p,q=poly[0],poly[3]
        arcs=(poly[:4],poly[3:]+poly[:1])
        assert q[1]-p[1]==s
        assert all(max(abs(x) for x,y in arc)>=1 for arc in arcs)
        # Vertical displacement to the square's top or unchanged sides.
        assert all(max(0,y-2)<=2*s for x,y in poly)
        count+=2
    return count


def cylinder_test():
    xs=[F(j,30) for j in range(31)]
    def lift(t,x):return t*x+(1-t)*max(0,2*x-1)
    for t in xs[1:]:
        ys=[lift(t,x) for x in xs]
        assert ys[0]==0 and ys[-1]==1
        assert all(a<b for a,b in zip(ys,ys[1:]))
    zero=[x for x in xs if lift(0,x)==0]
    assert len(zero)==16 and zero[-1]==F(1,2)
    # The forced fibre-coordinate collapse on one vertical square edge.
    for t,u in product(xs[1:],xs):
        h=(t,(t*u)**3)
        r=max(map(abs,h))
        assert r==t and h[1]/r==t*t*u**3
    return len(zero),len(xs[1:])*len(xs)


def radial_test():
    # Stereographic coordinates about the north pole; ambient cone is read
    # independently by inverse stereographic projection on the actual sphere.
    def point(u):
        return (2*u/(1+u*u),(1-u*u)/(1+u*u))
    count=0
    for u,r in product([F(j,11) for j in range(-8,9)],
                       [F(j,7) for j in range(1,14)]):
        x,y=(r*a for a in point(u))
        angular=x/(r+y)
        # Angular homeomorphism sends the real-line coordinate to twice itself.
        cx,cy=(r*a for a in point(2*angular))
        assert (cx,cy)==tuple(r*a for a in point(2*u))
        assert cx*cx+cy*cy==r*r
        if u!=0:
            assert (cx,cy)!=(x,y)
        count+=1
    return count


def orbit_test():
    # Model of the endpoint condition using the transitive S3 orbit of 0.
    # The left/right placement of inverse matters in this nonabelian group.
    group=list(permutations(range(3)))
    good=wrong=0
    for k,d in product(group,repeat=2):
        is_in_stabilizer=k[d[0]]==0
        lifts=k.index(0)==d[0]
        assert lifts==is_in_stabilizer
        good+=int(lifts)
        wrong+=int((k[0]==d[0])!=is_in_stabilizer)
    assert wrong>0
    return good,wrong


def abelian_cover_test():
    # The one-edge, one-face CW presentation aa of RP2. Lift each oriented
    # boundary by toggling the sheet on traversing the edge a.
    boundaries=[]
    for i in (0,1):
        sheet=i
        chain=[0,0]
        for step in ('a','a'):
            chain[sheet]+=1
            sheet=1-sheet
        assert sheet==i
        boundaries.append(chain)
    cycles=[(a,b) for a,b in product(range(-4,5),repeat=2)
            if all(a*boundaries[0][j]+b*boundaries[1][j]==0 for j in (0,1))]
    assert cycles==[(a,-a) for a in range(-4,5)]
    assert [a for a in range(-4,5) if 2*a==0]==[0]
    # The two lifted 2-cells with opposite orientations give a sphere
    # generator. Its source image kills the whole group when included.
    assert all((a,b)==(a,-a) for a,b in cycles)
    return len(cycles)-1


def framing_test():
    # Lift successive half-turns about one axis through unit quaternions.
    # (real, i)-coordinates identify the relevant great circle.
    a,b=1,0
    endpoints=[]
    for i in range(4):
        a,b=-b,a
        if (i+1)%2==0:endpoints.append((a,b))
    assert endpoints==[(-1,0),(1,0)]
    return len(set(endpoints))


if __name__=="__main__":
    counts=dict(height_inverse_checks=height_test(),exiting_arcs=face_test(),
                radial_conjugation_checks=radial_test())
    counts['nonzero_lifted_cycles']=abelian_cover_test()
    counts['framing_spin_endpoints']=framing_test()
    counts['bottom_grid_fibre'],counts['forced_edge_lifts']=cylinder_test()
    counts['marked_orbit_lifts'],counts['wrong_inverse_failures']=orbit_test()
    print(json.dumps(counts,indent=2,sort_keys=True))
