import itertools, json, numpy as np
from collections import deque
import klein_covers as kc

def cover_data(p, root=0):
    X, vid, fid, faces, nv = kc.klein_darts(p); nd = len(X)
    adj = {}
    for d in range(nd): adj.setdefault(vid[d], []).append(d)
    tree = set(); seen = {root}; q = deque([root])
    while q:
        v = q.popleft()
        for d in adj[v]:
            w = vid[X[d]]
            if w not in seen: seen.add(w); tree.add(d); tree.add(X[d]); q.append(w)
    f0 = fid[adj[root][0]]
    dp = {f0: None}; q = deque([f0]); cot = set()
    while q:
        f = q.popleft()
        for d in faces[f]:
            if d in tree: continue
            g = fid[X[d]]
            if g not in dp: dp[g] = d; cot.add(d); cot.add(X[d]); q.append(g)
    left = sorted({min(d, X[d]) for d in range(nd) if d not in tree and d not in cot})
    gens = {d: k for k, d in enumerate(left)}
    W = {d: [] for d in tree}
    for d in left: W[d] = [(gens[d], 1)]; W[X[d]] = [(gens[d], -1)]
    inv = lambda w: [(a, -e) for a, e in reversed(w)]
    children = {}
    for g, d in dp.items():
        if d is not None: children.setdefault(fid[d], []).append(g)
    order = [f0]; q = deque([f0])
    while q:
        f = q.popleft()
        for c in children.get(f, []): order.append(c); q.append(c)
    for f in reversed(order[1:]):
        dpar = dp[f]; e = X[dpar]; ds = faces[f]; k = ds.index(e); rot = ds[k:] + ds[:k]
        W[e] = kc.free_reduce(inv(W[rot[1]] + W[rot[2]])); W[dpar] = inv(W[e])
    rel = kc.free_reduce(sum((W[d] for d in faces[f0]), []))
    def cyc(w):
        w = kc.free_reduce(w)
        while len(w) >= 2 and w[0] == (w[-1][0], -w[-1][1]): w = w[1:-1]
        return w
    ng = len(left); good = [0]
    for g in range(1, ng):  # greedy mutually-unlinked set
        S = set(good + [g])
        if not cyc([s for s in rel if s[0] in S]): good.append(g)
    return X, vid, faces, nv, ng, W, good

def build(p, n, seed, root):
    X, vid, faces, nv, ng, W, good = cover_data(p, root)
    rng = np.random.default_rng(seed)
    assign = {g: np.arange(n) for g in range(ng)}
    for g in good: assign[g] = rng.permutation(n)
    assert kc.check_faces(faces, W, assign, n)
    N, E = kc.lift(X, vid, nv, W, assign, n)
    return N, E, nv, len(good), ng
