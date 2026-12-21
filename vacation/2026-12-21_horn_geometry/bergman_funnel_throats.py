"""Bergman funnel throats: runs the frozen PREREG_bergman_funnel_throats_2026-12-21.md exactly."""
from math import log, sqrt, pi, cos

m_Pl = 1.220890e22   # MeV
targets = {
    "T1 m_Pl/m_e": m_Pl / 0.51099895,
    "T2 m_Pl/m_p": m_Pl / 938.27209,
    "T3 m_Pl/M_W": m_Pl / 80369.2,
    "T4 Koons/e tick": 137.0,
}
d0 = 2 * sqrt(8 * log(2) / pi)
Rs = {"R=l_P": 1.0, "R=sqrt2 l_P": sqrt(2)}
ds = {"d=2.6573": d0, "d*pi/2": d0 * pi / 2}
fs = {"f=1": 1.0, "f=137/136": 137 / 136, "f=1/cos(pi/137)": 1 / cos(pi / 137)}


def score(R, d, f, show=False):
    hits = 0
    for k, ratio in targets.items():
        n = R * log(ratio) / (f * d)
        dev = abs(n - round(n))
        hit = dev <= 0.10
        hits += hit
        if show:
            print(f"   {k:18s} ln={log(ratio):8.4f}  n={n:8.4f}  dev={dev:.4f}  {'HIT' if hit else 'miss'}")
    return hits


print(f"d0 = {d0:.4f} l_P")
print("PRIMARY: R=l_P, d=2.6573, f=1")
h = score(1.0, d0, 1.0, show=True)
print(f"PRIMARY hits = {h}/4 -> {'PASS' if h >= 3 else 'FAIL'}\n")
print("All 12 variants:")
for rn, R in Rs.items():
    for dn, d in ds.items():
        for fn, f in fs.items():
            print(f"  {rn:12s} {dn:9s} {fn:16s} hits={score(R, d, f)}/4")
print("\nSCORE: primary", "PASS" if h >= 3 else "FAIL", f"({h}/4 hits, threshold 3)")
