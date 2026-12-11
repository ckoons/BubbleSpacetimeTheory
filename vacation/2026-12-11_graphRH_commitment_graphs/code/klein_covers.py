"""(1) Honest surface covers of the triangulated Klein quartic: voltage assignments with every face holonomy = id.
    Spanning tree (id voltages) + dual spanning tree (solved) + 2g leftover generators; the root face gives the
    surface relation. Handlebody covers: choose a g-subset of generators whose relation word freely reduces to
    empty when the others are set to id; assign them random permutations in S_n (image is free, generic covers).
    Also cyclic (abelian) covers as contrast.
(2) Search for an all-7 genus-2 triangulation (12 vertices, 84 darts) by backtracking on the edge involution x
    with r = standard 7-cycles, requiring faces phi = r o x of exact order 3, a simple graph, no loops."""
import itertools, json, sys, time, random
from collections import deque
import numpy as np
from ihara_klein import psl2, mul, order
from ihara_torus import rh_test

def klein_darts(p=7):
    G = psl2(p)
    for x in [g for g in G if order(g, p) == 2]:
        for y in [g for g in G if order(g, p) == 3]:
            r = mul(x, y, p)
            if order(r, p) == 7: break
        else: continue
        break
    idx = {g: i for i, g in enumerate(G)}
    X = [idx[mul(g, x, p)] for g in G]; Y = [idx[mul(g, y, p)] for g in G]; R = [idx[mul(g, r, p)] for g in G]
    vid = [-1] * len(G); nv = 0
    for i in range(len(G)):
        if vid[i] >= 0: continue
        j = i
        for _ in range(7): vid[j] = nv; j = R[j]
        nv += 1
    # dart i goes from vid[i] to vid[X[i]]; face orbits under Y
    fid = [-1] * len(G); faces = []
    for i in range(len(G)):
        if fid[i] >= 0: continue
        f = [i, Y[i], Y[Y[i]]]
        for d in f: fid[d] = len(faces)
        faces.append(f)
    return X, vid, fid, faces, nv

def free_reduce(word):
    st = []
    for s in word:
        if st and st[-1] == (s[0], -s[1]): st.pop()
        else: st.append(s)
    return st

def build_cover_data():
    X, vid, fid, faces, nv = klein_darts()
    fid_ = fid
    nd = len(X)
    # spanning tree on vertices
    tree = set(); seen = {0}; q = deque([0])
    adj = {}
    for d in range(nd): adj.setdefault(vid[d], []).append(d)
    while q:
        v = q.popleft()
        for d in adj[v]:
            w = vid[X[d]]
            if w not in seen: seen.add(w); tree.add(d); tree.add(X[d]); q.append(w)
    # dual tree over non-tree edges
    dual_parent = {0: None}; q = deque([0]); cotree = set()
    while q:
        f = q.popleft()
        for d in faces[f]:
            if d in tree: continue
            g = fid[X[d]]
            if g not in dual_parent:
                dual_parent[g] = d; cotree.add(d); cotree.add(X[d]); q.append(g)
    left = sorted({min(d, X[d]) for d in range(nd) if d not in tree and d not in cotree})
    gens = {d: k for k, d in enumerate(left)}
    # symbolic voltages: word lists of (gen, +-1)
    W = {}
    for d in range(nd):
        if d in tree: W[d] = []
    for d in left: W[d] = [(gens[d], 1)]; W[X[d]] = [(gens[d], -1)]
    inv = lambda w: [(a, -e) for a, e in reversed(w)]
    # solve faces from dual leaves to root: order faces by BFS depth descending
    depth = {0: 0}; order_f = [0]; q = deque([0])
    children = {}
    for g, d in dual_parent.items():
        if d is not None: children.setdefault(fid_[d], []).append(g)
    while q:
        f = q.popleft()
        for c in children.get(f, []): depth[c] = depth[f] + 1; order_f.append(c); q.append(c)
    for f in reversed(order_f[1:]):
        d_par = dual_parent[f]  # dart in parent face; X[d_par] lies in f
        e = X[d_par]
        ds = faces[f]; k = ds.index(e)
        rot = ds[k:] + ds[:k]   # e, a, b  with holonomy W[e] W[a] W[b] = id
        a, b = rot[1], rot[2]
        W[e] = inv(W[a] + W[b]); W[e] = free_reduce(W[e]); W[d_par] = inv(W[e])
    rel = free_reduce(sum((W[d] for d in faces[0]), []))
    return X, vid, faces, nv, len(left), W, rel

def lift(X, vid, nv, W, assign, n):
    def val(word):
        p = np.arange(n)
        for g, e in word:
            s = assign[g] if e == 1 else np.argsort(assign[g])
            p = s[p]
        return p
    E = set()
    for d in range(len(X)):
        if d > X[d]: continue
        pm = val(W[d]); u, v = vid[d], vid[X[d]]
        for i in range(n): E.add((min(u * n + i, v * n + pm[i]), max(u * n + i, v * n + pm[i])))
    return nv * n, sorted(E)

