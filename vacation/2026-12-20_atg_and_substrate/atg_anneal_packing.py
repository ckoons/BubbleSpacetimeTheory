"""Exploratory demo, step 2: cost E = a*W (ATG sharing) - contacts (packing, one unit per touching pair).
a = 1: both terms; a = 0: packing-only control. T (commitment rate) falls geometrically 2 -> 0.01."""
import math, random, sys
sys.path.insert(0, '.')
from atg_on_substrate import W, hull, xy
NB = [(1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1)]
def area(h):
    return abs(sum(h[i][0]*h[(i+1)%len(h)][1]-h[(i+1)%len(h)][0]*h[i][1] for i in range(len(h))))/2
def nbrs(s, sites): return sum((s[0]+d[0], s[1]+d[1]) in sites for d in NB)
def run(steps, a_w, seed):
    rng = random.Random(seed)
    sites = set()
    for a in range(-30, 31):
        for b in range(-30, 31):
            x, y = xy(a, b)
            if (x/26)**2 + (y/8.7)**2 <= 1: sites.add((a, b))
    S = list(sites)
    w = W([xy(*s) for s in S]); C = sum(nbrs(s, sites) for s in S)//2
    for t in range(steps):
        T = 2.0 * (0.005) ** (t/steps)
        i = rng.randrange(len(S)); old = S[i]
        c = S[rng.randrange(len(S))]; d = NB[rng.randrange(6)]
        new = (c[0]+d[0], c[1]+d[1])
        if new in sites: continue
        sites.discard(old)
        dC = nbrs(new, sites) - nbrs(old, sites)
        S2 = S[:]; S2[i] = new
        w2 = W([xy(*s) for s in S2]) if a_w else w
        dE = a_w*(w2 - w) - dC
        if dE <= 0 or rng.random() < math.exp(-dE/T):
            sites.add(new); S = S2; w = w2; C += dC
        else:
            sites.add(old)
    P = [xy(*s) for s in S]; wf = W(P)
    return math.pi*area(hull(P))/wf**2, wf, C
n = 823
disc_w = math.sqrt(math.pi*math.sqrt(3)/2*n)
print(f"targets: compact disc W ~ {disc_w:.1f}; max contacts ~ 3N - O(sqrt N) ~ {3*n - int(math.sqrt(12*n)*1.0)}")
print(f"start: W = 57.5, contacts = {run(0,1,0)[2]}")
for label, a_w in (("ATG + packing", 1), ("packing only", 0)):
    for speed, steps in (("fast", 2000), ("slow", 40000)):
        for seed in (1, 2):
            q, wf, C = run(steps, a_w, seed)
            print(f"{label:14s} {speed} seed {seed}: roundness {q:.3f}  W {wf:6.2f}  contacts {C}")
