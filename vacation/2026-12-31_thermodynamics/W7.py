# W7: axis strength left in mirror-pair decays. Prereg frozen in commit 7aa9874d.
import numpy as np, math, statistics, warnings
warnings.filterwarnings('ignore')
from scipy.special import gamma as G
from mendeleev import element
me=0.51099895; u=931.49410242; al=1/137.035999; lam=1.2754; FT=3072.08
unit={'ysec':1e-24,'zsec':1e-21,'asec':1e-18,'fsec':1e-15,'psec':1e-12,'nsec':1e-9,'usec':1e-6,'msec':1e-3,'sec':1,'minute':60,'hour':3600,'day':86400,'year':3.15576e7}
iso={}
for Z in range(1,29):
    for i in element(Z).isotopes: iso[(Z,i.mass_number)]=i
mn=1.00866491590; nhalf=878.4*math.log(2)   # neutron: not an isotope in the table; lifetime 878.4 s (seen before), mass standard
def fcount(W0,Zd,A,sign):          # sign +1 electron, -1 positron
    W=np.linspace(1+1e-7,W0,200001); p=np.sqrt(W*W-1)
    g=math.sqrt(1-(al*Zd)**2); R=1.2*A**(1/3)/386.159; eta=sign*al*Zd*W/p
    F=2*(1+g)*(2*p*R)**(2*(g-1))*np.exp(np.pi*eta)*np.abs(G(g+1j*eta))**2/G(2*g+1)**2
    return np.trapezoid(p*W*(W0-W)**2*F,W)
def ft(Zp,A,sign,share):
    Zd=Zp+1 if sign>0 else Zp-1
    if (Zp,A)==(0,1): dm=(mn-iso[(1,1)].mass)*u; th=nhalf
    else:
        par=iso[(Zp,A)]; dm=(par.mass-iso[(Zd,A)].mass)*u; th=par.half_life*unit[par.half_life_unit]
    W0=1+dm/me if sign>0 else dm/me-1
    f=fcount(W0,Zd,A,sign); return f*th/share, f, th, dm
sym=lambda Z:'n' if Z==0 else element(Z).symbol
print('CONTROL: no-axis decays between ground states (ft should be near 3072 s)')
ctl=[]
for Zp,A in ((17,34),(21,42),(23,46),(25,50),(27,54)):
    v,f,th,dm=ft(Zp,A,-1,1.0); ctl.append(v); print('  %-2s-%d: half-life %.4f s, mass difference %.4f MeV, f = %.1f, ft = %.0f s (%+.1f%%)'%(sym(Zp),A,th,dm,f,v,100*(v/FT-1)))
print('  control median ft = %.0f s (%+.1f%% from 3072)'%(statistics.median(ctl),100*(statistics.median(ctl)/FT-1)))
rows=[]
print('MIRROR DECAYS')
print('  nucleus  half-life s   mass diff MeV   f          ft s     rho^2    s      q^2')
for Zp,A,sign,share,s,orb in ((0,1,1,1,3,'s'),(1,3,1,1,3,'s'),(6,11,-1,.998,5/3,'p3/2'),(7,13,-1,1,1/3,'p1/2'),(8,15,-1,1,1/3,'p1/2'),(9,17,-1,1,7/5,'d5/2'),(10,19,-1,1,3,'s'),(13,25,-1,.991,7/5,'d5/2'),(14,27,-1,.998,7/5,'d5/2'),(15,29,-1,.983,3,'s'),(16,31,-1,.989,3,'s'),(17,33,-1,.985,3/5,'d3/2'),(18,35,-1,.982,3/5,'d3/2'),(19,37,-1,.979,3/5,'d3/2'),(20,39,-1,1,3/5,'d3/2')):
    v,f,th,dm=ft(Zp,A,sign,share); r2=2*FT/v-1; q2=r2/(lam**2*s); rows.append((sym(Zp),A,orb,q2,r2))
    print('  %-2s-%-2d   %12.4f   %8.4f     %9.4g  %8.1f  %6.3f  %5.3f  %6.3f'%(sym(Zp),A,th,dm,f,v,r2,s,q2))
inc=[r for r in rows if r[1]>3]; q=sorted(x[3] for x in inc)
qs=statistics.quantiles(q,n=4)
print('included n=%d: median q^2 = %.3f ; quartiles %.3f, %.3f (range between them %.3f) ; min %.3f max %.3f'%(len(q),statistics.median(q),qs[0],qs[2],qs[2]-qs[0],q[0],q[-1]))
for o in ('s','p3/2','p1/2','d5/2','d3/2'):
    v=[x[3] for x in inc if x[2]==o]
    if v: print('  orbit %-4s n=%d: q^2 = %s ; median %.3f'%(o,len(v),', '.join('%.3f'%y for y in v),statistics.median(v)))
