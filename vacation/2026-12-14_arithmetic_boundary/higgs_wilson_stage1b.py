"""Stage 1b per PREREG_higgs_wilson_line amendment H7 (frozen 10:03 2026-12-16 before this code).
Gauss-sum (Vernier 136/137) frustration on the flat 136-circle."""
import numpy as np

p, gen = 137, 3
log = {pow(gen, k, p): k for k in range(p - 1)}
x = np.arange(1, p)
lx = np.array([log[v] for v in x])
add = np.exp(2j * np.pi * x / p)
J = np.arange(p - 1)
g = np.array([np.sum(np.exp(-2j * np.pi * j * lx / (p - 1)) * add) for j in J])   # g(chi_j-bar)
w_matter = np.abs(g) ** 2 / (p - 1) ** 2
phi = np.angle(g)
assert abs(w_matter.sum() - 1) < 1e-9, w_matter.sum()

def F(m):
    m = np.abs(m); out = np.zeros_like(m); nz = m > 1e-15
    out[nz] = m[nz] ** 4 * (np.log(m[nz] ** 2) - 1.5); return out

def V(theta, Nf, use_phase=True):
    mg = 2 * np.sin(np.pi * (J + theta / (2 * np.pi)) / (p - 1))
    vg = 6 * F(mg).sum() / (p - 1) * (p - 1)                     # bosonic gauge channels, weight 6 each mode
    ph = phi if use_phase else np.zeros_like(phi)
    mm = 2 * np.sin(np.pi * (J + (theta + ph + np.pi) / (2 * np.pi)) / (p - 1))
    vm = -8 * Nf * (w_matter * F(mm)).sum() * (p - 1)               # fermionic, channel weights |g|^2/136^2, normalised per mode
    return vg + vm

th = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
print(f"Parseval check sum|g|^2/136^2 = {w_matter.sum():.12f};  |g_j| for j!=0: min {np.abs(g[1:]).min():.6f} max {np.abs(g[1:]).max():.6f} (sqrt137 = {np.sqrt(137):.6f}); g_0 = {g[0].real:+.3f}")
for Nf, use in [(3, False), (12, False), (3, True), (12, True)]:
    vals = np.array([V(t, Nf, use) for t in th])
    i = int(np.argmin(vals)); tag = "CONTROL (phases off)" if not use else ("PRIMARY" if Nf == 3 else "")
    print(f"N_f={Nf:2d} phases={'on ' if use else 'off'}: theta_min/pi = {th[i]/np.pi:.4f}   (V range {vals.max()-vals.min():.3e})  {tag}")
