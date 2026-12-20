"""PREREG_affine_136_channel_loss_2026-12-20: compute D = log2(136) - H(w)."""
import mpmath as mp
mp.mp.dps = 30
p = 137
# primitive root mod 137
def is_prim(g):
    n = p - 1
    for q in (2, 17):
        if pow(g, n // q, p) == 1:
            return False
    return True
g = next(a for a in range(2, p) if is_prim(a))
log = {pow(g, k, p): k for k in range(p - 1)}  # discrete log
weights, mags = [], []
for j in range(p - 1):  # multiplicative character chi_j(g^k) = e^(2 pi i j k / 136)
    s = mp.mpc(0)
    for x in range(1, p):
        # g(chi-bar) = sum_x conj(chi_j(x)) e^(2 pi i x / p)
        s += mp.expjpi(-2 * mp.mpf(j * log[x]) / (p - 1)) * mp.expjpi(2 * mp.mpf(x) / p)
    mags.append(abs(s))
    weights.append(abs(s) ** 2 / mp.mpf(p - 1) ** 2)
print("primitive root", g)
print("g_0 =", mp.nstr(mags[0], 12), "(expect 1)")
print("max | |g_j| - sqrt(137) | over j>0:", mp.nstr(max(abs(m - mp.sqrt(p)) for m in mags[1:]), 5))
print("Parseval sum w =", mp.nstr(sum(weights), 25))
H = -sum(w * mp.log(w, 2) for w in weights)
D = mp.log(p - 1, 2) - H
target = 1 - (-(mp.mpf(1) / 3) * mp.log(mp.mpf(1) / 3, 2) - (mp.mpf(2) / 3) * mp.log(mp.mpf(2) / 3, 2))
print("H =", mp.nstr(H, 15))
print("R1  D  =", mp.nstr(D, 15), " ratio to target", mp.nstr(D / target, 8))
print("R2  3D =", mp.nstr(3 * D, 15), " ratio to target", mp.nstr(3 * D / target, 8))
print("target =", mp.nstr(target, 15))
for name, v in (("R1", D), ("R2", 3 * D)):
    print(name, "PASS" if abs(v / target - 1) < 0.01 else "FAIL")
