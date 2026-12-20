"""Exploratory demo (Casey 08:57): local temperature = commitment rate. Loose commitments relax
(Metropolis) under cost E = W (ATG shared-label cost, hull half-perimeter); as the rate falls the
layer compresses. Slow cooling vs fast quench. Start: an elongated 3:1 patch of N sites.
Roundness Q = pi*A_hull / W^2 (1 = disc)."""
import math, random, sys
sys.path.insert(0, '.')
from atg_on_substrate import W, hull, xy
NB = [(1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1)]
def area(h):
    return abs(sum(h[i][0]*h[(i+1)%len(h)][1]-h[(i+1)%len(h)][0]*h[i][1] for i in range(len(h))))/2
def roundness(sites):
    P = [xy(a,b) for a,b in sites]; w = W(P); return math.pi*area(hull(P))/w**2, w
def run(steps, T0, T1, seed):
    rng = random.Random(seed)
    sites = set()
    for a in range(-30, 31):
        for b in range(-30, 31):
            x, y = xy(a, b)
            if (x/26)**2 + (y/8.7)**2 <= 1: sites.add((a, b))
    S = list(sites); E = W([xy(*s) for s in S])
    for t in range(steps):
        T = T0 * (T1/T0) ** (t/steps)          # commitment rate falls geometrically
        i = rng.randrange(len(S)); a, b = S[i]
        # a loose commitment hops to an empty site touching the layer
        c = S[rng.randrange(len(S))]; d = NB[rng.randrange(6)]
        new = (c[0]+d[0], c[1]+d[1])
        if new in sites: continue
        S2 = S[:]; S2[i] = new
        E2 = W([xy(*s) for s in S2])
        if E2 <= E or rng.random() < math.exp(-(E2-E)/T):
            sites.discard((a, b)); sites.add(new); S = S2; E = E2
    return len(S), roundness(S)
N0, (q0, w0) = None, (None, None)
print("start (3:1 ellipse):", end=" ")
_, r = run(0, 1, 1, 0); print(f"Q = {r[0]:.4f}, W = {r[1]:.2f}")
for label, steps in (("fast quench", 2000), ("slow cooling", 40000)):
    for seed in (1, 2, 3):
        n, (q, w) = run(steps, 2.0, 0.01, seed)
        print(f"{label:12s} seed {seed}: N = {n}, Q = {q:.4f}, W = {w:.2f}")
print("disc of the same N: Q -> 1, W ->", round(math.sqrt(math.pi*math.sqrt(3)/2*n), 2))
