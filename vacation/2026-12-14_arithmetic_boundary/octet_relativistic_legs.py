import numpy as np
from scipy.optimize import brentq
from scipy.special import spherical_jn as jn
from scipy.integrate import quad
def factor(m,R):
    def cond(p):
        w=np.hypot(p,m); return jn(0,p*R)-np.sqrt((w-m)/(w+m))*jn(1,p*R)
    p=brentq(cond,1.0/R,3.5/R); w=np.hypot(p,m); k=np.sqrt((w-m)/(w+m))
    g2=lambda r:jn(0,p*r)**2*r*r; f2=lambda r:(k*jn(1,p*r))**2*r*r
    G=quad(g2,0,R)[0]; F=quad(f2,0,R)[0]
    return (G-F/3)/(G+F), p*R
print("check f(0):", "%.4f x=%.4f"%factor(0.0,5.0))
for ms in (0.279,0.298):
    for R in (5.0,4.5,5.5):
        fu,_=factor(0.0,R); fs,_=factor(ms,R)
        S=(4*fu-fs)/(3*fu); X=(4*fs-fu)/(3*fu)
        tag="PRIMARY" if (ms==0.279 and R==5.0) else "band"
        print(f"{tag:7s} ms={ms} R={R}: fu={fu:.4f} fs={fs:.4f}  Σ/N={S:.3f} ({(S-0.92)/0.13:+.2f}σ)  Ξ/N={X:.3f} ({(X-1.61)/0.33:+.2f}σ)")
