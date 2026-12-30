# AFTER THE FACT (not frozen): F3d confirmed a direction-dependent first-order cost of the fixed order 1,2,3.
# Casey 12-26/12-28: "one out and one back". Try the order out and back: 1,2,3 then 3,2,1 (half steps), one tick in all.
import numpy as np, math
from scipy.linalg import expm
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.array([[1,0],[0,-1]],complex); sig=[X,Y,Z]
def Wob(k):
    E=[expm(-0.5j*k[i]*sig[i]) for i in range(3)]; return E[0]@E[1]@E[2]@E[2]@E[1]@E[0]
rng=np.random.default_rng(6)
for size in (0.1,0.01,0.001):
    miss=[]; hel=[]
    for _ in range(2000):
        k=rng.normal(size=3); k*=size/np.linalg.norm(k); kn=size
        w,v=np.linalg.eig(Wob(k)); j=int(np.argmin(np.angle(w))); om=-np.angle(w[j]); miss.append(abs(om-kn)/kn)
        vec=v[:,j]/np.linalg.norm(v[:,j]); hel.append(float((vec.conj()@sum(k[i]/kn*sig[i] for i in range(3))@vec).real))
    print(f"|k| = {size}: largest relative miss from |k|: {max(miss):.2e} (ratio to |k|^2: {max(miss)/size**2:.3f}); spin along travel {min(hel):+.6f} to {max(hel):+.6f}")
