"""Settling-radius test (pre-registered in note Sec. 10).
2D soft disks, diameter 1, harmonic overlap, periodic x, fixed bottom row,
hex bed + loose top layer, weak downward compaction. Insert one disk, relax
with FIRE, measure contact-change radius R_c and displacement profile."""
import numpy as np, sys

W = 24            # periodic width (integer -> hex rows commensurate)
LAYERS = 8        # mobile packed layers above the fixed row
LOOSE_FILL = 0.5  # fraction of loose-layer sites occupied
F_DOWN = 1e-3     # compaction force per disk
H = np.sqrt(3) / 2
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def build():
    pos, fixed = [], []
    for j in range(LAYERS + 1):
        off = 0.5 * (j % 2)
        for i in range(W):
            pos.append((i + off, j * H)); fixed.append(j == 0)
    j = LAYERS + 1; off = 0.5 * (j % 2)
    for i in range(W):
        if rng.random() < LOOSE_FILL:
            pos.append((i + off + rng.uniform(-0.2, 0.2), j * H + 0.3)); fixed.append(False)
    return np.array(pos, float), np.array(fixed)

def forces(p):
    d = p[:, None, :] - p[None, :, :]
    d[..., 0] -= W * np.round(d[..., 0] / W)
    r = np.linalg.norm(d, axis=-1); np.fill_diagonal(r, 2.0)
    ov = np.clip(1.0 - r, 0, None)
    f = ((ov / r)[..., None] * d).sum(1)
    f[:, 1] -= F_DOWN
    return f, r

def relax(p, fixed, steps=60000, tol=1e-9):
    v = np.zeros_like(p); dt, a = 0.05, 0.1; npos = 0
    for _ in range(steps):
        f, _ = forces(p); f[fixed] = 0
        if np.abs(f).max() < tol: break
        P = (f * v).sum()
        fn = np.linalg.norm(f); vn = np.linalg.norm(v)
        v = (1 - a) * v + a * (f / (fn + 1e-30)) * vn
        if P > 0:
            npos += 1
            if npos > 5: dt = min(dt * 1.1, 0.2); a *= 0.99
        else:
            npos = 0; dt *= 0.5; v[:] = 0; a = 0.1
        v += f * dt; v[fixed] = 0; p = p + v * dt
        p[:, 0] %= W
    return p

def contacts(p):
    _, r = forces(p)
    return [frozenset(np.nonzero(r[i] < 1 + 1e-6)[0]) for i in range(len(p))]

p0, fixed = build()
p0 = relax(p0, fixed)
c0 = contacts(p0)
top = p0[:, 1].max()
results = []
for t in range(int(sys.argv[2]) if len(sys.argv) > 2 else 20):
    x = rng.uniform(0, W)
    p = np.vstack([p0, [x, top + 1.2]]); fx = np.append(fixed, False)
    p = relax(p, fx)
    new = p[-1]
    c1 = contacts(p)
    d = p[:-1] - new; d[:, 0] -= W * np.round(d[:, 0] / W)
    dist = np.linalg.norm(d, axis=1)
    disp = np.linalg.norm(((p[:-1] - p0 + W / 2) % W - W / 2) * [1, 0] + (p[:-1] - p0) * [0, 1], axis=1)
    changed = [i for i in range(len(p0)) if (c1[i] - {len(p0)}) != c0[i]]
    Rc = dist[changed].max() if changed else 0.0
    # displacement profile: max displacement beyond radius r, relative to overall max
    dmax = disp.max() + 1e-30
    beyond = disp[dist > np.sqrt(7)].max() / dmax
    results.append((Rc, len(changed), beyond))
    print(f"trial {t:2d}: R_c={Rc:6.3f}  n_changed={len(changed):3d}  disp_beyond_sqrt7/max={beyond:.4f}")
R = np.array(results)
print(f"P1: R_c <= sqrt7 in {np.mean(R[:,0] <= np.sqrt(7))*100:.0f}% of trials (need >=90%)")
print(f"P2: disp beyond sqrt7 < 1% of max in {np.mean(R[:,2] < 0.01)*100:.0f}% of trials")
