import numpy as np, json, math
from scipy.optimize import minimize_scalar
from semilocal_weil import *
Z=np.array(json.load(open("zeta_zeros_2000.json"))); lam=mangoldt_table(400)
for lam2 in (11, 10.5):
    a=math.log(lam2)/2
    k,om,Q=weil_matrix2(a,lam,Omega=80.0)
    ev,V=np.linalg.eigh(Q); c=V[:,0]
    F=lambda r: phihat(om,np.atleast_1d(np.asarray(r,float)),a)@c
    loc=[]
    for gm,r0 in zip(Z[:10],nearest_min_abs(F,Z[:10],step=0.002)):
        loc.append(minimize_scalar(lambda r: abs(F(r)[0]),bounds=(r0-0.004,r0+0.004),method='bounded',options={'xatol':1e-14}).x)
    err=np.abs(np.array(loc)-Z[:10])
    print(f"lambda^2={lam2} (primes <= {int(lam2)}): basis {len(k)}, lambda_min {ev[0]:.2e}")
    for i,(g,e) in enumerate(zip(Z[:10],err)): print(f"   zero {i+1}: {g:.6f}  error {e:.1e}")
