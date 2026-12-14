"""Exploratory Test C: leaning-disc packing on a receding hex spiral.

Discs (diameter 1) are laid one at a time along an Archimedean spiral whose
turn spacing is the hex row spacing sqrt(3)/2. A disc tilted by theta has a
footprint of cos(theta) along the spiral. A disc is "supported" if it rests in
a pocket: it has inner-turn neighbours within contact range on BOTH sides.
Otherwise it holds the edge (loose floor). No divisibility is used anywhere.
"""
import sys
import numpy as np
from scipy.spatial import cKDTree

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
H = np.sqrt(3) / 2      # hex row spacing = turn spacing
R0 = 3.0                # starting radius (about a six-wide core)
CONTACT = 1.1           # centre distance counted as contact (free parameter)
rng = np.random.default_rng(1)


def lay(spacings):
    phi = np.empty(N)
    p = 0.0
    for i in range(N):
        phi[i] = p
        r = R0 + H * p / (2 * np.pi)
        p += spacings[i] / r
    r = R0 + H * phi / (2 * np.pi)
    return phi, r


def edges(spacings):
    phi, r = lay(spacings)
    xy = np.c_[r * np.cos(phi), r * np.sin(phi)]
    tree = cKDTree(xy)
    nbrs = tree.query_ball_point(xy, CONTACT)
    edge = np.zeros(N, bool)
    for i in range(N):
        left = right = False
        for j in nbrs[i]:
            if j >= i or r[j] > r[i] - H / 2:
                continue  # only earlier discs on the inner turn
            d = (phi[j] + 2 * np.pi - phi[i])
            d = (d + np.pi) % (2 * np.pi) - np.pi
            if d < 0:
                left = True
            elif d > 0:
                right = True
        edge[i] = not (left and right)
    start = int(np.searchsorted(phi, 4 * np.pi))  # skip first two turns
    idx = np.nonzero(edge)[0] + 1                  # 1-based arrival index
    return idx[idx > start], start


def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for k in range(2, int(n ** 0.5) + 1):
        if s[k]:
            s[k * k::k] = False
    return np.nonzero(s)[0]


def stats(name, idx, start, P):
    g = np.diff(idx)
    hit = np.isin(idx, P).mean() if len(idx) else 0
    base = len(P[P > start]) / (N - start)
    print(f"{name:14s} count={len(idx):6d} meangap={g.mean() if len(g) else 0:6.2f}"
          f" distinct_gaps={len(np.unique(g)):4d} odd_gaps={np.mean(g % 2 == 1) if len(g) else 0:5.2f}"
          f" gap2={np.mean(g == 2) if len(g) else 0:5.3f} prime_hit={hit:5.3f} (prime density {base:5.3f})")


P = primes_upto(N)
start_ref = None
runs = {
    "theta=45": np.full(N, np.cos(np.pi / 4)),
    "theta=0": np.ones(N),
    "theta=random": np.cos(rng.uniform(0, np.pi / 3, N)),
}
for name, sp in runs.items():
    idx, start = edges(sp)
    start_ref = start if start_ref is None else start_ref
    stats(name, idx, start, P)

pr = P[P > start_ref]
stats("primes", pr, start_ref, P)
cram = np.array([n for n in range(max(start_ref, 3), N + 1)
                 if rng.random() < 1 / np.log(n)])
stats("cramer", cram, start_ref, P)
