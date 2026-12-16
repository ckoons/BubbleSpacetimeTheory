import numpy as np, json, math
from scipy.special import digamma
from scipy.integrate import quad
from semilocal_weil import *
Z=np.array(json.load(open("zeta_zeros_2000.json")))
lam=mangoldt_table(200000)
# V1: Gaussian g(u)=exp(-u^2/(2s^2)), h(r)=s sqrt(2pi) exp(-s^2 r^2/2)
for s in (0.1,0.3):
    h=lambda r: s*math.sqrt(2*math.pi)*np.exp(-s*s*r*r/2)
    g=lambda u: math.exp(-u*u/(2*s*s))
    lhs=2*np.sum(h(Z))
    pole=2*s*math.sqrt(2*math.pi)*math.exp(s*s/8)
    primes=sum(lam[n]/math.sqrt(n)*2*g(math.log(n)) for n in range(2,200000) if lam[n]>0 and math.log(n)<12*s)
    arch=quad(lambda r: h(r)*np.real(digamma(0.25+0.5j*r)),-np.inf,np.inf,limit=400)[0]/(2*math.pi)
    rhs=pole-primes+arch-g(0)*math.log(math.pi)
    print(f"V1 s={s}: zeros side {lhs:.10f}  formula side {rhs:.10f}  rel diff {abs(lhs-rhs)/abs(lhs):.2e}")
# V2: cos^2 bump at 2a=log 11
a=math.log(11)/2+1e-9/2
k,om,Q=weil_matrix(a,lam)
c=np.zeros(len(k),complex); c[k==0]=math.sqrt(2*a)/2; c[np.abs(k)==1]=math.sqrt(2*a)/4
qm=np.real(np.conj(c)@Q@c)
F=lambda r: phihat(om,np.asarray(r,float),a)@c
zs=2*np.sum(np.abs(F(Z))**2)
print(f"V2: matrix {qm:.8f}  zero side (2000 zeros) {zs:.8f}  rel diff {abs(qm-zs)/abs(zs):.2e}")
# V3: smallest eigenvector
ev,V=np.linalg.eigh(Q)
print(f"V3: basis size {len(k)}, eig min {ev[0]:.3e}, max {ev[-1]:.3e}, ratio {ev[0]/ev[-1]:.2e}; next {ev[1]:.3e}")
c0=V[:,0]; F0=lambda r: phihat(om,np.asarray(r,float),a)@c0
print("   minima of |F| near first 5 zeros:",np.round(nearest_min_abs(F0,Z[:5]),3),"vs",np.round(Z[:5],3))
