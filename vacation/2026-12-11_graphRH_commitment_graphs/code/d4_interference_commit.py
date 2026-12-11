"""D4 (pre-registered 2026-12-11 15:16). Real interference of the up and down quark geodesics: null combinations of their
normals v_u, v_d (form -x0 y0 + x.y). The span is Lorentzian, so there are exactly two null directions = the endpoints of
the common perpendicular. TEST: one endpoint lies within 1 degree of the lepton boundary point (chance ~1%)."""
import numpy as np, json
from d3_geodesic_mixing import point, lep, up, dn
def mink(v, w): return -v[0] * w[0] + v[1:] @ w[1:]
vu = np.r_[1.0, up]; vd = np.r_[1.0, dn]
Nu, Nd, c = mink(vu, vu), mink(vd, vd), mink(vu, vd)
roots = np.roots([Nu, 2 * c, Nd])
lep_dir = np.degrees(np.arctan2(lep[1], lep[0]))
ends = []
for a in roots:
    x = a * vu + vd; P = x[1:] / x[0]
    d = np.degrees(np.arctan2(P[1], P[0]))
    gap = (d - lep_dir + 180) % 360 - 180
    ends.append(dict(weight_ratio_up_over_down=float(a), klein_radius=float(np.linalg.norm(P)), direction_deg=float(d), gap_to_lepton_deg=float(gap)))
best = min(abs(e['gap_to_lepton_deg']) for e in ends)
print(json.dumps(dict(lepton_direction_deg=float(lep_dir), endpoints=ends, PASS=best < 1.0, closest_gap_deg=best), indent=1))
