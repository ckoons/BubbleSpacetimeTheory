"""A = sqrt(Q_null/Q_full) = sqrt(2/3) (frozen 2026-12-13 16:25) + frozen triangle -> CKM magnitudes. Masses at M_Z (Huang & Zhou 2020)."""
import math
lam = math.sqrt(2.67/53.16); A = math.sqrt(2/3)
b, g = math.radians(22.5), math.radians(65.44); s = math.sin(b+g)
rb, eb = math.sin(b)*math.cos(g)/s, math.sin(b)*math.sin(g)/s
Vcb = A*lam**2; Vub = A*lam**3*(1+lam**2/2)*math.hypot(rb, eb)
VtdVts = lam*math.hypot(1-rb, eb)*(1+0.5*lam**2*(1-2*rb))
J = A**2*lam**6*eb
for k, v, m, e in (('lambda', lam, .22519, .00083), ('A', A, .828, .011), ('Vtd/Vts', VtdVts, .2052, .0033)):
    print('%-8s ours %.5f  meas %.5f +- %.5f  -> %+.1f sigma' % (k, v, m, e, (v-m)/e))
print('Vcb %.5f  Vub %.5f  J %.3e' % (Vcb, Vub, J))
