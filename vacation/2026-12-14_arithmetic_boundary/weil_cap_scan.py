import numpy as np, math, json
from weil_cap import Weil, primes_upto
z=np.load("zeta_zeros_2000.npy"); g10=z[:10]
P=primes_upto(400); rows=[]
for i,p in enumerate(P):
    if p<17 or p>317: continue
    L=0.5*(math.log(p)+math.log(P[i+1])); W=Weil(L)
    lam,V=W.spectrum(); v=V[:,0]
    rz=W.recovered_zeros(v)
    err=[min(abs(rz-g))/g if rz.size else 1.0 for g in g10]
    rows.append(dict(p=p,L=L,K=W.K,lam_min=float(lam[0]),lam2=float(lam[1]),Qnorm=float(np.abs(W.Q).max()),
                     E=float(np.mean(err)),n1pct=int(sum(e<=0.01 for e in err)),err=[float(e) for e in err]))
    print(f"p={p:4d} K={W.K:3d} λmin={lam[0]:.3e} E={rows[-1]['E']:.3e} within1%={rows[-1]['n1pct']}",flush=True)
json.dump(rows,open("weil_cap_scan.json","w"),indent=1)
