"""Q5 = SO(7)/[SO(5)xSO(2)]: two spectra, as staircases (Sec. 15.2 of the 2026-12-09 math-core note).

(A) scalar functions: spherical reps (m1,m2,0), m1>=m2>=0, m1 = m2 mod 2,
    eigenvalue (SO(7) Casimir) m1(m1+5) + m2(m2+3).
(B) holomorphic sections of the line bundle O(k): rep (k,0,0), eigenvalue k(k+5),
    dimension 1, 7, 27, 77, 182, ... (all k, odd included).
Dimensions from the Weyl dimension formula for B3. Pure Python.
"""
from fractions import Fraction as F

RHO = [F(5, 2), F(3, 2), F(1, 2)]


def dim(m):
    l = [m[i] + RHO[i] for i in range(3)]
    p = F(1)
    for i in range(3):
        for j in range(i + 1, 3):
            p *= (l[i] ** 2 - l[j] ** 2) / (RHO[i] ** 2 - RHO[j] ** 2)
        p *= l[i] / RHO[i]
    return int(p)


def staircase(levels, title, cap=135):
    print(title)
    print(f"{'lambda':>6} {'level':>8} {'modes':>6} {'cumulative':>10}")
    c = 0
    for lam, lab, d in levels:
        before = c
        c += d
        mark = f"   <- {cap} cuts this step ({cap - before} of {d})" if before < cap <= c else ""
        print(f"{lam:>6} {str(lab):>8} {d:>6} {c:>10}{mark}")
    print()


funcs = sorted((a * (a + 5) + b * (b + 3), (a, b), dim((a, b, 0)))
               for a in range(8) for b in range(a + 1) if (a - b) % 2 == 0)[:8]
bundles = [(k * (k + 5), k, dim((k, 0, 0))) for k in range(6)]

staircase(funcs, "(A) scalar functions on Q5")
staircase(bundles, "(B) line-bundle sections H0(Q5, O(k))")
