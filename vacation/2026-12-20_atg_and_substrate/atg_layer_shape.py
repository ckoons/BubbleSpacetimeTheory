"""Which completed-layer shape is cheapest under the ATG cost floor? Equal site counts, hexagonal lattice.
Cost of sharing one label across the layer = W (hull half-perimeter), per site = W/N."""
import math, sys
sys.path.insert(0, '.')
from atg_on_substrate import W, xy
def norm(a, b): return a*a - a*b + b*b
def patch(R, kind):
    pts = []
    for a in range(-3*R, 3*R+1):
        for b in range(-3*R, 3*R+1):
            x, y = xy(a, b)
            if kind == 'disc'      and norm(a, b) <= R*R: pts.append((x, y))
            if kind == 'hopshell'  and max(abs(a), abs(b), abs(a-b)) <= R: pts.append((x, y))
            if kind == 'square'    and abs(x) <= R and abs(y) <= R: pts.append((x, y))
            if kind == 'ellipse3'  and (x/(1.732*R))**2 + (y/(0.577*R))**2 <= 1: pts.append((x, y))
    return pts
print("shape        N      W      W/N     W/sqrt(N)   vs disc")
for target in (500, 5000, 20000):
    rows = []
    for kind in ('disc', 'hopshell', 'square', 'ellipse3'):
        # scale R so N is close to target
        lo, hi = 1, 400
        while lo < hi:
            m = (lo + hi) // 2
            if len(patch(m, kind)) < target: lo = m + 1
            else: hi = m
        pts = patch(lo, kind); N = len(pts); w = W(pts)
        rows.append((kind, N, w, w/N, w/math.sqrt(N)))
    base = rows[0][4]
    for k, N, w, wn, ws in rows:
        print(f"{k:10s} {N:6d} {w:8.2f} {wn:8.5f} {ws:10.5f}  {ws/base:7.4f}")
    print()
print("theory: disc W/sqrt(N) -> sqrt(pi*sqrt3/2) =", round(math.sqrt(math.pi*math.sqrt(3)/2), 5),
      "; hexagon/disc =", round(math.sqrt(2*math.sqrt(3)/math.pi), 5))
