"""PREREG §5j: crystalline defects = orbits of base contacts under subgroups of PSL(2,7), voltage composed with sheet shift."""
import json, itertools
import numpy as np
import klein_covers as kc
from ihara_klein import psl2, mul, order
from ihara_torus import rh_test

p = 7
G = psl2(p); idx = {g: i for i, g in enumerate(G)}
X, vid, faces, nv, ng, W, rel = kc.build_cover_data()   # darts indexed in the same psl2(7) order
edges = sorted({(min(d, X[d]), max(d, X[d])) for d in range(len(X))})
eid = {e: k for k, e in enumerate(edges)}

def left(h, d): return idx[mul(h, G[d], p)]

def orbit_edges(gens):
    H = {(1, 0, 0, 1)}; st = [(1, 0, 0, 1)]
    while st:
        a = st.pop()
        for g in gens:
            b = mul(a, g, p)
            if b not in H: H.add(b); st.append(b)
    seen = set(); orbits = []
    for e in edges:
        if e in seen: continue
        orb = set()
        for h in H:
            a, b = left(h, e[0]), left(h, e[1]); orb.add((min(a, b), max(a, b)))
        seen |= orb; orbits.append(sorted(orb))
    return len(H), orbits

def voltages(n, rng):
    assign = {g: np.arange(n) for g in range(ng)}
    for g in (0, 5): assign[g] = rng.permutation(n)
    def val(word):
        q = np.arange(n)
        for g, e in word:
            s = assign[g] if e == 1 else np.argsort(assign[g]); q = s[q]
        return q
    return {d: val(W[d]) for d in range(len(X))}

def graph(n, V, B):
    tau = np.roll(np.arange(n), -1)  # i -> i+1
    E = set()
    for (d, dx) in edges:
        pm = V[d]
        if (d, dx) in B: pm = tau[pm]
        u, v = vid[d], vid[dx]
        for i in range(n): E.add((min(u * n + i, v * n + pm[i]), max(u * n + i, v * n + pm[i])))
    return nv * n, sorted(E)

def closed_fraction(N, E, n):
    A = np.zeros((N, N))
    for a, b in E: A[a, b] = A[b, a] = 1
    return np.trace(A @ A @ A) / 6 / (56 * n)

if __name__ == '__main__':
    els = {k: next(g for g in G if order(g, p) == k) for k in (2, 3, 4, 7)}
    out = []
    for n in (16, 64):
        for s in range(2):
            V = voltages(n, np.random.default_rng(100 + s))
            N, E = graph(n, V, set()); r0 = rh_test(N, E)
            base = dict(n=n, seed=s, B='none', f=0, max_ratio=r0['max_ratio'], viol=r0['frac_violators'])
            print(json.dumps(base), flush=True); out.append(base)
            for k, h in els.items():
                Hn, orbits = orbit_edges([h])
                # one orbit, and union of the first m orbits, to vary density
                sizes = sorted({len(o) for o in orbits})
                for m in (1, 2, 4):
                    B = set(itertools.chain(*orbits[:m]))
                    N, E = graph(n, V, B); r = rh_test(N, E)
                    cf = closed_fraction(N, E, n)
                    gauge = abs(r['max_ratio'] - r0['max_ratio']) < 1e-9 and cf > 0.999
                    row = dict(n=n, seed=s, H_order=Hn, orbits=m, f=round(len(B) / 84, 4), closed=round(cf, 3),
                               max_ratio=round(r['max_ratio'], 3), viol=round(r['frac_violators'], 4), gauge=bool(gauge))
                    print(json.dumps(row), flush=True); out.append(row)
            json.dump(out, open('crystal_results.json', 'w'), indent=1)
