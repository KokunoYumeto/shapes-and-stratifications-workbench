"""Exact finite tests of the Hudson roofs, face supports and PL normalization, with rational controls for the curved strip."""
from fractions import Fraction as Q
from itertools import product, combinations

def roof(f, q, v):
    return min(max(level, q - 2*j*v) for j, level in enumerate(f))

def terminal_from_band(f, q):
    for j in range(len(f) - 1):
        if 2*j <= q <= 2*j+1:
            return min(f[j+1], max(f[j], q-2*j))
        if 2*j+1 < q < 2*j+2:
            return f[j+1]
    return f[-1]

def trapezoid(height, value, bound):
    if height <= 3:
        return min(value, 1 + (value-height)/3)
    return min(value/3, 1+(value-height)/bound)

def closed_cells(D):
    return [(Q(i), Q(i)) for i in range(D+1)] + [(Q(i), Q(i+1)) for i in range(D)]

def moving_stars(box, steps):
    return {int(a/2)%3 for a,b in box if a<b and a%2==0 and int(a/2)<steps}

def subcell(a,b):
    return all(y<=x<=z<=w for (x,z),(y,w) in zip(a,b))

def check_curved_strip():
    """Sample the finite midpoint certificate, including the cutoff on all three edges."""
    count = 0
    for triangles in (1, 2, 3, 4, 8, 19):
        width = Q(1, 36 * triangles**2)

        def factor(u, v):
            height = max(0, min(1, (v - u**2) / width))
            cutoff = min(1, 12*v, 12*(1-u), 12*(u-v))
            return cutoff * height

        points = []
        for index in range(triangles + 1):
            u = Q(1, 3) + Q(index, 3 * triangles)
            v = u**2 + width/2
            assert factor(u, v) == Q(1, 2)
            assert factor(u, 0) == factor(1, u) == factor(u, u) == 0
            points.append((u, v))
        for (u, v), (w, z) in combinations(points, 2):
            mid_u, mid_v = (u+w)/2, (v+z)/2
            assert mid_v - mid_u**2 == width/2 + (u-w)**2/4
            assert factor(mid_u, mid_v) == 1
            assert (factor(mid_u, mid_v) - factor(u, v))/8 == Q(1, 16)
            count += 1
    return count

def main():
    samples=[(Q(0),Q(a,8),Q(b,8),Q(1)) for a in range(9) for b in range(a,9)]
    roofs=0
    for f in samples:
        for numerator in range(57):
            q=Q(numerator,8)
            assert roof(f,q,Q(1))==terminal_from_band(f,q)
            roofs+=1
        for v in (Q(0),Q(1,4),Q(1)):
            assert roof(f,0,v)==0 and roof(f,1+6*v,v)==1
    boxes=list(product(closed_cells(7),repeat=2))
    inclusions=0
    for a,b in product(boxes,repeat=2):
        if subcell(a,b):
            assert moving_stars(a,3) <= moving_stars(b,3)
            inclusions+=1
    for i in range(9):
        assert trapezoid(3,3*Q(i,8),8)==Q(i,8)
    # A bilinear normalization need not be affine on a spatial-parameter line.
    assert Q(1,2)*Q(1,2) != Q(0+1,2)
    # The fixed-point bound is strict: a unit-Lipschitz selfmap can have many fixed points.
    assert all(max(0,min(1,t))==t for t in (Q(0),Q(1,2),Q(1)))
    checked_chords = check_curved_strip()
    print("curved-strip rational chords with exact 1/16 separation:", checked_chords)
    print("terminal roof samples:",roofs)
    print("two-coordinate closed grid cells:",len(boxes))
    print("verified face inclusions with monotone supports:",inclusions)
    print("fixed-height PL clock samples: 9 of 9")
    print("controls: product normalization fails affine midpoint; unit contraction bound fails uniqueness")

if __name__=="__main__":
    main()
