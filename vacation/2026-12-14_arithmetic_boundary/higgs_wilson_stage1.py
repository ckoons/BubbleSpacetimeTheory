"""Stage 1a of PREREG_higgs_wilson_line (amendment H4, frozen 2026-12-16 09:20 before this code).
Flat circle K, lattice Coleman-Weinberg potential of the Wilson phase on N sites."""
import numpy as np

def F(m):
    m = np.abs(m)
    out = np.zeros_like(m)
    nz = m > 0
    out[nz] = m[nz] ** 4 * (np.log(m[nz] ** 2) - 1.5)
    return out

def V(theta, N, Nf):
    k = np.arange(N)
    tot = 0.0
    for q, twist, w, s in [(1.0, 0.0, 6, +1)] + [(0.5, np.pi, 8 * Nf, -1)]:   # gauge W±, fermion doublets
        for sign in (+1, -1):                                                 # the ± charge states
            phi = sign * q * theta / (2 * np.pi) + twist / (2 * np.pi)
            tot += s * (w / 2) * F(2 * np.sin(np.pi * (k + phi) / N)).sum()
    return tot

for N in (136, 137):
    for Nf in (0, 3, 12):
        ks = np.arange(N)
        vals = np.array([V(2 * np.pi * kk / N, N, Nf) for kk in ks])
        kmin = int(ks[np.argmin(vals)])
        depth = vals.max() - vals.min()
        tag = "PRIMARY" if (N == 136 and Nf == 3) else ("control" if Nf == 0 else "")
        print(f"N={N} N_f={Nf:2d}: k_min={kmin:3d}  theta_min/pi={2*kmin/N:.4f}  (V range {depth:.3e}) {tag}")
