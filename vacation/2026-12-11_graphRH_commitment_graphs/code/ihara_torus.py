"""Pre-reg PREREG_Ihara_Commitment_Graph_2026-12-11: alternative (i), flat torus.
Greedy most-contacts placement of unit-diameter circles on an L x L torus; edges = contacts.
Graph RH test on the non-backtracking (Hashimoto) operator via the 2N x 2N linearization
  K = [[A, I - D], [I, 0]]  (its eigenvalues are the non-trivial eigenvalues of B; the remaining
  eigenvalues of B are +-1, each with multiplicity |E| - |V|).
"""
import sys, json, math
import numpy as np
from scipy.spatial import cKDTree

EPS_SETS = (1e-9, 1e-3)

def wrap(d, L):
    return d - L * np.round(d / L)

def greedy_pack(L, rng, tiebreak='random', eps=1e-9, max_n=10**6):
    pts = [np.array([L / 2, L / 2])]
    def contacts_and_ok(c, P, tree):
        idx = tree.query_ball_point(c % L, 1 + 1e-6)
        n = 0
        for i in idx:
            d = np.linalg.norm(wrap(P[i] - c, L))
            if d < 1 - 1e-7: return -1
            if abs(d - 1) <= 1e-6: n += 1
        return n
    while len(pts) < max_n:
        P = np.array(pts)
        tree = cKDTree(P % L, boxsize=L)
        pairs = tree.query_pairs(2 - 1e-9)
        cands = []
        # one-contact candidates only when there are no pairs yet
        if not pairs:
            cands.append(P[0] + np.array([1.0, 0.0]))
        for i, j in pairs:
            d = wrap(P[j] - P[i], L); r = np.linalg.norm(d)
            if r < 1e-9: continue
            mid = P[i] + d / 2; h = math.sqrt(max(0.0, 1 - (r / 2) ** 2))
            perp = np.array([-d[1], d[0]]) / r
            cands.append(mid + h * perp); cands.append(mid - h * perp)
        best, bestn = [], 0
        for c in cands:
            n = contacts_and_ok(c, P, tree)
            if n > bestn: best, bestn = [c], n
            elif n == bestn and n > 0: best.append(c)
        if bestn == 0: break
        if tiebreak == 'random':
            c = best[rng.integers(len(best))]
        else:
            c = min(best, key=lambda x: (round(x[0] % L, 9), round(x[1] % L, 9)))
        pts.append(c % L)
    return np.array(pts)

def contact_graph(P, L, eps):
    tree = cKDTree(P % L, boxsize=L)
    E = []
    for i, j in tree.query_pairs(1 + eps + 1e-12):
        d = np.linalg.norm(wrap(P[j] - P[i], L))
        if abs(d - 1) <= eps: E.append((i, j))
    return E

def hex_torus(n, m):
    """Perfect triangular-lattice torus n x m (6-regular), as a contact graph, for the P0 control."""
    V = n * m; E = set()
    for x in range(n):
        for y in range(m):
            v = x * m + y
            for dx, dy in ((1, 0), (0, 1), (1, -1)):
                w = ((x + dx) % n) * m + (y + dy) % m
                E.add((min(v, w), max(v, w)))
    return V, sorted(E)

def rh_test(N, E):
    A = np.zeros((N, N))
    for i, j in E: A[i, j] = A[j, i] = 1
    deg = A.sum(1)
    keep = deg >= 1
    # Ihara needs no leaves for a clean statement; prune leaves iteratively (they carry no cycles)
    alive = np.ones(N, bool)
    changed = True
    while changed:
        d = A[np.ix_(alive, alive)].sum(1)
        idx = np.where(alive)[0]
        dead = idx[d <= 1]
        changed = len(dead) > 0
        alive[dead] = False
    A = A[np.ix_(alive, alive)]; n = A.shape[0]; D = np.diag(A.sum(1))
    K = np.block([[A, np.eye(n) - D], [np.eye(n), np.zeros((n, n))]])
    ev = np.linalg.eigvals(K)
    rho = max(ev.real)  # Perron eigenvalue (real, largest)
    absv = np.abs(ev)
    order = np.argsort(-absv)
    # remove the Perron eigenvalue, and -rho if bipartite
    nontriv = np.delete(ev, order[0])
    nontriv = nontriv[~(np.abs(nontriv + rho) < 1e-8)]
    bound = math.sqrt(rho)
    viol = np.abs(nontriv) > bound * (1 + 1e-9)
    degs = A.sum(1)
    return {'V': int(n), 'E': int(A.sum() / 2), 'rho': float(rho), 'sqrt_rho': bound,
            'frac_violators': float(viol.mean()), 'n_violators': int(viol.sum()),
            'max_ratio': float(np.abs(nontriv).max() / bound),
            'cycle_rank': int(A.sum() / 2 - n + 1),
            'deg_hist': {int(k): int(v) for k, v in zip(*np.unique(degs, return_counts=True))}}

if __name__ == '__main__':
    out = {'P0_control': [], 'torus': []}
    for n in (8, 12, 18, 26, 36):
        V, E = hex_torus(n, n)
        r = rh_test(V, E); r['n'] = n; out['P0_control'].append(r)
        print('P0 hex', n, json.dumps({k: r[k] for k in ('V', 'rho', 'frac_violators', 'max_ratio')}), flush=True)
    for L in (10.0, 20.0, 30.0, 40.0):
        for tb in ('random', 'lowest'):
            seeds = range(10) if tb == 'random' else range(1)
            for s in seeds:
                rng = np.random.default_rng(s)
                P = greedy_pack(L, rng, tb)
                for eps in EPS_SETS:
                    E = contact_graph(P, L, eps)
                    r = rh_test(len(P), E); r.update(L=L, tiebreak=tb, seed=s, eps=eps, placed=len(P))
                    out['torus'].append(r)
                    print('torus', L, tb, s, eps, json.dumps({k: r[k] for k in ('placed', 'V', 'rho', 'frac_violators', 'max_ratio', 'deg_hist')}), flush=True)
            json.dump(out, open('ihara_torus_results.json', 'w'), indent=1)
    json.dump(out, open('ihara_torus_results.json', 'w'), indent=1)
