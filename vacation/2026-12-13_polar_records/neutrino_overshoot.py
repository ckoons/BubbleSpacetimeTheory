"""Tests 1+2 (frozen 16:35, Casey's guesses): real x4 -> real rotation, tan phi_nu = sqrt(2 - 3Q_nu); Casey: phi_nu = 45 deg (= atmospheric),
lightest mass guess 0.1 (eV assumed). Splittings NuFIT 6.0 NO (IC24 w/ SK): dm21 = 7.49e-5, dm31 = 2.534e-3 eV^2. sin^2 th23 = 0.470."""
import math
d21, d31 = 7.49e-5, 2.534e-3
def phi(m1):
    m = (m1, math.sqrt(m1*m1+d21), math.sqrt(m1*m1+d31)); Q = sum(m)/sum(map(math.sqrt, m))**2
    return Q, math.degrees(math.atan(math.sqrt(2-3*Q))), sum(m)
th23 = math.degrees(math.asin(math.sqrt(0.470)))
print('theta23 (NuFIT NO bf) = %.2f deg' % th23)
for m1 in (0, 0.005, 0.0233, 0.05, 0.1, 0.2):
    Q, p, S = phi(m1); print('m1=%.4f eV  Q=%.4f  phi_nu=%.2f deg  sum m=%.4f eV' % (m1, Q, p, S))
lo, hi = 0.0, 10.0
for _ in range(200):
    mid = (lo+hi)/2; lo, hi = (mid, hi) if phi(mid)[1] < th23 else (lo, mid)
print('phi_nu = theta23 at m1 = %.4f eV, sum = %.4f eV' % (lo, phi(lo)[2]))
