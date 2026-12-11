"""PREREG (ii-b) / forced case: closed {3,7} surfaces (every commitment has 7 contacts).
Hurwitz maps from PSL(2,p): darts = group elements, vertex rotation r = x*y (order 7), edge flip x (order 2),
faces g -> g*y (order 3). p = 7 gives the Klein quartic (genus 3, 24 vertices).
Comparison: random 7-regular graph lifts (n-sheeted) of the Klein graph (known near-Ramanujan; Friedman, Bordenave)."""
import itertools, json, math, sys
import numpy as np
from ihara_torus import rh_test

def psl2(p):
    els = {}
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a * d - b * c) % p == 1:
            m = (a, b, c, d); mm = tuple((-x) % p for x in m)
            key = min(m, mm); els[key] = True
    return list(els)

def mul(m, n, p):
    a, b, c, d = m; e, f, g, h = n
    r = ((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)
    rr = tuple((-x) % p for x in r)
    return min(r, rr)

def order(m, p):
    I = (1, 0, 0, 1); k, x = 1, m
    while x != I:
        x = mul(x, m, p); k += 1
        if k > 1000: return None
    return k

def hurwitz_map(p):
    G = psl2(p); idx = {g: i for i, g in enumerate(G)}
    inv2 = [g for g in G if order(g, p) == 2]
    inv3 = [g for g in G if order(g, p) == 3]
    for x in inv2:
        for y in inv3:
            r = mul(x, y, p)
            if order(r, p) != 7: continue
            # check generation: orbit of identity under right mult by x, y covers G
            seen = {(1, 0, 0, 1)}; stack = [(1, 0, 0, 1)]
            while stack:
                g = stack.pop()
                for s in (x, y):
                    h = mul(g, s, p)
                    if h not in seen: seen.add(h); stack.append(h)
            if len(seen) != len(G): continue
            # vertices = orbits under right mult by r
            vid = {}; nv = 0
            for g in G:
                if g in vid: continue
                h = g
                for _ in range(7): vid[h] = nv; h = mul(h, r, p)
                nv += 1
            E = set(); multi = 0
            for g in G:
                a, b = vid[g], vid[mul(g, x, p)]
                if a == b: multi += 1
                E.add((min(a, b), max(a, b)))
            nf = len(G) // 3; ne = len(G) // 2
            chi = nv - ne + nf
            return {'p': p, 'V': nv, 'E_darts/2': ne, 'F': nf, 'genus': (2 - chi) // 2,
                    'simple_edges': len(E), 'loops': multi, 'Elist': sorted(E), 'aut_order': len(G)}
    return None

def random_lift(Elist, V, n, rng):
    E = []
    for (a, b) in Elist:
        perm = rng.permutation(n)
        for i in range(n): E.append((a * n + i, b * n + perm[i]))
    E = [(min(u, v), max(u, v)) for u, v in E]
    return V * n, E

if __name__ == '__main__':
    out = []
    klein = None
    for p in (7, 13, 29):
        m = hurwitz_map(p)
        r = rh_test(m['V'], m['Elist'])
        m.update({k: r[k] for k in ('rho', 'frac_violators', 'n_violators', 'max_ratio', 'deg_hist')})
        if p == 7: klein = m
        print(json.dumps({k: v for k, v in m.items() if k != 'Elist'}), flush=True)
        out.append({k: v for k, v in m.items() if k != 'Elist'})
    rng = np.random.default_rng(0)
    for n in (2, 8, 32, 64):
        for s in range(3):
            V, E = random_lift(klein['Elist'], klein['V'], n, rng)
            if len(set(E)) < len(E): continue  # skip multigraph lifts
            r = rh_test(V, E); r.update(kind='random_lift', n=n, seed=s)
            print(json.dumps({k: r[k] for k in ('kind', 'n', 'seed', 'V', 'rho', 'frac_violators', 'n_violators', 'max_ratio')}), flush=True)
            out.append({k: v for k, v in r.items()})
    json.dump(out, open('ihara_klein_results.json', 'w'), indent=1, default=str)
