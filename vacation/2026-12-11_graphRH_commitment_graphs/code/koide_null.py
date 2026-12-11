"""Koide as a null (light-like) vector in signature (1,2): numerical check, PDG 2024 lepton masses (MeV)."""
import math, json
me, mm, mt = 0.51099895000, 105.6583755, 1776.86
s = [math.sqrt(x) for x in (me, mm, mt)]
par = sum(s) / math.sqrt(3)                 # component along democratic axis (1,1,1)/sqrt3
perp2 = sum(x * x for x in s) - par ** 2    # squared norm in the orthogonal 2-plane
Q = sum((me, mm, mt)) / sum(s) ** 2
# phase delta in Brannen form sqrt(m_n) = mu(1 + sqrt2 cos(delta + 2 pi n/3)), with n = 0 -> tau, 1 -> e, 2 -> mu
mu = sum(s) / 3
# fit delta directly
best = min((((d / 1e6), sum((mu * (1 + math.sqrt(2) * math.cos(d / 1e6 + 2 * math.pi * n / 3)) - x) ** 2 for n, x in enumerate([s[2], s[0], s[1]])))
            for d in range(0, 1000000, 1)), key=lambda t: t[1])
out = dict(Q=Q, Q_minus_2_3=Q - 2 / 3, par2=par ** 2, perp2=perp2, null_defect=(par ** 2 - perp2) / par ** 2,
           delta_fit_rad=best[0], delta_vs_2_9=best[0] - 2 / 9, delta_deg=math.degrees(best[0]))
print(json.dumps(out, indent=1))
