"""Symmetric lossless reciprocal three-port (PREREG_symmetric_Y_junction_2026-12-19.md)."""
import numpy as np
I, J = np.eye(3), np.ones((3, 3))
# S = aI + b(J-I) has eigenvalue l0 = a + 2b on (1,1,1) and l1 = a - b (twice). Unitary <=> |l0| = |l1| = 1.
best_a, rows = 1.0, []
for phi0 in np.linspace(0, 2 * np.pi, 721):
    for phi1 in np.linspace(0, 2 * np.pi, 721):
        l0, l1 = np.exp(1j * phi0), np.exp(1j * phi1)
        a, b = (l0 + 2 * l1) / 3, (l0 - l1) / 3
        best_a = min(best_a, abs(a))
S_min = lambda: None
# exact extremes
l0, l1 = 1, -1
a, b = (l0 + 2 * l1) / 3, (l0 - l1) / 3
S = a * I + b * (J - I)
print("1. min |a| over the scan:", round(best_a, 6), " (exact at l0 = -l1: |a| = 1/3, |b| = 2/3)")
print("   check unitary:", np.allclose(S.conj().T @ S, I), " symmetric:", np.allclose(S, S.T), " powers:", np.round(np.abs(S[:, 0])**2, 6))
d = 2 * np.pi / 3
l0, l1 = 1, np.exp(1j * d)
a, b = (l0 + 2 * l1) / 3, (l0 - l1) / 3
S120 = a * I + b * (J - I)
print("2. eigenphase difference 120 deg -> |a| =", round(abs(a), 6), "|b| =", round(abs(b), 6), " unitary:", np.allclose(S120.conj().T @ S120, I))
# 3. output of one excitation into port 1: amplitudes S[:,0] on single-excitation basis |100>,|010>,|001>
for name, M in (("max-transmission", S), ("equal-split 120", S120)):
    amp = M[:, 0]
    T = np.zeros((2, 2, 2), complex)
    T[1, 0, 0], T[0, 1, 0], T[0, 0, 1] = amp
    # local diagonal rescalings on each leg: leg k basis e1 -> e1 / amp_k makes every coefficient 1
    D = [np.diag([1, 1 / amp[k]]) for k in range(3)]
    U = np.einsum('ia,jb,kc,abc->ijk', D[0], D[1], D[2], T)
    W = np.zeros((2, 2, 2)); W[1, 0, 0] = W[0, 1, 0] = W[0, 0, 1] = 1
    print(f"3. {name}: all amplitudes nonzero: {np.all(np.abs(amp) > 1e-12)}; equals W after local rescaling: {np.allclose(U, W)}")
h = lambda p: -p*np.log2(p) - (1-p)*np.log2(1-p)
print(f"   shared-bit content h(1/3) = {h(1/3):.6f} bits (standard W value); loss vs shared bit = {1-h(1/3):.6f} bits")
