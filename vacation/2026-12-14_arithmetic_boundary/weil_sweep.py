import numpy as np, json, math
from scipy.optimize import minimize_scalar
from semilocal_weil import *
Z=np.array(json.load(open("zeta_zeros_2000.json"))); G5=Z[:5]
lam=mangoldt_table(400)
primes=[p for p in range(11,294) if all(p%d for d in range(2,int(p**.5)+1))]
rows=[]
for p in primes:
    a=math.log(p)/2+0.5e-9
    k,om,Q=weil_matrix(a,lam)
    ev,V=np.linalg.eigh(Q)
    c=V[:,0]; F=lambda r: phihat(om,np.atleast_1d(np.asarray(r,float)),a)@c
    loc=[]
    for gm,r0 in zip(G5,nearest_min_abs(F,G5,step=0.002)):
        res=minimize_scalar(lambda r: abs(F(r)[0]),bounds=(r0-0.004,r0+0.004),method='bounded',options={'xatol':1e-13})
        loc.append(res.x)
    err=np.abs(np.array(loc)-G5)
    rows.append(dict(p=p,nb=len(k),lmin=float(ev[0]),l2=float(ev[1]),lmax=float(ev[-1]),E=float(err.mean()),errs=err.tolist()))
    print(f"p={p:3d} nb={len(k):3d} lmin={ev[0]: .3e} l2={ev[1]: .3e} E={err.mean():.3e}",flush=True)
json.dump(rows,open("weil_sweep.json","w"),indent=1)
