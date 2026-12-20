"""ATG prices on the BST hexagonal substrate (exploratory, not a prereg test).
Unit: commitment diameter = 1 (touching circles). Cost of sharing one bit, in bits:
  ATG floor   = W(S) = half-perimeter of convex hull (ERH paper Sec. 4; asymptotic, joint blocks)
  relay tree  = N - 1 nearest-neighbour hops (hop-by-hop writing)
"""
import math
from itertools import product

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 1e-12: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 1e-12: hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]

def W(pts):
    h = hull(pts)
    if len(h) == 1: return 0.0
    if len(h) == 2: return math.dist(*h)
    return sum(math.dist(h[i], h[(i+1) % len(h)]) for i in range(len(h))) / 2

def xy(a, b):  # Eisenstein lattice a + b*omega
    return (round(a - b/2, 12), round(b*math.sqrt(3)/2, 12))

def norm(a, b):
    return a*a - a*b + b*b

print("1. Commitment unit (three touching circles):")
tri = [xy(0,0), xy(1,0), xy(1,1)]
print(f"   ATG floor W = {W(tri):.4f} bits; relay = 2 hops; Steiner = {math.sqrt(3):.4f}")

print("\n2. Hexagonal shells around one commitment (norm, count, ATG cost of sharing with centre+shell):")
for n in (1, 3, 4, 7):
    shell = [(a, b) for a, b in product(range(-4, 5), repeat=2) if norm(a, b) == n]
    pts = [xy(0,0)] + [xy(a, b) for a, b in shell]
    print(f"   norm {n:2d}: r = {math.sqrt(n):.4f}, {len(shell):2d} sites, W = {W(pts):.4f}")

print("\n3. Completed hexagonal layer patches (all sites with norm <= R^2):")
print("   R    N sites   ATG W   relay N-1   W/(N-1)   W per site")
for R in (1, 2, 3, 5, 8, 12, 20, 40):
    pts = [xy(a, b) for a, b in product(range(-2*R, 2*R+1), repeat=2) if norm(a, b) <= R*R]
    N = len(pts); w = W(pts)
    print(f"   {R:3d} {N:8d} {w:8.3f} {N-1:10d} {w/(N-1):9.5f} {w/N:10.5f}")
print("   (disc limit: W -> pi R; N -> (2pi/sqrt3) R^2, so W/N -> (sqrt3/2)/R)")

print("\n4. Isotropy: hop distance / Euclidean distance on the hexagonal lattice")
for deg in (0, 10, 20, 30):
    t = math.radians(deg)
    # hop distance along a straight Euclidean ray of length L, large L
    L = 1000.0
    x, y = L*math.cos(t), L*math.sin(t)
    b = y*2/math.sqrt(3); a = x + b/2
    hops = max(abs(a), abs(b), abs(a-b))
    print(f"   {deg:2d} deg: {hops/L:.4f}")
