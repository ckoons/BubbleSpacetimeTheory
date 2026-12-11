"""D3 (pre-registered 2026-12-11 15:11). Each sector's sqrt-mass vector s, in the order (light, middle, heavy) placed on the
three 120-degree substrate axes (Casey: red, green, blue by frequency; matches the lepton orientation, delta = +2/9).
Projective point in the substrate's hyperbolic plane (Klein model): P = s_perp / s_par. Quarks are ultra-ideal (|P| > 1),
dual to a geodesic with spacelike normal v = (1, P) in the form <v,w> = -v0 w0 + v.w.
PREDICTION: the Cabibbo angle = the hyperbolic intersection angle of the up and down geodesics. PASS: within 10% of 13.04 deg.
If they do not intersect: FAIL (report the hyperbolic distance)."""
import numpy as np, json
e0 = np.ones(3) / np.sqrt(3); e1 = np.array([1, -1, 0]) / np.sqrt(2); e2 = np.array([1, 1, -2]) / np.sqrt(6)
def point(masses):  # masses light, middle, heavy (MeV)
    s = np.sqrt(np.array(masses, float)); par = s @ e0
    return np.array([s @ e1, s @ e2]) / par
def info(P):
    r = np.linalg.norm(P); return dict(P=P.round(5).tolist(), klein_radius=round(float(r), 5), direction_deg=round(float(np.degrees(np.arctan2(P[1], P[0]))), 3))
lep = point([0.51099895, 105.6583755, 1776.86]); up = point([2.16, 1270., 172690.]); dn = point([4.67, 93.4, 4180.])
def mink(v, w): return -v[0] * w[0] + v[1:] @ w[1:]
vu = np.r_[1.0, up]; vd = np.r_[1.0, dn]
c = mink(vu, vd) / np.sqrt(mink(vu, vu) * mink(vd, vd))
out = dict(leptons=info(lep), up=info(up), down=info(dn), cos_between_normals=float(c))
if abs(c) < 1:
    ang = float(np.degrees(np.arccos(abs(c)))); out['geodesics'] = 'intersect'; out['intersection_angle_deg'] = ang
    out['Cabibbo_deg'] = 13.04; out['rel_err'] = ang / 13.04 - 1; out['PASS'] = abs(ang / 13.04 - 1) < 0.10
else:
    out['geodesics'] = 'disjoint'; out['hyperbolic_distance'] = float(np.arccosh(abs(c))); out['PASS'] = False
print(json.dumps(out, indent=1))
