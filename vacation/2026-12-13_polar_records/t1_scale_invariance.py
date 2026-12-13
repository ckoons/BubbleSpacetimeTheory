"""T1 (frozen 2026-12-13 16:05): phi3 = Pi_u + Pi_d, tan Pi = sqrt(3Q-2), at M_Z, M_t, 1e5 GeV.
Masses: Huang & Zhou 2020 (arXiv:2009.04851) Table 2, SM, MS-bar. Pass: phi3 in [60.7, 70.7] AND |drift from M_Z| < 2.5 deg."""
import math, json
T = {'M_Z': ((1.23e-3, .620, 168.26), (2.67e-3, 53.16e-3, 2.839)),
     'M_t': ((1.18e-3, .594, 161.98), (2.56e-3, 50.90e-3, 2.702)),
     '1e5GeV': ((0.86e-3, .435, 123.77), (1.88e-3, 37.47e-3, 1.908))}
def Pi(m):
    Q = sum(m) / sum(map(math.sqrt, m))**2; return Q, math.degrees(math.atan(math.sqrt(3*Q - 2)))
out = {}; ref = None
for s, (u, d) in T.items():
    Qu, pu = Pi(u); Qd, pd = Pi(d); g = pu + pd; ref = g if ref is None else ref
    ok = 60.7 <= g <= 70.7 and abs(g - ref) < 2.5
    out[s] = dict(Q_u=round(Qu,4), Pi_u=round(pu,2), Q_d=round(Qd,4), Pi_d=round(pd,2), phi3=round(g,2), drift=round(g-ref,2), PASS=ok)
    print(s, out[s])
print('T1', 'PASS' if all(v['PASS'] for v in out.values()) else 'FAIL')
json.dump(out, open('t1_scale_invariance.json', 'w'), indent=1)
