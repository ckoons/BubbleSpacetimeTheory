# R2: four one-function rules. Prereg frozen in commit e77a9dfa.
# Static metric ds^2 = -A c^2 dt^2 + B dr^2 + C dOmega^2, U = m/r with m = GM/c^2.
from mpmath import mp, mpf, quad, sqrt, pi, exp, cos, sin, findroot
mp.dps=40
m=mpf('1.32712440018e20')/mpf('299792458')**2
R=mpf('6.957e8'); a=mpf('5.790905e10'); e=mpf('0.205630'); orbits=mpf('36525')/mpf('87.9691')
asec=180*3600/pi
rules={
 '(a) clock only'              :(lambda r:1-2*m/r, lambda r:mpf(1),        lambda r:r*r),
 '(b) clock + equal stretch'   :(lambda r:1-2*m/r, lambda r:1/(1-2*m/r),   lambda r:r*r/(1-2*m/r)),
 '(c) clock + radial stretch'  :(lambda r:1-2*m/r, lambda r:1/(1-2*m/r),   lambda r:r*r),
 '(d) exponential'             :(lambda r:exp(-2*m/r), lambda r:exp(2*m/r), lambda r:r*r*exp(2*m/r)),
}
def bend(A,B,C,r0):
    A0,C0=A(r0),C(r0)
    def f(w):                       # u = r0/r = 1 - w^2
        u=1-w*w
        if u<=0: return mpf(0)
        r=r0/u; val=sqrt(B(r))/sqrt(C(r))/sqrt(C(r)/C0*A0/A(r)-1)
        return val*(r0/u**2)*2*w
    return 2*quad(f,[0,mpf('0.5'),1])-pi
def perihelion(A,B,C):
    rm,rp=a*(1-e),a*(1+e)
    # E^2/A - 1 - L^2/C = 0 at both turning points
    Am,Ap,Cm,Cp=A(rm),A(rp),C(rm),C(rp)
    L2=(Ap-Am)/(Am/Cm-Ap/Cp); E2=Am*(1+L2/Cm)      # FIXED after the freeze: first version had the algebra for L^2 wrong (see RESULT)
    def f(psi):
        r=(rp+rm)/2-(rp-rm)/2*cos(psi)
        rad=E2/A(r)-1-L2/C(r)
        if rad<=0: return mpf(0)
        return sqrt(B(r))/C(r)*sqrt(L2)/sqrt(rad)*(rp-rm)/2*sin(psi)
    return 2*quad(f,[pi*k/16 for k in range(17)])-2*pi
meas_b=mpf('1.751'); meas_p=mpf('42.98')
print('Sun: m = GM/c^2 = %s m ; U at the limb = %s'%(mp.nstr(m,8),mp.nstr(m/R,6)))
print('rule                          bending arcsec  (vs 1.751)   Mercury arcsec/century (vs 42.98)   survives')
for name,(A,B,C) in rules.items():
    # for rules whose circumference is not 2 pi r, graze the limb where the circumference radius equals R
    r0=findroot(lambda r: sqrt(C(r))-R, R)
    b=bend(A,B,C,r0)*asec; p=perihelion(A,B,C)*orbits*asec
    ok=abs(b/meas_b-1)<mpf('0.005') and abs(p/meas_p-1)<mpf('0.005')
    print('%-28s  %8s      (%+6.2f%%)      %8s               (%+6.2f%%)          %s'%(name,mp.nstr(b,6),float(mp.re((b/meas_b-1)*100)),mp.nstr(p,6),float(mp.re((p/meas_p-1)*100)),'YES' if ok else 'no'))
A,B,C=rules['(c) clock + radial stretch']
print('rule (c): clock part x radial part = %s at the limb (exactly 1 means what the clock loses the radial ruler gains)'%mp.nstr(A(R)*B(R),25))
