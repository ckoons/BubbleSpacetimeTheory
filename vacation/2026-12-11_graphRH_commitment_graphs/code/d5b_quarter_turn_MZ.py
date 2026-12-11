"""D5b (POST-HOC, disclosed 2026-12-11 15:24): as D5 but phases quantized to powers of i {0, 90, 180, 270 deg}, 16 combinations. Casey: rotate by i = 90 deg into the next dimension.
Each sector's mass matrix is real symmetric [[0,A,0],[A,B,C],[0,C,D]] (gen1 only touches gen2; no 1-3 coupling; gens 2,3
self-couple), dressed by phases. CKM depends on two relative phases (phi1, phi2), QUANTIZED to third-turns {0, +-120 deg}
(9 combinations, ALL reported). Free: D_u, D_d (one self-term per sector); A, B, C follow from the masses
(eigenvalues -m1, m2, m3). 2 free vs 4 observables (|Vus|, |Vcb|, |Vub|, J). PASS: some combination within 10% on all four.
Masses (MeV): u 2.16, c 1270, t 172690; d 4.67, s 93.4, b 4180 (PDG; mixed scales, a stated caveat)."""
import numpy as np, itertools, json
from scipy.optimize import minimize
mu = (1.23, 620., 168260.); md = (2.67, 53.16, 2839.)  # Huang & Zhou 2020, all at M_Z (MS-bar)
T = dict(Vus=0.22431, Vcb=0.04100, Vub=0.00382, J=3.08e-5)
def texture(m, x):
    l1, l2, l3 = -m[0], m[1], m[2]; D = x * m[2]
    S = l1 + l2 + l3; e2 = l1 * l2 + l1 * l3 + l2 * l3; P3 = l1 * l2 * l3
    B = S - D; A2 = -P3 / D; C2 = B * D - A2 - e2
    if A2 <= 0 or C2 < 0: return None
    M = np.array([[0, np.sqrt(A2), 0], [np.sqrt(A2), B, np.sqrt(C2)], [0, np.sqrt(C2), D]])
    w, O = np.linalg.eigh(M); idx = np.argsort(np.abs(w)); return O[:, idx]
def ckm(xu, xd, p1, p2):
    Ou, Od = texture(mu, xu), texture(md, xd)
    if Ou is None or Od is None: return None
    P = np.diag([1, np.exp(1j * p1), np.exp(1j * (p1 + p2))])
    return Ou.T @ P @ Od
def obs(V):
    return dict(Vus=abs(V[0, 1]), Vcb=abs(V[1, 2]), Vub=abs(V[0, 2]), J=abs(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))))
def loss(p, p1, p2):
    xu, xd = p
    if not (0 < xu <= 1 and 0 < xd <= 1): return 1e6
    V = ckm(xu, xd, p1, p2)
    if V is None: return 1e6
    o = obs(V); return sum(np.log(max(o[k], 1e-30) / T[k]) ** 2 for k in T)
third = [0.0, np.pi / 2, np.pi, -np.pi / 2]  # D5b: powers of i (post-hoc, disclosed)
rows = []
for p1, p2 in itertools.product(third, third):
    best = None
    for xu0 in np.linspace(0.3, 0.999, 15):
        for xd0 in np.linspace(0.3, 0.999, 15):
            r = minimize(loss, [xu0, xd0], args=(p1, p2), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=3000))
            if best is None or r.fun < best.fun: best = r
    V = ckm(*best.x, p1, p2); o = obs(V)
    rel = {k: float(o[k] / T[k] - 1) for k in T}
    rows.append(dict(phi1_deg=round(np.degrees(p1)), phi2_deg=round(np.degrees(p2)), xu=float(best.x[0]), xd=float(best.x[1]),
                     rel_err=rel, PASS=all(abs(v) < 0.10 for v in rel.values())))
for r in rows:
    print(f"phi=({r['phi1_deg']:>4},{r['phi2_deg']:>4})  xu={r['xu']:.4f} xd={r['xd']:.4f}  " + "  ".join(f"{k}:{v:+.3f}" for k, v in r['rel_err'].items()) + ("  PASS" if r['PASS'] else ""))
json.dump(rows, open('d5b_MZ_results.json', 'w'), indent=1)
