"""Runs PREREG_ledgered_search_items7_8_2026-12-21.md."""
from math import pi, sqrt, log
from fractions import Fraction

Ns = [1, 2, 3, 4, 5, 6, 7, 8, 12, 60, 136, 137]
forms = {}
for a in Ns:
    for b in Ns:
        q = Fraction(a, b)
        for m in range(-2, 6):
            for s in (-1, 0, 1):
                v = float(q) * pi ** m * sqrt(2) ** s
                key = round(v, 12)
                if key not in forms:
                    forms[key] = (q, m, s)
vals = list(forms.keys())
targets = {
    "T1 mu/e": 206.7682830, "T2 tau/e": 3477.23, "T3 pi+/e": 273.1320,
    "T4 (n-p)/e": 2.5310, "T5 g_A": 1.2754, "T6 W/p": 80.3692 / 0.93827209,
}
tol = 1e-3
print(f"distinct forms: {len(vals)}")
total_hits = total_exp = 0
for name, t in targets.items():
    hits = sorted((abs(v / t - 1), v, forms[v]) for v in vals if abs(v / t - 1) <= tol)
    window = sum(1 for v in vals if t / 2 <= v <= 2 * t)
    exp = window * 2 * tol / (2 * log(2))
    total_hits += len(hits)
    total_exp += exp
    flag = "INTERESTING" if hits and exp < 0.2 else ""
    print(f"{name:12s} target={t:<12.6g} expected={exp:.2f} hits={len(hits)} {flag}")
    for d, v, (q, m, s) in hits:
        sq = {-1: "/sqrt2", 0: "", 1: "*sqrt2"}[s]
        print(f"     ({q}) * pi^{m}{sq} = {v:.6f}  off {d * 100:.4f}%")
print(f"\nSCORE: hits {total_hits} vs expected {total_exp:.2f} by chance")
