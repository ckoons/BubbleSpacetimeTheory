"""PREREG §5h: imperfection threshold on faithful closed covers of the Klein quartic."""
import json, sys
import numpy as np
import klein_covers as kc
from ihara_torus import rh_test

X, vid, faces, nv, ng, W, rel = kc.build_cover_data()
GOOD = (0, 5)

def base_cover(n, rng):
    assign = {g: np.arange(n) for g in range(ng)}
    for g in GOOD: assign[g] = rng.permutation(n)
    assert kc.check_faces(faces, W, assign, n)
    N, E = kc.lift(X, vid, nv, W, assign, n)
    return N, E

def closed_fraction(N, E, n):
    A = np.zeros((N, N))
    for a, b in E: A[a, b] = A[b, a] = 1
    tri = np.trace(A @ A @ A) / 6
    return tri / (56 * n)

def reconnect(E, n, f, rng):
    # group lifted edges by base edge: vertex id // n gives base vertex
    groups = {}
    for i, (a, b) in enumerate(E): groups.setdefault((a // n, b // n), []).append(i)
    E = list(E); m = len(E); k = int(round(f * m / 2))
    keys = list(groups)
    done = 0; tries = 0
    S = set(E)
    while done < k and tries < 50 * k + 100:
        tries += 1
        g = groups[keys[rng.integers(len(keys))]]
        if len(g) < 2: continue
        i, j = rng.choice(g, 2, replace=False)
        (u1, v1), (u2, v2) = E[i], E[j]
        e1, e2 = (min(u1, v2), max(u1, v2)), (min(u2, v1), max(u2, v1))
        if e1 in S or e2 in S or e1[0] == e1[1] or e2[0] == e2[1]: continue
        S.discard(E[i]); S.discard(E[j]); E[i], E[j] = e1, e2; S.add(e1); S.add(e2); done += 1
    return E

def vacate(N, E, v, rng):
    dead = set(rng.choice(N, int(round(v * N)), replace=False).tolist())
    keep = [i for i in range(N) if i not in dead]; idx = {u: k for k, u in enumerate(keep)}
    return len(keep), [(idx[a], idx[b]) for a, b in E if a in idx and b in idx]

if __name__ == '__main__':
    out = []
    for n in (16, 64):
        for s in range(3):
            rng = np.random.default_rng(100 + s)
            N, E0 = base_cover(n, rng)
            for f in (0, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1.0):
                E = reconnect(E0, n, f, np.random.default_rng(1000 + s))
                r = rh_test(N, E)
                row = dict(defect='reconnect', n=n, seed=s, f=f, closed=closed_fraction(N, E, n),
                           viol=r['frac_violators'], nviol=r['n_violators'], max_ratio=r['max_ratio'])
                print(json.dumps(row), flush=True); out.append(row)
            for v in (0.003, 0.01, 0.03, 0.1):
                N2, E2 = vacate(N, E0, v, np.random.default_rng(2000 + s))
                r = rh_test(N2, E2)
                row = dict(defect='vacancy', n=n, seed=s, v=v, viol=r['frac_violators'], nviol=r['n_violators'],
                           max_ratio=r['max_ratio'], rho=r['rho'])
                print(json.dumps(row), flush=True); out.append(row)
            json.dump(out, open('defects_results.json', 'w'), indent=1)
