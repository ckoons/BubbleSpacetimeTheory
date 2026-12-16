from sympy import primerange, primitive_root
from collections import Counter
mag_bad=0; unit_stats=Counter(); prim_ok=0; n=0
for p in primerange(5,2000):
    if p%4!=1: continue
    g=primitive_root(p); log=[0]*p; x=1
    for k in range(p-1): log[x]=k; x=x*g%p
    chi=lambda t: 0 if t%p==0 else 1j**(log[t%p]%4)
    J=sum(chi(x)*chi(1-x) for x in range(p)); J=complex(round(J.real),round(J.imag))
    sq=[0]*p
    for y in range(p): sq[y*y%p]+=1
    a=p+1-(1+sum(sq[(x*x*x-x)%p] for x in range(p))); n+=1
    if abs(abs(J)**2-p)>1e-9: mag_bad+=1
    us=[u for u in (1,1j,-1,-1j) if abs(a+2*(u*J).real)<1e-9]
    unit_stats[(p%8, tuple(us))]+=1
    # primary normalization: the associate pi of J with pi ≡ 1 mod (2+2i); test a = 2 Re(pi) * sign
    for u in (1,1j,-1,-1j):
        z=u*J; q=(z-1)/(2+2j)
        if abs(q.real-round(q.real))<1e-9 and abs(q.imag-round(q.imag))<1e-9:
            prim=z
    s = a/(2*prim.real) if prim.real else None
    unit_stats[("a/(2Re primary)", p%8, round(s) if s else s)]+=1
print("n =",n," |J|^2=p failures:",mag_bad)
for k,v in sorted(unit_stats.items(), key=str): print(k,v)
