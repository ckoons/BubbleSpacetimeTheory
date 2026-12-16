import numpy as np, json, math
from semilocal_weil import *
Z=np.array(json.load(open("zeta_zeros_2000.json"))); lam=mangoldt_table(400)
a=math.log(11)/2+0.5e-9
k,om,Q1=weil_matrix(a,lam); _,_,Q2=weil_matrix2(a,lam)
print("max |Q_old - Q_new| =",np.abs(Q1-Q2).max(), " (old arch error estimate ~1e-10)")
for nq in (200,400,800):
    _,_,Qn=weil_matrix2(a,lam,nquad=nq); print(f" nquad={nq}: max diff vs 400 = {np.abs(Qn-Q2).max():.1e}")
c=np.zeros(len(k),complex); c[k==0]=math.sqrt(2*a)/2; c[np.abs(k)==1]=math.sqrt(2*a)/4
F=lambda r: phihat(om,np.asarray(r,float),a)@c
print("V2 (new): matrix %.10e zero side %.10e"%(np.real(np.conj(c)@Q2@c), 2*np.sum(np.abs(F(Z))**2)))
ev=np.linalg.eigvalsh(Q2); print("new eigenvalues, smallest 4:",ev[:4], " largest",ev[-1])
