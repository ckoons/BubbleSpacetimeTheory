"""Runs PREREG_muon_curvature_plus_koide_tau_2026-12-21.md."""
from math import pi, sqrt

me = 0.51099895          # MeV
mmu_meas = 105.6583755   # MeV
mtau, utau = 1776.86, 0.12


def koide_tau(m1, m2):
    s = sqrt(m1) + sqrt(m2)
    x = 2 * s + sqrt(6 * s * s - 3 * (m1 + m2))
    return x * x


mmu_rule = 3 * pi ** 4 / sqrt(2) * me
t_rule = koide_tau(me, mmu_rule)
t_ctrl = koide_tau(me, mmu_meas)
print(f"muon from rule: {mmu_rule:.4f} MeV (measured {mmu_meas}) off {(mmu_rule / mmu_meas - 1) * 100:+.4f}%")
print(f"TEST  tau from rule + Koide: {t_rule:.3f} MeV  vs {mtau} +/- {utau}: {(t_rule - mtau) / utau:+.1f} sigma")
print(f"control tau from measured muon + Koide: {t_ctrl:.3f} MeV  {(t_ctrl - mtau) / utau:+.1f} sigma")

# reverse: muon Koide needs given measured tau (bisection)
lo, hi = 90.0, 120.0
for _ in range(100):
    mid = (lo + hi) / 2
    if koide_tau(me, mid) < mtau:
        lo = mid
    else:
        hi = mid
print(f"reverse: Koide + measured tau needs muon = {mid:.4f} MeV; rule gives {mmu_rule:.4f}")
ok = abs(t_rule - mtau) <= 3 * utau
print("SCORE:", "PASS" if ok else "FAIL", f"({(t_rule - mtau) / utau:+.1f} sigma, threshold 3)")
