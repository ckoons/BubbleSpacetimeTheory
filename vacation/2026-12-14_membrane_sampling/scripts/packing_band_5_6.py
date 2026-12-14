"""Exploratory Test C, version 2: six-wide hex band (rows of 6 and 5) wound on a
receding spiral. Rule fixed before running; CONTACT kept at 1.1 from run 1.

Geometry:
- The band's width runs radially: slots at radius R + j (rows of 6, j = 0..5)
  or R + j + 0.5 (rows of 5, j = 0..4): the hex offset.
- Rows advance along the spiral. Row spacing at the band's inner edge is
  cos(theta) * sqrt(3)/2 (tilted discs shingle closer). Outer slots sit on a
  larger radius, so they fan apart: that is the curvature.
- The inner edge radius R grows by the band width (6) each full turn.
- Arrival order: row by row, inner slot to outer slot.
Support: a disc is supported if earlier discs from previous rows touch it
(centre distance <= CONTACT) on BOTH radial sides. Otherwise it holds the edge.
No divisibility anywhere.
"""
import sys
import numpy as np
from scipy.spatial import cKDTree

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
CONTACT = 1.1
R0 = 6.0
W = 6.0


def build(theta):
    xy, rad, ang = [], [], []
    phi, k = 0.0, 0
    while len(xy) < N:
        R = R0 + W * phi / (2 * np.pi)
        six = (k % 2 == 0)
        for j in range(6 if six else 5):
            rr = R + j + (0.0 if six else 0.5)
            xy.append((rr * np.cos(phi), rr * np.sin(phi)))
            rad.append(rr); ang.append(phi)
            if len(xy) == N:
                break
        phi += np.cos(theta) * (np.sqrt(3) / 2) / R
        k += 1
    return np.array(xy), np.array(rad), np.array(ang)


def edges(theta):
    xy, rad, ang = build(theta)
    nb = cKDTree(xy).query_ball_point(xy, CONTACT)
    edge = np.zeros(N, bool)
    for i in range(N):
        inner = outer = False
        for j in nb[i]:
            if j >= i or ang[j] >= ang[i] - 1e-12:
                continue  # only discs in earlier rows
            if rad[j] < rad[i] - 1e-9:
                inner = True
            elif rad[j] > rad[i] + 1e-9:
                outer = True
        edge[i] = not (inner and outer)
    start = 200
    idx = np.nonzero(edge)[0] + 1
    return idx[idx > start], start


def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for k in range(2, int(n ** 0.5) + 1):
        if s[k]:
            s[k * k::k] = False
    return np.nonzero(s)[0]


def stats(name, idx, P):
    g = np.diff(idx)
    print(f"{name:12s} count={len(idx):6d} meangap={g.mean():6.2f} distinct_gaps={len(np.unique(g)):4d}"
          f" odd_gaps={np.mean(g % 2 == 1):5.2f} gap2={np.mean(g == 2):5.3f}"
          f" prime_hit={np.isin(idx, P).mean():5.3f}")


if __name__ == "__main__":
    P = primes_upto(N)
    for name, th in [("theta=45", np.pi / 4), ("theta=0", 0.0)]:
        idx, start = edges(th)
        stats(name, idx, P)
        r = idx % 11
        print(f"{'':12s} residues mod 11 used: {sorted(set(r.tolist()))[:12]}  (of 11)")
    pr = P[P > 200]
    stats("primes", pr, P)
    print(f"{'':12s} prime density in range: {len(pr) / (N - 200):.3f}")
