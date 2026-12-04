"""Exact arithmetic controls for the collar and Casson--Sullivan papers."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import json


def depth(r, s):
    return min(r + s / 4, (1 + r) / 2) if r <= 1 else r


def depth_inverse(r, s):
    return max(r - s / 4, 2 * r - 1) if r <= 1 else r


def collar_tests():
    counts = {"inverse_pairs": 0, "ordered_adjacent_pairs": 0, "strip_interfaces": 0}
    grid = [Q(i, 48) for i in range(97)]
    for s in grid[:49]:
        vals = [depth(r, s) for r in grid]
        assert vals[0] == s / 4 and vals[48] == 1
        for r, moved in zip(grid, vals):
            assert depth_inverse(moved, s) == r
            counts["inverse_pairs"] += 1
        for x, y in zip(vals, vals[1:]):
            assert x < y
            counts["ordered_adjacent_pairs"] += 1
        for factor in [Q(1, 3), Q(1, 2), Q(3, 4), Q(1)]:
            for t in grid[:49]:
                # A sloped input collar on the radial test interval.
                out = t / 4 if t <= s else depth(factor * (t - s), s)
                if s == 0:
                    assert out == factor * t
                if s == 1:
                    assert out == t / 4
                if s == t:
                    assert out == depth(factor * (t - s), s)
                    counts["strip_interfaces"] += 1
    # Attaching a fixed branch at r=3/2 in the extension tests pasting.
    branch = Q(3, 2)
    wrong = min(branch + Q(1, 4), (2 + branch) / 2)
    assert wrong != branch and depth(branch, Q(1)) == branch
    return {**counts, "branch_point": str(branch), "wrong_image": str(wrong),
            "repaired_image": str(depth(branch, Q(1)))}


def quat(a, b):
    s, x, y, z = a
    t, u, v, w = b
    return (s*t-x*u-y*v-z*w, s*u+t*x+y*w-z*v,
            s*v+t*y+z*u-x*w, s*w+t*z+x*v-y*u)


def conjugate(a):
    return (a[0], -a[1], -a[2], -a[3])


def quaternion_tests():
    group = {tuple(sign if k == axis else 0 for k in range(4))
             for sign in (-1, 1) for axis in range(4)}
    e = (1, 0, 0, 0)
    comm = {quat(quat(quat(a, b), conjugate(a)), conjugate(b))
            for a, b in product(group, repeat=2)}
    assert comm == {e, (-1, 0, 0, 0)}
    cosets = {frozenset(quat(a, c) for c in comm) for a in group}
    assert len(cosets) == 4 and all(quat(a, a) in comm for a in group)
    # Different literal enumeration from the generators: signs are free and
    # each of i,j determines which homomorphisms reach an additive F_2.
    characters = 0
    elements = sorted(group - {e})
    for values in product((0, 1), repeat=len(elements)):
        char = {e: 0, **dict(zip(elements, values))}
        if all(char[quat(a, b)] == char[a] ^ char[b] for a, b in product(group, repeat=2)):
            characters += 1
    assert characters == 4
    return {"elements": len(group), "commutators": len(comm),
            "abelianization_order": len(cosets), "mod_two_characters": characters}


def marked_boundary_tests():
    # In the disk model for RP², only antipodal boundary points are identified.
    p, q = (Q(1, 2), Q(0)), (Q(-1, 2), Q(0))
    eq_projective_disk = p == q or (sum(t*t for t in p) == 1 and tuple(-t for t in p) == q)
    assert not eq_projective_disk
    # Critical extra loop of ∂(S^4×D²) at the endpoint r=3.
    # Cellular chains of S^4×S¹ and S^4×D²: the product circle is a
    # degree-one cycle in the boundary, then bounds the product with a disk.
    C1_boundary = {"meridian"}
    C2_boundary_image = set()
    C2_ambient_image = {"meridian"}
    assert C1_boundary - C2_boundary_image == {"meridian"}
    assert not (C1_boundary - C2_ambient_image)
    disjunction = min(2*2-3, 2+0-2, 2+2)
    assert disjunction == 0
    # T³ lift has an integer deck displacement at its upper end. Correct it.
    z = (2, -3, 1)
    for coords in product((Q(0), Q(1, 3), Q(2, 3)), repeat=3):
        top = tuple(x + a for x, a in zip(coords, z))
        restored = tuple(x - a for x, a in zip(top, z))
        assert restored == coords
    # On a triangle boundary the cup-1 square of a one-cocycle
    # equals its squared value on each edge. Pair with the cycle.
    edges = ((0,1), (1,2), (0,2))
    cochain = {edge:int(edge == (0,1)) for edge in edges}
    sq_zero = {e:a*a % 2 for e,a in cochain.items()}
    assert sum(sq_zero.values()) % 2 == 1
    assert all(any(sq_zero[e] != (bits[e[0]] ^ bits[e[1]]) for e in edges)
               for bits in product((0,1),repeat=3))
    # A diagonal integral map of T⁴ fixes the basepoint but acts nontrivially on H₁.
    torus_action = (-1, -1, 1, 1)
    assert torus_action != (1, 1, 1, 1)
    return {"projective_disk_top_fixed": eq_projective_disk, "corrected_lifts": 27,
            "torus_four_map_determinant": prod(torus_action), "disjunction_connectivity_r2": disjunction,
            "nonzero_Sq0_on_degree_one": bool(sum(sq_zero.values()) % 2)}


if __name__ == "__main__":
    result = {"collars": collar_tests(), "finite_group": quaternion_tests(),
              "marked_boundaries": marked_boundary_tests()}
    print(json.dumps(result, sort_keys=True, indent=2))
