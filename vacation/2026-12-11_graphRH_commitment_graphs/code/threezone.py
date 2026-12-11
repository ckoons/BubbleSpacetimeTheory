import json, numpy as np
from collections import deque
import klein_covers as kc
from ihara_torus import rh_test

X, vid, fid, faces, nv = kc.klein_darts(13)
fverts = [tuple(vid[d] for d in f) for f in faces]
bedges = sorted({(min(vid[d], vid[X[d]]), max(vid[d], vid[X[d]])) for d in range(len(X))})
nbr = {v: set() for v in range(nv)}
for a, b in bedges: nbr[a].add(b); nbr[b].add(a)
dist = [-1] * nv; dist[0] = 0; q = deque([0])
while q:
    v = q.popleft()
    for w in nbr[v]:
        if dist[w] < 0: dist[w] = dist[v] + 1; q.append(w)
edge_faces = {}
for k, f in enumerate(fverts):
    for i in range(3):
        e = tuple(sorted((f[i], f[(i + 1) % 3]))); edge_faces.setdefault(e, []).append(k)
vert_faces = {v: [] for v in range(nv)}
for k, f in enumerate(fverts):
    for v in f: vert_faces[v].append(k)

def build(q2, q1, P, rng):
    E = set(bedges); nid = nv
    mid = {}
    for k, f in enumerate(fverts):
        if rng.random() < q2:
            mid[k] = nid; nid += 1
            contacts = list(f)
            slip = P is not None and min(dist[v] for v in f) % P == 0
            if slip:  # irregular fit: trade one pocket contact for the next base commitment outside the pocket
                outs = sorted(set().union(*(nbr[v] for v in f)) - set(f))
                contacts[rng.integers(3)] = outs[rng.integers(len(outs))]
            for v in set(contacts): E.add((min(v, mid[k]), max(v, mid[k])))
    for e, fs in edge_faces.items():
        if len(fs) == 2 and fs[0] in mid and fs[1] in mid:
            a, b = mid[fs[0]], mid[fs[1]]; E.add((min(a, b), max(a, b)))
    ntop = 0
    for v in range(nv):
        if rng.random() < q1:
            ring = [mid[k] for k in vert_faces[v] if k in mid]
            if len(ring) < 2: continue
            if P is not None and dist[v] % P == 0 and len(ring) > 2:
                ring.pop(rng.integers(len(ring)))
            t = nid; nid += 1; ntop += 1
            for m in ring: E.add((min(m, t), max(m, t)))
    return nid, sorted(E), len(mid), ntop

if __name__ == '__main__':
    r0 = rh_test(nv, bedges)
    print(json.dumps(dict(kind='base_alone', V=nv, viol=round(r0['frac_violators'], 4), max_ratio=round(r0['max_ratio'], 4))), flush=True)
    out = []
    for q2 in (0.6, 0.8, 0.9):
        for q1 in (0.2, 0.4):
            for P in (None, 2, 3, 4, 6):
                for s in range(2):
                    N, E, nm, nt = build(q2, q1, P, np.random.default_rng(7 + s))
                    r = rh_test(N, E)
                    row = dict(q2=q2, q1=q1, P=P, seed=s, V=r['V'], mid=nm, top=nt, rho=round(r['rho'], 3),
                               viol=round(r['frac_violators'], 4), max_ratio=round(r['max_ratio'], 4))
                    print(json.dumps(row), flush=True); out.append(row)
    json.dump(out, open('threezone_results.json', 'w'), indent=1)
