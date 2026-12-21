"""Runs PREREG_echo_single_rule_2026-12-21.md."""
from math import pi, sqrt

c1_t, c2_t, c2_tol = 0.353510, -0.814, 0.012
x = 1 / (2 * sqrt(2))
models = {
    "M1 repeated echo": (x, -x ** 2),
    "M2 Fabry-Perot r=1/sqrt2, half": (0.5 / sqrt(2), -0.5 * 0.5),
    "M3 square-wave hard edge": ((4 / pi) / (2 * sqrt(2)), -0.5 * (4 / pi) ** 2 * 0.5),
    "M4 N=6": (x, -6 / 8),
    "M4 N=2pi": (x, -2 * pi / 8),
    "M4 N=12": (x, -12 / 8),
    "M5 mixed (two mechanisms)": (x, -8 / pi ** 2),
}
for name, (c1, c2) in models.items():
    ok1 = abs(c1 / c1_t - 1) <= 1e-3
    ok2 = abs(c2 - c2_t) <= c2_tol
    single = not name.startswith("M5")
    verdict = "PASS" if (ok1 and ok2 and single) else ("fits, but two mechanisms" if ok1 and ok2 else "FAIL")
    print(f"{name:32s} c1={c1:.6f} ({'ok' if ok1 else 'off'})  c2={c2:+.4f} ({'ok' if ok2 else 'off'}, {(c2 - c2_t) / 0.006:+.1f} sigma)  {verdict}")
print(f"\nneeded c2/c1^2 = {c2_t / c1_t ** 2:.3f}")
print("SCORE: single-rule PASS =", any(abs(c1 / c1_t - 1) <= 1e-3 and abs(c2 - c2_t) <= c2_tol and not n.startswith("M5")
                                       for n, (c1, c2) in models.items()))
