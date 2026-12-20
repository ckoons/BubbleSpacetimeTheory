"""How round is a completed disc layer? Compare ATG cost W (hull half-perimeter) with pi*R."""
import math, sys
sys.path.insert(0, '.')
from atg_on_substrate import W, xy
for R in (40, 100, 1000, 10000):
    pts = []
    R2 = R*R
    for b in range(-2*R, 2*R+1):
        # a^2 - a b + b^2 <= R^2  ->  a in [b/2 - s, b/2 + s], s = sqrt(R^2 - 3b^2/4)
        d = R2 - 0.75*b*b
        if d < 0: continue
        s = math.sqrt(d)
        lo, hi = math.ceil(b/2 - s - 1e-9), math.floor(b/2 + s + 1e-9)
        if lo <= hi:
            pts += [xy(lo, b), xy(hi, b)]  # only row extremes can be on the hull
    w = W(pts)
    print(f"R = {R:6d}: W = {w:12.4f}  pi*R = {math.pi*R:12.4f}  W/(pi R) = {w/(math.pi*R):.6f}  shortfall = {100*(1-w/(math.pi*R)):.4f}%")
