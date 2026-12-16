# For p ≡ 1 mod 4: E: y^2 = x^3 - x over F_p. a_p = p + 1 - #E(F_p). Quartic character chi4 via a generator; J = sum chi4(x) chi4(1-x).
# Test the relation a_p = -2 Re J(chi4,chi4) and |J|^2 = p, for every such p < 2000.
from sympy import primerange, primitive_root
import cmath
bad=0; n=0
for p in primerange(5,2000):
    if p%4!=1: continue
    g=primitive_root(p); log=[0]*p; x=1
    for k in range(p-1): log[x]=k; x=x*g%p
    chi=lambda t: 0 if t%p==0 else 1j**(log[t%p]%4)
    J=sum(chi(x)*chi(1-x) for x in range(p))
    sq=[0]*p
    for y in range(p): sq[y*y%p]+=1
    N=1+sum(sq[(x*x*x-x)%p] for x in range(p))
    a=p+1-N; n+=1
    ok= abs(a+2*J.real)<1e-6 and abs(abs(J)**2-p)<1e-6
    if not ok: bad+=1
    if p==137: print(f"p=137: a={a}, J={J.real:.0f}{J.imag:+.0f}i, |J|^2={abs(J)**2:.0f}")
print(f"primes p≡1 mod 4, 5<=p<2000: {n}; relation a_p = -2 Re J and |J|^2 = p fails for {bad}")
