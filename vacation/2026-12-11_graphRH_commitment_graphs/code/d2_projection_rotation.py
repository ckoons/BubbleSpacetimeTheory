"""D2 (pre-registered 2026-12-11 15:02): masses = circulant (2D vector rotated by delta, projected on three 120-degree
substrate axes); mixing = out-of-plane tilt. D2-strict (|b|^2 = a^2/2 per sector) fails by construction (eigenvalues are
tilt-invariant and quark Q != 2/3). D2-relaxed: masses fitted exactly per sector; CKM from ONE relative tilt
(angle tau about an axis at direction psi in the plane perpendicular to (1,1,1)): 2 parameters vs 4 observables
(|Vus|, |Vcb|, |Vub|, J). Convention fixed in advance: n = (0,1,2) <-> (heavy, light, middle), as for leptons.
PASS: all four within 10%. Masses: PDG, light quarks at 2 GeV MS-bar, c,b at their own scale, t pole."""
import numpy as np, json
from scipy.optimize import minimize
w = np.exp(2j * np.pi / 3)
F = np.array([[w ** (j * k) for k in range(3)] for j in range(3)]) / np.sqrt(3)   # columns = eigenvectors of C
def rot(axis, ang):
    axis = axis / np.linalg.norm(axis); K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
d1 = np.array([1, -1, 0]) / np.sqrt(2); d2v = np.array([1, 1, -2]) / np.sqrt(6)
# mass order per sector, mapped to n: (heavy, light, middle) -> n = 0, 1, 2 ; generations listed light->heavy
order = {'light': 1, 'middle': 2, 'heavy': 0}
def ckm(tau, psi):
    ax = np.cos(psi) * d1 + np.sin(psi) * d2v
    R = rot(ax, tau)
    gen_n = [order['light'], order['middle'], order['heavy']]   # generation 1,2,3 -> n
    V = np.array([[np.vdot(F[:, gen_n[i]], R @ F[:, gen_n[j]]) for j in range(3)] for i in range(3)])
    return V
target = dict(Vus=0.22431, Vcb=0.04100, Vub=0.00382, J=3.08e-5)
def obs(V):
    J = np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1]))
    return dict(Vus=abs(V[0, 1]), Vcb=abs(V[1, 2]), Vub=abs(V[0, 2]), J=abs(J))
def loss(p):
    o = obs(ckm(*p)); return sum(np.log(o[k] / target[k]) ** 2 for k in target)
best = None
for t0 in np.linspace(0.01, 1.5, 30):
    for p0 in np.linspace(0, np.pi, 24):
        r = minimize(loss, [t0, p0], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-14, maxiter=4000))
        if best is None or r.fun < best.fun: best = r
o = obs(ckm(*best.x))
res = {k: dict(model=float(o[k]), target=target[k], rel_err=float(o[k] / target[k] - 1)) for k in target}
unitary_check = float(np.abs(ckm(*best.x) @ ckm(*best.x).conj().T - np.eye(3)).max())
print(json.dumps(dict(tau_rad=float(best.x[0]), psi_rad=float(best.x[1] % np.pi), loss=float(best.fun),
                      results=res, PASS=all(abs(v['rel_err']) < 0.10 for v in res.values()), unitarity_err=unitary_check), indent=1))
