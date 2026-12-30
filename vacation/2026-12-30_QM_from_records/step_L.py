import numpy as np, itertools
rng=np.random.default_rng(3)
def J(a,b): return np.concatenate([[a[0]*b[0]+a[1:]@b[1:]],a[0]*b[1:]+b[0]*a[1:]])
def incone(a,tol=1e-12): return a[0]>=np.linalg.norm(a[1:])-tol
# L1
ok_sq=all(incone(J(a,a)) for a in rng.normal(size=(5000,5)))
worst=0
for _ in range(5000):
    x=rng.normal(size=4); t=np.linalg.norm(x)+abs(rng.normal())      # a point in the cone
    y=np.array([t,*x]); n=np.linalg.norm(x); u=x/n
    l1,l2=t+n,t-n; r=np.concatenate([[(np.sqrt(l1)+np.sqrt(l2))/2],(np.sqrt(l1)-np.sqrt(l2))/2*u])
    worst=max(worst,np.abs(J(r,r)-y).max())
jid=0
for _ in range(2000):
    a,b=rng.normal(size=(2,5)); a2=J(a,a); jid=max(jid,np.abs(J(J(a,b),a2)-J(a,J(b,a2))).max())
print('L1 squares lie in the cone: %s ; every cone point is a square, worst miss %.1e ; Jordan identity worst miss %.1e'%(ok_sq,worst,jid))
# L2
one=np.eye(5)[0]; e=[np.eye(5)[i] for i in range(1,5)]
c=(one+e[3])/2; cm=(one-e[3])/2
L=np.column_stack([J(c,np.eye(5)[i]) for i in range(5)])
print('L2 idempotent: %s ; the two multiply to zero: %s ; sum is identity: %s ; eigenvalues of multiplying by it: %s'%(np.allclose(J(c,c),c),np.allclose(J(c,cm),0),np.allclose(c+cm,one),np.round(np.sort(np.linalg.eigvals(L).real),3).tolist()))
w,v=np.linalg.eig(L); half=v[:,np.isclose(w.real,0.5)].real
print('   the 1/2-space has no component along the identity or e4:',np.allclose(half[[0,4],:],0),' dimension',half.shape[1])
# L3
print('L3 e_i o e_j for the three axes:',[[int(round(J(e[i],e[j])[0])) for j in range(3)] for i in range(3)],' (all other components zero: %s)'%all(np.allclose(J(e[i],e[j])[1:],0) for i in range(3) for j in range(3)))
# L4: realizations
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2)
# on 2 components: anything anticommuting with all three Pauli matrices is zero
A=[]
for sg in s:
    A.append(np.kron(I2,sg)+np.kron(sg.T,I2))       # vec(sg X + X sg), column-major
print('L4 on 2 components: matrices anticommuting with all three axes form a space of dimension',4-np.linalg.matrix_rank(np.vstack(A)))
E=[np.kron(np.array([[1,0],[0,-1]]),x) for x in s]+[np.kron(np.array([[0,1],[1,0]]),I2)]
print('   on 4 components: relations (E_iE_j+E_jE_i)/2 = delta:',all(np.allclose((E[i]@E[j]+E[j]@E[i])/2,(i==j)*np.eye(4)) for i in range(4) for j in range(4)))
V=E[0]@E[1]@E[2]
print('   V commutes with the axes: %s ; V squared = -1: %s ; V anticommutes with e4: %s ; V/i on the two halves: %s ; e4 exchanges the halves: %s'%(
    all(np.allclose(V@E[i],E[i]@V) for i in range(3)),np.allclose(V@V,-np.eye(4)),np.allclose(V@E[3],-E[3]@V),np.round(np.diag(V/1j).real,1).tolist(),
    np.allclose(E[3][:2,:2],0) and np.allclose(E[3][2:,2:],0)))
# L5
w5=0
for _ in range(2000):
    p=rng.normal(size=3); m=rng.normal(); H=sum(p[i]*E[i] for i in range(3))+m*E[3]
    w5=max(w5,np.abs(H@H-(p@p+m*m)*np.eye(4)).max(), np.abs(np.abs(np.linalg.eigvalsh(H))-np.sqrt(p@p+m*m)).max())
print('L5 (p.E + m e4)^2 = (p.p + m^2): worst miss %.1e ; energies +-sqrt(p.p+m^2), two of each'%w5)
# L6
for k in range(2,7):
    n=k+1; c=np.zeros(n); c[0]=.5; c[k]=.5
    def Jn(a,b): return np.concatenate([[a[0]*b[0]+a[1:]@b[1:]],a[0]*b[1:]+b[0]*a[1:]])
    Lk=np.column_stack([Jn(c,np.eye(n)[i]) for i in range(n)])
    print('L6 cone in R^{1,%d} (%d dimensions): axes in the 1/2-space = %d'%(k,n,int(np.isclose(np.linalg.eigvals(Lk).real,0.5).sum())))
