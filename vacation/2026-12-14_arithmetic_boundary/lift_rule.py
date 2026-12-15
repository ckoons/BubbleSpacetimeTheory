"""Lift rule per PREREG_lift_rule_2026-12-15.md (frozen before this code).
Circle (ring-137) vs sphere (Thomson-137, cotangent Laplacian), energy and amplitude measures."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.linalg import eigh
from scipy.optimize import minimize

N = 137
rng = np.random.default_rng(137)

# ---------- circle ----------
k = np.arange(1, N)
lam_c = 4 * np.sin(np.pi * k / N) ** 2                    # discrete ring Laplacian, unit spacing
dE_c = 1 - np.sqrt(lam_c[0]) / (2 * np.pi / N)            # lowest frequency vs continuum
A_c_disc = np.sum(1 / lam_c ** 2)
A_c_cont = N ** 4 / 720
dA_c = 1 - A_c_disc / A_c_cont

# ---------- Thomson-137 ----------
def energy_grad(x):
    p = x.reshape(N, 3)
    p = p / np.linalg.norm(p, axis=1, keepdims=True)
    d = p[:, None, :] - p[None, :, :]
    r = np.linalg.norm(d, axis=2) + np.eye(N)
    inv = 1 / r
    np.fill_diagonal(inv, 0)
    E = inv.sum() / 2
    g = -(d * (inv ** 3)[:, :, None]).sum(axis=1)
    # project gradient onto tangent plane (chain rule through normalisation, approximately)
    g = g - (g * p).sum(1, keepdims=True) * p
    return E, g.ravel()

best = []
for s in range(20):
    x0 = rng.normal(size=(N, 3))
    x0 /= np.linalg.norm(x0, axis=1, keepdims=True)
    res = minimize(energy_grad, x0.ravel(), jac=True, method="L-BFGS-B", options={"maxiter": 20000, "gtol": 1e-10})
    p = res.x.reshape(N, 3); p /= np.linalg.norm(p, axis=1, keepdims=True)
    E, _ = energy_grad(p.ravel())
    best.append((E, p))
best.sort(key=lambda t: t[0])
Emins = sorted(set(round(e, 6) for e, _ in best))

def sphere_measures(p):
    hull = ConvexHull(p)
    T = hull.simplices
    L = np.zeros((N, N)); M = np.zeros(N)
    for tri in T:
        P = p[tri]
        area = 0.5 * np.linalg.norm(np.cross(P[1] - P[0], P[2] - P[0]))
        M[tri] += area / 3
        for i in range(3):
            a, b, c = tri[i], tri[(i + 1) % 3], tri[(i + 2) % 3]
            u, v = p[b] - p[a], p[c] - p[a]
            cot = np.dot(u, v) / np.linalg.norm(np.cross(u, v))
            L[b, c] -= cot / 2; L[c, b] -= cot / 2
            L[b, b] += cot / 2; L[c, c] += cot / 2
    M *= 4 * np.pi / M.sum()                              # total area 4 pi (unit sphere)
    w = eigh(L, np.diag(M), eigvals_only=True)
    w = np.sort(w)[1:]                                    # drop the zero mode
    dE = 1 - np.sqrt(w[:3].mean()) / np.sqrt(2.0)         # l = 1 triplet vs continuum sqrt(2)
    dA = 1 - np.sum(1 / w ** 2) / 1.0                     # continuum A = 1 exactly
    return dE, dA, w[:4], len(T)

rows = []
seen = set()
for E, p in best:
    key = round(E, 6)
    if key in seen: continue
    seen.add(key)
    dE_s, dA_s, w4, nt = sphere_measures(p)
    rows.append((E, dE_s, dA_s, w4, nt))

ppm = 1e6
print(f"circle control: dE = {ppm*dE_c:.3f} ppm (zeta(2)/N^2 = {ppm*np.pi**2/6/N**2:.3f}); dA = {ppm*dA_c:.1f} ppm (-10/N^2 = {-ppm*10/N**2:.1f})")
print(f"Thomson-137 distinct minima found: {len(rows)}; energies {[round(r[0],4) for r in rows]}")
for E, dE_s, dA_s, w4, nt in rows:
    FE = dE_s - dE_c; FA = dA_s - dA_c
    print(f"  E={E:.6f} faces={nt} lowest eig {np.round(w4,4)} | dE(S2)={ppm*dE_s:+.1f} ppm  F_E={ppm*FE:+.1f} ppm | dA(S2)={ppm*dA_s:+.1f} ppm  F_A={ppm*FA:+.1f} ppm")
print("target F = +241.8 ppm")
