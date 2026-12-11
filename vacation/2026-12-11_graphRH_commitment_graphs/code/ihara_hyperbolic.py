"""PREREG v3 alternative (iii): greedy most-contacts packing of equal disks in H^2 of curvature -1/ell^2.
Scaled to curvature -1: disk diameter d = 1/ell. Hyperboloid model x0^2 - x1^2 - x2^2 = 1.
Ties -> candidate nearest the seed (layer growth). Edges = contacts. Graph RH via 2N x 2N Ihara linearization.
"""
import sys, json, math
import numpy as np
from ihara_torus import rh_test

def mink(a, b):  # Minkowski form, -+ + convention flipped: <a,b> = a0 b0 - a1 b1 - a2 b2
    return a[..., 0] * b[..., 0] - a[..., 1] * b[..., 1] - a[..., 2] * b[..., 2]

def hdist_cosh(A, B):
    return np.maximum(mink(A, B), 1.0)

def candidates(A, B, d):
    """Points C with dist(A,C) = dist(B,C) = d (d = disk diameter)."""
    cD = float(hdist_cosh(A, B)); D = math.acosh(cD)
    if D < 1e-12 or D > 2 * d + 1e-12: return []
    sD = math.sinh(D)
    ca = (math.cosh(d) * cD - math.cosh(d)) / (math.sinh(d) * sD)
    ca = max(-1.0, min(1.0, ca)); sa = math.sqrt(max(0.0, 1 - ca * ca))
    u = (B - cD * A) / sD                       # unit tangent at A toward B (mink(u,u) = -1)
    # second tangent w: orthogonal to A and u in the Minkowski form
    M = np.array([[A[0], -A[1], -A[2]], [u[0], -u[1], -u[2]]])
    w = np.cross(M[0], M[1])
    w = w / math.sqrt(-mink(w, w)) if mink(w, w) < 0 else w
    out = []
    for s in (1, -1):
        v = ca * u + s * sa * w
        C = math.cosh(d) * A + math.sinh(d) * v
        out.append(C / math.sqrt(mink(C, C)))
    return out

def pack(ell, N, rng=None):
    d = 1.0 / ell
    cd = math.cosh(d)
    seed = np.array([1.0, 0.0, 0.0])
    P = [seed]
    # first neighbor
    P.append(np.array([math.cosh(d), math.sinh(d), 0.0]))
    cand = {}
    def add_cands(i):
        Pi = P[i]
        arr = np.array(P)
        cs = mink(arr, Pi[None, :])
        for j in np.where((cs <= math.cosh(2 * d) + 1e-9))[0]:
            if j == i: continue
            for C in candidates(Pi, arr[j], d):
                key = tuple(np.round(C, 7))
                cand[key] = C
    add_cands(0); add_cands(1)
    while len(P) < N and cand:
        arr = np.array(P)
        best, bestn, bestr = None, 0, 1e18
        dead = []
        for key, C in cand.items():
            cs = mink(arr, C[None, :])
            if np.any(cs < cd - 1e-7): dead.append(key); continue  # overlap
            n = int(np.sum(np.abs(cs - cd) <= 1e-6 * cd))
            r = C[0]
            if n > bestn or (n == bestn and r < bestr): best, bestn, bestr = key, n, r
        for k in dead: cand.pop(k, None)
        if best is None: break
        P.append(cand.pop(best)); add_cands(len(P) - 1)
    P = np.array(P)
    cs = mink(P[:, None, :], P[None, :, :])
    E = [(i, j) for i in range(len(P)) for j in range(i + 1, len(P)) if abs(cs[i, j] - cd) <= 1e-6 * cd]
    depth = np.arccosh(np.maximum(P[:, 0], 1.0))  # hyperbolic distance from seed
    return P, E, depth

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    res = []
    for ell in (0.5, 0.75, 1.0, 1.5, 2.0, 4.0, 8.0):
        P, E, depth = pack(ell, N)
        r = rh_test(len(P), E); r['ell'] = ell; r['placed'] = len(P)
        # interior subgraph: drop the outermost 30% by depth (frontier)
        cut = np.quantile(depth, 0.7)
        keep = np.where(depth <= cut)[0]; idx = {v: k for k, v in enumerate(keep)}
        Ei = [(idx[i], idx[j]) for i, j in E if i in idx and j in idx]
        ri = rh_test(len(keep), Ei)
        r['interior'] = {k: ri[k] for k in ('V', 'rho', 'frac_violators', 'max_ratio', 'deg_hist')}
        res.append(r)
        print(json.dumps({k: r[k] for k in ('ell', 'placed', 'V', 'rho', 'frac_violators', 'max_ratio', 'deg_hist')}),
              '| interior', json.dumps(r['interior']), flush=True)
    json.dump(res, open(f'ihara_hyperbolic_N{N}.json', 'w'), indent=1)