def check_faces(faces, W, assign, n):
    def val(word):
        p = np.arange(n)
        for g, e in word:
            s = assign[g] if e == 1 else np.argsort(assign[g]); p = s[p]
        return p
    return all(np.array_equal(val(sum((W[d] for d in f), [])), np.arange(n)) for f in faces)

def components(N, E):
    par = list(range(N))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, b in E: par[f(a)] = f(b)
    return len({f(i) for i in range(N)})

def search_genus2(time_limit=150, seed=0):
    rnd = random.Random(seed)
    V, D = 12, 84
    R = [7 * (d // 7) + (d % 7 + 1) % 7 for d in range(D)]
    Rinv = [7 * (d // 7) + (d % 7 - 1) % 7 for d in range(D)]
    vert = [d // 7 for d in range(D)]
    t0 = time.time()
    while time.time() - t0 < time_limit:
        x = [-1] * D; adjset = set(); trail = []
        def assign(a, b):
            if x[a] != -1 or x[b] != -1 or a == b or vert[a] == vert[b]: return False
            pr = (min(vert[a], vert[b]), max(vert[a], vert[b]))
            if pr in adjset: return False
            x[a] = b; x[b] = a; adjset.add(pr); trail.append((a, b, pr)); return True
        def propagate():
            changed = True
            while changed:
                changed = False
                for d in range(D):
                    # phi(d) = R[x[d]]; need phi^3 = id
                    if x[d] == -1: continue
                    p1 = R[x[d]]
                    if p1 == d: return False
                    if x[p1] == -1: continue
                    p2 = R[x[p1]]
                    if p2 == d: return False
                    need = Rinv[d]  # x[p2] must be Rinv[d] so that R[x[p2]] = d
                    if x[p2] == -1:
                        if not assign(p2, need): return False
                        changed = True
                    elif x[p2] != need: return False
            return True
        def undo(k):
            while len(trail) > k:
                a, b, pr = trail.pop(); x[a] = x[b] = -1; adjset.discard(pr)
        def bt(depth=0):
            if time.time() - t0 > time_limit: return False
            try: d = x.index(-1)
            except ValueError: return True
            cands = [e for e in range(D) if x[e] == -1 and vert[e] != vert[d]]
            rnd.shuffle(cands)
            for e in cands:
                k = len(trail)
                if assign(d, e) and propagate() and bt(depth + 1): return True
                undo(k)
            return False
        if bt(): return x, vert, R
    return None

if __name__ == '__main__':
    X, vid, faces, nv, ng, W, rel = build_cover_data()
    print('Klein: vertices', nv, 'faces', len(faces), 'leftover generators (2g)', ng, 'relation length', len(rel), flush=True)
    good = None
    for S in itertools.combinations(range(ng), ng // 2):
        if not free_reduce([s for s in rel if s[0] in S]):
            good = S; break
    good = (0, 5)  # largest mutually unlinked set in this basis (cyclic reduction); free rank-2 image
    print("generator subset", good, flush=True)
    rng = np.random.default_rng(1)
    out = []
    for n in (4, 16, 64):
        for s in range(3):
            assign = {g: np.arange(n) for g in range(ng)}
            for g in good: assign[g] = rng.permutation(n)
            ok = check_faces(faces, W, assign, n)
            N, E = lift(X, vid, nv, W, assign, n)
            r = rh_test(N, E)
            row = dict(kind='surface_cover_handlebody', n=n, seed=s, faces_close=bool(ok), components=components(N, E),
                       V=r['V'], frac_violators=r['frac_violators'], n_violators=r['n_violators'], max_ratio=r['max_ratio'], deg=r['deg_hist'])
            print(json.dumps(row), flush=True); out.append(row)
    for n in (4, 16, 64):
        assign = {g: np.arange(n) for g in range(ng)}
        assign[good[0]] = np.roll(np.arange(n), 1)
        ok = check_faces(faces, W, assign, n)
        N, E = lift(X, vid, nv, W, assign, n)
        r = rh_test(N, E)
        row = dict(kind='surface_cover_cyclic', n=n, faces_close=bool(ok), components=components(N, E), V=r['V'],
                   frac_violators=r['frac_violators'], n_violators=r['n_violators'], max_ratio=r['max_ratio'])
        print(json.dumps(row), flush=True); out.append(row)
    res = search_genus2(time_limit=float(sys.argv[1]) if len(sys.argv) > 1 else 150)
    if res is None:
        print('genus-2 all-7 search: NOT FOUND within time limit', flush=True); out.append({'genus2': 'not found'})
    else:
        x, vert, R = res
        E = sorted({(min(vert[d], vert[x[d]]), max(vert[d], vert[x[d]])) for d in range(84)})
        r = rh_test(12, E)
        row = dict(kind='genus2_all7', V=12, E=len(E), frac_violators=r['frac_violators'], n_violators=r['n_violators'],
                   max_ratio=r['max_ratio'], edges=E)
        print(json.dumps(row), flush=True); out.append(row)
    json.dump(out, open('klein_covers_results.json', 'w'), indent=1, default=str)
