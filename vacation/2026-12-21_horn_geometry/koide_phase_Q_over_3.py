"""Runs PREREG_koide_phase_equals_Q_over_3_2026-12-21.md."""
from math import sqrt, cos, sin, pi, atan2

me, mmu = 0.51099895, 105.6583755


def fit(mtau):
    r = {0: sqrt(mtau), 1: sqrt(me), 2: sqrt(mmu)}
    M = sum(r.values()) / 3
    s = {k: r[k] / M - 1 for k in r}
    c = (2 / 3) * sum(s[k] * cos(2 * pi * k / 3) for k in r)     # A cos(delta)
    d = -(2 / 3) * sum(s[k] * sin(2 * pi * k / 3) for k in r)    # A sin(delta)
    A = sqrt(c * c + d * d)
    delta = atan2(d, c)
    return M, A, delta


def D_of(mtau):
    M, A, delta = fit(mtau)
    return delta - (1 + A * A / 2) / 9, A, delta


D0, A0, d0 = D_of(1776.86)
Dp, Ap, dp = D_of(1776.98)
Dm, Am, dm = D_of(1776.74)
sD = abs(Dp - Dm) / 2
sd = abs(dp - dm) / 2
Q0 = (1 + A0 * A0 / 2) / 3
print(f"A = {A0:.7f} (sqrt2 = {sqrt(2):.7f}), Q = {Q0:.7f}")
print(f"delta_fit = {d0:.7f} +/- {sd:.7f};  2/9 = {2/9:.7f};  control: (delta - 2/9)/sigma = {(d0 - 2/9) / sd:+.2f}")
print(f"Q/3 = {Q0/3:.7f};  D = delta - Q/3 = {D0:+.2e} +/- {sD:.2e}  ({D0 / sD:+.2f} sigma)")
ok = abs(D0) <= 2 * sD
print("SCORE:", "PASS" if ok else "FAIL", f"(|D| = {abs(D0 / sD):.2f} sigma, threshold 2)")
