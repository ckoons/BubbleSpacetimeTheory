import json, sys, numpy as np, scipy.sparse as sp
from collections import deque
from scipy.sparse.linalg import eigs
import crystal as cr

def directed_hashimoto(darts):
    idx = {d: i for i, d in enumerate(darts)}
    out = {}
    for (u, v) in darts: out.setdefault(u, []).append(v)
    r, c = [], []
    for (u, v), i in idx.items():
        for w in out.get(v, []):
            if w != u: r.append(i); c.append(idx[(v, w)])
    return sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(len(darts), len(darts)))

def spectrum_stats(B, full):
    if full:
        ev = np.linalg.eigvals(B.toarray())
    else:
        ev = eigs(B.astype(float), k=300, which='LM', return_eigenvectors=False, tol=1e-8, maxiter=20000)
    rho = max(ev.real); a = np.abs(ev)
    o = np.argsort(-a); nontriv = np.delete(ev, o[0])
    bound = np.sqrt(rho)
    viol = np.abs(nontriv) > bound * (1 + 1e-9)
    return rho, int(viol.sum()), float(np.abs(nontriv).max() / bound), float(np.sort(np.abs(nontriv))[-1])

def run(n, s, f, mode):
    V = cr.voltages(n, np.random.default_rng(100 + s))
    N, E = cr.graph(n, V, set())
    nbr = {i: [] for i in range(N)}
    for a, b in E: nbr[a].append(b); nbr[b].append(a)
    dist = [-1] * N; dist[0] = 0; q = deque([0])
    while q:
        v = q.popleft()
        for w in nbr[v]:
            if dist[w] < 0: dist[w] = dist[v] + 1; q.append(w)
    rng = np.random.default_rng(500 + s)
    k = int(round(f * len(E)))
    if mode == 'R':
        chosen = rng.choice(len(E), k, replace=False) if k else []
    else:
        slip = [i for i, (a, b) in enumerate(E) if min(dist[a], dist[b]) % 3 == 0 and dist[a] != dist[b]]
        k = min(k, len(slip)); chosen = rng.choice(slip, k, replace=False) if k else []
    chosen = set(int(i) for i in chosen)
    darts = []
    for i, (a, b) in enumerate(E):
        if i in chosen:
            if mode == 'R': darts.append((a, b) if rng.random() < .5 else (b, a))
            else: darts.append((a, b) if dist[a] < dist[b] else (b, a))  # keep outward
        else: darts += [(a, b), (b, a)]
    B = directed_hashimoto(darts)
    rho, nv, mr, _ = spectrum_stats(B, full=(n <= 16))
    return dict(n=n, seed=s, mode=mode, f=f, f_actual=round(len(chosen) / len(E), 4), darts=len(darts),
                rho=round(rho, 4), violators=nv, max_ratio=round(mr, 4))

if __name__ == '__main__':
    out = []
    for n in (16, 32):
        for s in (0, 1):
            for mode in ('R', 'S'):
                for f in (0, 0.01, 0.03, 0.1, 0.2, 0.3):
                    if mode == 'S' and f == 0: continue
                    r = run(n, s, f, mode); print(json.dumps(r), flush=True); out.append(r)
                    json.dump(out, open('incomplete_results.json', 'w'), indent=1)
