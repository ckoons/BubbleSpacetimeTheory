"""Runs Class A of PREREG_phase_2_9_angle_or_count_2026-12-21.md."""
from math import pi, acos, atan, asin, sqrt

delta, sig = 0.2222296, 0.0000083
period = 2 * pi / 3
base = {}
for m in (2, 3, 4, 6, 8, 12):
    for k in range(1, 2 * m):
        base[f"{k}pi/{m}"] = k * pi / m
base.update({"acos(1/3)": acos(1 / 3), "atan(sqrt2)": atan(sqrt(2)), "atan(1/sqrt2)": atan(1 / sqrt(2)),
             "asin(1/3)": asin(1 / 3), "acos(1/sqrt3)": acos(1 / sqrt(3))})


def red(x):
    x = x % period
    return period if x == 0 else x


cands = {}
names = list(base)
for a in names:
    cands[a] = red(base[a])
for i, a in enumerate(names):
    for b in names[i:]:
        cands[f"{a}+{b}"] = red(base[a] + base[b])
        cands[f"{a}-{b}"] = red(base[a] - base[b])
vals = {}
for n, v in cands.items():
    vals.setdefault(round(v, 10), n)
tol = 2 * sig
hits = [(abs(v - delta), n, v) for v, n in vals.items() if abs(v - delta) <= tol]
window = 0.01
near = sum(1 for v in vals if abs(v - delta) <= window)
expected = near * tol / window
print(f"distinct candidate angles: {len(vals)}; within {tol:.2e} of delta: {len(hits)}; expected by chance {expected:.3f}")
for d, n, v in sorted(hits):
    print(f"   {n} = {v:.7f} (off {d:.2e})")
closest = sorted((abs(v - delta), n, v) for v, n in vals.items())[:3]
print("closest three:", [(n, round(v, 7), f'{d:.1e}') for d, n, v in closest])
print("SCORE: Class A", "HIT" if hits else "NO HIT (the phase is not a natural angle of the picture)")
