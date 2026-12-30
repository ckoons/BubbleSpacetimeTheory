import numpy as np
rng=np.random.default_rng(4)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2)
E=[np.kron(np.array([[1,0],[0,-1]]),x) for x in s]+[np.kron(np.array([[0,1],[1,0]]),I2)]
V=E[0]@E[1]@E[2]; W=V@E[3]
print('M1 W squared = +1: %s ; e4 = -V W: %s ; with the other handedness (-V) the same W gives -e4: %s'%(np.allclose(W@W,np.eye(4)),np.allclose(E[3],-V@W),np.allclose(-E[3],-(-V)@W)))
Pp=np.diag([1,1,0,0]).astype(complex); Pm=np.diag([0,0,1,1]).astype(complex)   # V = +i half, V = -i half
m=1.0; w,v=np.linalg.eigh(m*E[3])
print('M2 at rest: energies',np.round(w,6).tolist(),'; weight in the +i half for each state:',[round(float((v[:,k].conj()@Pp@v[:,k]).real),6) for k in range(4)])
worst=0; worst4=0
for _ in range(2000):
    p=rng.normal(size=3)*rng.uniform(0.05,5); m=rng.uniform(0.05,3); pn=np.linalg.norm(p); En=np.sqrt(pn**2+m*m); vel=pn/En
    H=sum(p[i]*E[i] for i in range(3))+m*E[3]
    Sig=np.kron(I2,sum(p[i]*s[i] for i in range(3))/pn)            # spin along the motion
    w,v=np.linalg.eigh(H+1e-9*Sig)                                   # split the pairs by helicity
    pol_num=0; pol_den=0
    for k in range(4):
        if w[k]<0: continue
        psi=v[:,k]; h=(psi.conj()@Sig@psi).real; wp=(psi.conj()@Pp@psi).real; wm=(psi.conj()@Pm@psi).real
        worst=max(worst,abs(wp-(1+h*vel)/2),abs(wm-(1-h*vel)/2))
        pol_num+=h*wm; pol_den+=wm
    worst4=max(worst4,abs(pol_num/pol_den+vel))
print('M3 half weights minus (1 +- h v/c)/2: worst miss %.1e (2000 random momenta and masses)'%worst)
print('M4 net spin along the motion of what the -i half takes, plus v/c: worst miss %.1e'%worst4)
for vel in(0.1,0.5,0.9,0.999):
    print('   v/c = %.3f: weights in the -i half for spin against / along the motion: %.4f / %.4f ; net %.4f'%(vel,(1+vel)/2,(1-vel)/2,-vel))
