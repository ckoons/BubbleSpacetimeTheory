"""Settling-radius test v2 (pre-registered in note Sec. 10.2). No global force.
Single pushed commits (S1) and simultaneous-vs-sequential pairs (P1, P2)."""
import numpy as np, sys
from scipy.spatial import Delaunay

W, LAYERS, FILL = 40, 4, 0.5
H = np.sqrt(3) / 2
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(SEED)
YL = (LAYERS + 1) * H  # loose-layer height

def build():
    pos, fixed = [], []
    for j in range(LAYERS + 1):
        off = 0.5 * (j % 2)
        for i in range(W):
            pos.append((i + off, j * H)); fixed.append(j == 0)
    off = 0.5 * ((LAYERS + 1) % 2)
    for i in range(W):
        if rng.random() < FILL:
            pos.append((i + off, YL)); fixed.append(False)
    return np.array(pos, float), np.array(fixed)

def forces(p):
    d = p[:, None, :] - p[None, :, :]
    d[..., 0] -= W * np.round(d[..., 0] / W)
    r = np.linalg.norm(d, axis=-1); np.fill_diagonal(r, 2.0)
    ov = np.clip(1.0 - r, 0, None)
    return ((ov / r)[..., None] * d).sum(1)

def relax(p, fixed, steps=200000, tol=1e-10):
    p = p.copy(); v = np.zeros_like(p); dt, a, npos = 0.05, 0.1, 0
    for _ in range(steps):
        f = forces(p); f[fixed] = 0
        if np.abs(f).max() < tol: break
        P = (f * v).sum(); fn = np.linalg.norm(f); vn = np.linalg.norm(v)
        v = (1 - a) * v + a * f / (fn + 1e-30) * vn
        if P > 0:
            npos += 1
            if npos > 5: dt = min(dt * 1.1, 0.2); a *= 0.99
        else:
            npos = 0; dt *= 0.5; v[:] = 0; a = 0.1
        v += f * dt; v[fixed] = 0; p += v * dt
    return p

def neighbors(p):
    n = len(p)
    P = np.vstack([p + [-W, 0], p, p + [W, 0]])
    tri = Delaunay(P).simplices
    edges = set()
    for s in tri:
        for a, b in ((s[0], s[1]), (s[1], s[2]), (s[0], s[2])):
            if n <= a < 2 * n or n <= b < 2 * n:
                if a % n != b % n: edges.add(frozenset((a % n, b % n)))
    return edges

def wrapd(a, b):
    d = a - b; d[..., 0] -= W * np.round(d[..., 0] / W); return d

def swaps(p0, p1, e0, e1):
    """Non-marginal changed edges -> their endpoint indices."""
    disp = np.linalg.norm(wrapd(p1, p0), axis=1)
    out, marg = [], 0
    for e in e0 ^ e1:
        i, j = tuple(e)
        if disp[i] < 1e-4 and disp[j] < 1e-4: marg += 1
        else: out += [i, j]
    return out, marg

def insert(p, fixed, xs):
    q = np.vstack([p] + [[[x % W, YL]] for x in xs])
    return q, np.append(fixed, [False] * len(xs))

p0, fx0 = build(); p0 = relax(p0, fx0); e0 = neighbors(p0)
n0 = len(p0)
# keep insertions away from pocket centres so they overlap
def rand_x():
    off = 0.5 * ((LAYERS + 1) % 2)
    return np.floor(rng.uniform(0, W)) + off + rng.choice([-1, 1]) * rng.uniform(0.25, 0.45)

print("== S1 single commits")
s1 = []
for t in range(20):
    x = rand_x(); q, fx = insert(p0, fx0, [x]); q = relax(q, fx)
    e1 = neighbors(q[:n0])  # topology among pre-existing disks
    ch, marg = swaps(p0, q[:n0], e0, e1)
    dist = np.linalg.norm(wrapd(q[:n0], q[n0]), axis=1)
    R = dist[ch].max() if ch else 0.0
    lat = np.abs(wrapd(q[:n0], p0)[:, 0])
    far = dist > np.sqrt(7)
    s1.append(R <= np.sqrt(7))
    print(f"t{t:2d} x={x:6.2f} swapR={R:5.2f} swaps={len(ch)//2:2d} marginal={marg:2d} "
          f"maxlat near={lat[~far].max():.3f} far={lat[far].max():.2e}")
print(f"S1: {np.mean(s1)*100:.0f}% within sqrt7 (need >=90%)")

print("== pairs: simultaneous vs sequential")
res = {}
for d in [2, 3, 4, 5, 6, 7, 8, 10, 12]:
    diffs = []
    for t in range(6):
        xa = rand_x(); xb = xa + d
        qs, fx = insert(p0, fx0, [xa, xb]); qs = relax(qs, fx)
        qa, fa = insert(p0, fx0, [xa]); qa = relax(qa, fa)
        qq, fq = insert(qa, fa, [xb]); qq = relax(qq, fq)
        diffs.append(np.linalg.norm(wrapd(qs, qq), axis=1).max())
    res[d] = diffs
    print(f"d={d:2d}: max|sim-seq| = " + " ".join(f"{x:.1e}" for x in diffs))
far = [x for d in [6, 7, 8, 10, 12] for x in res[d]]
near = [x for d in [2, 3, 4, 5] for x in res[d]]
print(f"P1: far pairs with diff<1e-6: {np.mean(np.array(far)<1e-6)*100:.0f}% (need >=90%)")
print(f"P2: near pairs with diff>1e-6: {np.mean(np.array(near)>1e-6)*100:.0f}%")
