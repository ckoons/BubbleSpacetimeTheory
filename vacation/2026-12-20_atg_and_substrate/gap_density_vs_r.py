"""PREREG_gap_density_vs_r_2026-12-20, run as frozen.
T(r) = T_inf (1 + (r0/r)^2), T_inf = 0.3, r0 = 1; 8 radii log-spaced where T runs 3.0 -> ~0.33
(r = 1/3 ... sqrt(10)); 8 seeds each; reference d(inf) at T = T_inf, 8 seeds. Model = atg_growth.grow."""
import math, sys
sys.path.insert(0, '.')
from atg_growth import grow
N, k, TINF, R0 = 600, 10, 0.3, 1.0
DISC = 1716
seeds = range(1, 9)
def gap(T):
    ds = [1 - grow(N, T, 1, k, s)[2] / DISC for s in seeds]
    m = sum(ds) / len(ds)
    se = math.sqrt(sum((d - m) ** 2 for d in ds) / (len(ds) - 1) / len(ds))
    return m, se
dinf, seinf = gap(TINF)
print(f"d(inf) at T = {TINF}: {dinf:.5f} +/- {seinf:.5f}")
rmin, rmax = 1/3, math.sqrt(10)
rs = [rmin * (rmax / rmin) ** (i / 7) for i in range(8)]
xs, ys, ses = [], [], []
for r in rs:
    T = TINF * (1 + (R0 / r) ** 2)
    d, se = gap(T)
    ex = d - dinf; exse = math.hypot(se, seinf)
    print(f"r = {r:.4f}  T = {T:.4f}  d = {d:.5f} +/- {se:.5f}  excess = {ex:.5f} +/- {exse:.5f}")
    if ex > 0:
        xs.append(math.log(r)); ys.append(math.log(ex)); ses.append(exse / ex)
    else:
        print("   excess <= 0: cannot enter the log fit")
n = len(xs)
if n >= 3:
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    res = [y - (a + b * x) for x, y in zip(xs, ys)]
    s2 = sum(e * e for e in res) / (n - 2)
    seb = math.sqrt(s2 / sxx)
    outliers = sum(abs(e) > 2 * s for e, s in zip(res, ses))
    print(f"\nfit over {n} radii: exponent = {b:.3f} +/- {seb:.3f}; points beyond 2 SE of the line: {outliers}")
    ok = (abs(b + 1) <= 0.1) and outliers == 0 and n == 8
    print("VERDICT:", "PASS" if ok else "FAIL")
else:
    print("VERDICT: FAIL (too few positive excess points to fit)")
