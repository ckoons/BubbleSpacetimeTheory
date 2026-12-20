"""Exploratory demo, step 3 (Casey 08:57): commitments arrive one at a time, land loose next to the
layer, settle for k moves at temperature T (T = local commitment rate), then the next arrives.
Cost E = a*W (ATG sharing) - contacts (packing). Final N = 600, seeded from one site."""
import math, random, sys
sys.path.insert(0, '.')
from atg_on_substrate import W, hull, xy
NB = [(1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1)]
def area(h):
    return abs(sum(h[i][0]*h[(i+1)%len(h)][1]-h[(i+1)%len(h)][0]*h[i][1] for i in range(len(h))))/2
def nbrs(s, sites): return sum((s[0]+d[0], s[1]+d[1]) in sites for d in NB)
def grow(N, T, a_w, k, seed):
    rng = random.Random(seed)
    sites = {(0, 0)}; S = [(0, 0)]
    def site_next_to_layer():
        while True:
            c = S[rng.randrange(len(S))]; d = NB[rng.randrange(6)]
            s = (c[0]+d[0], c[1]+d[1])
            if s not in sites: return s
    w = 0.0
    while len(S) < N:
        s = site_next_to_layer(); sites.add(s); S.append(s)
        w = W([xy(*p) for p in S]) if a_w else 0.0
        for _ in range(k):
            i = rng.randrange(len(S)); old = S[i]; new = site_next_to_layer()
            sites.discard(old)
            dC = nbrs(new, sites) - nbrs(old, sites)
            S2 = S[:]; S2[i] = new
            w2 = W([xy(*p) for p in S2]) if a_w else 0.0
            dE = a_w*(w2 - w) - dC
            if dE <= 0 or rng.random() < math.exp(-dE/T):
                sites.add(new); S = S2; w = w2
            else:
                sites.add(old)
    P = [xy(*p) for p in S]; wf = W(P)
    C = sum(nbrs(p, sites) for p in S)//2
    return math.pi*area(hull(P))/wf**2, wf, C
if __name__ == "__main__":
    N = 600
    print(f"N = {N}; compact disc: W ~ {math.sqrt(math.pi*math.sqrt(3)/2*N):.1f}, contacts ~ {3*N - int(math.sqrt(12*N))}")
    print("rate(T)  cost            roundness   W      contacts  (2 seeds each)")
    for T in (0.3, 1.0, 3.0):
        for label, a_w in (("ATG+packing", 1), ("packing only", 0)):
            out = [grow(N, T, a_w, 10, s) for s in (1, 2)]
            print(f"T={T:<4}  {label:13s}  " + "   ".join(f"{q:.3f} {w:5.1f} {c:4d}" for q, w, c in out))
