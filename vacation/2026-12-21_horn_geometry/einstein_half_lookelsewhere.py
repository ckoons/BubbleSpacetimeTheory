"""Post-hoc check of the Einstein-half reading of m_p/m_e = 12 * pi^4 * (pi/2) = 6 pi^5,
plus a look-elsewhere count: how many simple forms (a/b) * pi^k land as close."""
from math import pi
from fractions import Fraction
r = 1836.15267343
# 1. Euler: hexagon-dominant packing of a sphere needs 6*chi(S^2) five-fold defects
V_E_F_defects = 6 * 2
# 2-4. per defect: 4 space directions x half circle (pi), time direction x Einstein half (pi/2)
per_defect = pi**4 * (pi / 2)
val = V_E_F_defects * per_defect
ppm = (val - r) / r * 1e6
print(f"defects = {V_E_F_defects}, per defect = {per_defect:.6f}, product = {val:.6f}, residual = {ppm:+.2f} ppm")
# look-elsewhere: distinct values (a/b) pi^k, 1<=a,b<=12, 0<=k<=6, within |ppm|
seen = set()
for k in range(7):
    for a in range(1, 13):
        for b in range(1, 13):
            q = Fraction(a, b)
            if (q, k) in seen:
                continue
            seen.add((q, k))
hits = [(q, k) for (q, k) in seen if abs(float(q) * pi**k - r) / r * 1e6 <= abs(ppm)]
print(f"forms tried = {len(seen)}; within {abs(ppm):.1f} ppm: {len(hits)} -> {[(str(q), k) for q, k in hits]}")
