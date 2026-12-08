# Instrument check (not a change to the prediction): re-relax the base state
# with NO insertion and see whether contacts/displacements change anyway.
import sys, numpy as np
sys.argv=["x","1","0"]
exec(open("settle.py").read().split("results = []")[0])
f,_=forces(p0); f[fixed]=0
print("base residual force max:", np.abs(f).max())
p1=relax(p0.copy(),fixed); c1=contacts(p1)
ch=[i for i in range(len(p0)) if c1[i]!=c0[i]]
print("null contact changes:", len(ch))
_,r=forces(p0); iu=np.triu_indices(len(p0),1); rr=r[iu]
print("pairs with r in [0.999,1.001]:", int(((rr>0.999)&(rr<1.001)).sum()),
      " with r in (1+1e-6, 1.001):", int(((rr>1+1e-6)&(rr<1.001)).sum()))
loose=np.nonzero(p0[:,1]>LAYERS*H+0.4)[0]; print("loose-layer disks:",len(loose))
