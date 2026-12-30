import numpy as np, itertools
rng=np.random.default_rng(5)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2); I4=np.eye(4)
J=[np.kron(x,x) for x in s]; S=[(np.kron(x,I2)+np.kron(I2,x))/2 for x in s]
print('N1 (spin along i)^2 = (1+J_i)/2:',all(np.allclose(S[i]@S[i],(I4+J[i])/2) for i in range(3)))
sing=np.array([0,1,-1,0],complex)/np.sqrt(2); W=[sing]+[np.kron(s[k],I2)@sing for k in range(3)]
names=['null','word 1','word 2','word 3']
for n,w in zip(names,W):
    r=[int(round((w.conj()@S[i]@S[i]@w).real)) for i in range(3)]; print('N2 %-6s registers on axes %s  count %d'%(n,r,sum(r)))
P3=np.eye(4)
for i in range(3): P3=P3@(I4+J[i])/2
print('   registering on all three: space of dimension',int(round(np.trace(P3).real)))
def spinor(m):
    w,v=np.linalg.eigh(sum(m[i]*s[i] for i in range(3))); return v[:,1]
worst=0
for _ in range(5000):
    a=rng.normal(size=3);a/=np.linalg.norm(a); b=rng.normal(size=3);b/=np.linalg.norm(b); psi=np.kron(spinor(a),spinor(b))
    worst=max(worst,abs(abs(W[0].conj()@psi)**2-(1-a@b)/4),max(abs(abs(W[k+1].conj()@psi)**2-(1+a@b-2*a[k]*b[k])/4) for k in range(3)))
print('N3 weights against the formulas, worst miss %.1e'%worst)
z=np.array([0,0,1.0])
for label,pe,pv in(('both moving the same way along axis 3',z,z),('moving oppositely along axis 3',z,-z)):
    psi=np.kron(spinor(-pe),spinor(pv))        # electron spin against its motion, antineutrino along
    print('N4 %-38s weights null, word 1, word 2, word 3: %s'%(label,np.round([abs(w.conj()@psi)**2 for w in W],4).tolist()))
