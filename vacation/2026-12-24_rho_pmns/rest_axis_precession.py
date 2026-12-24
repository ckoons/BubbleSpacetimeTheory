import numpy as np
from math import sqrt, asin, degrees, radians, sin, cos, pi
TBM = np.array([[sqrt(2/3), 1/sqrt(3), 0], [-1/sqrt(6), 1/sqrt(3), 1/sqrt(2)], [-1/sqrt(6), 1/sqrt(3), -1/sqrt(2)]])
def angles(U):
    s13 = abs(U[0, 2]); c13sq = 1 - s13**2
    return (degrees(asin(sqrt(abs(U[0, 1])**2 / c13sq))), degrees(asin(s13)), degrees(asin(sqrt(abs(U[1, 2])**2 / c13sq))))
def U(phi, delta=0.0):
    c, s = cos(phi), sin(phi); e = np.exp(-1j*delta)
    R = np.array([[1, 0, 0], [0, c, s*e], [0, -s*np.conj(e), c]])
    return TBM @ R
tgt = {'th12': (33.68, 0.73, 0.70), 'th23': (43.3, 1.0, 0.8)}
def sig(v, k):
    c, hi, lo = tgt[k]; d = v - c; return d/(hi if d > 0 else lo)
for th13 in (8.56, 8.45, 8.67):
    phi = asin(sqrt(3)*sin(radians(th13)))
    print(f'theta13 input = {th13}  ->  phi = {degrees(phi):.2f} deg')
    for name, p in (('branch +phi (delta=0) ', phi), ('branch -phi (delta=pi)', -phi)):
        t12, t13, t23 = angles(U(p))
        print(f'   {name}: theta12 = {t12:.2f} ({sig(t12,"th12"):+.2f} sigma)   theta23 = {t23:.2f} ({sig(t23,"th23"):+.1f} sigma)   [theta13 back = {t13:.2f}]')
print()
phi = asin(sqrt(3)*sin(radians(8.56)))
best = min(np.linspace(0, 2*pi, 720001), key=lambda d: abs(angles(U(phi, d))[2] - 43.3))
t12, t13, t23 = angles(U(phi, best))
print('INFORMATION ONLY, not scored: complex tilt needed for theta23 = 43.3')
print(f'   |cos delta| = {abs(cos(best)):.3f}  ->  delta = {degrees(best):.1f} deg or its mirror {360-degrees(best):.1f} deg   (theta12 stays {t12:.2f})')
for t in (42.5, 44.3):
    b = min(np.linspace(0, pi, 360001), key=lambda d: abs(angles(U(phi, d))[2] - t))
    print(f'   for theta23 = {t}: delta = {degrees(b):.1f} or {360-degrees(b):.1f}')
