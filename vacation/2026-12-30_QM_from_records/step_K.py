import numpy as np, itertools
rng=np.random.default_rng(2)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def R(M): return np.block([[M.real,-M.imag],[M.imag,M.real]])
e=[R(x) for x in s]
# K1: n sites, real matrices
for n in(3,4):
    D=4**n; G=[]
    for k in range(n):
        for x in e:
            m=np.array([[1.0]])
            for t in range(n): m=np.kron(m,x if t==k else np.eye(4))
            G.append(m)
    ok=all(np.allclose(G[3*i+a]@G[3*j+b],G[3*j+b]@G[3*i+a]) for i in range(n) for j in range(n) if i!=j for a in range(3) for b in range(3))
    V=[G[3*k]@G[3*k+1]@G[3*k+2] for k in range(n)]
    P=np.eye(D)
    for k in range(1,n): P=P@(np.eye(D)-V[0]@V[k])/2
    w,v=np.linalg.eigh((P+P.T)/2); B=v[:,w>0.5]; d=B.shape[1]
    g=[B.T@x@B for x in G]
    mons=[]
    for bits in itertools.product((0,1),repeat=3*n):
        M=np.eye(d)
        for b,x in zip(bits,g):
            if b: M=M@x
        mons.append(M.flatten())
    print('K1 %d sites: cross-site commute %s; one-handed part real dim %d = complex %d; independent elements %d'%(n,ok,d,d//2,np.linalg.matrix_rank(np.array(mons))))
# K2
I2=np.eye(2); sing=np.array([0,1,-1,0],complex)/np.sqrt(2)
w1=w2=w3=0
for _ in range(2000):
    a=rng.normal(size=3);a/=np.linalg.norm(a); b=np.cross(a,rng.normal(size=3));b/=np.linalg.norm(b)
    sa=sum(a[i]*s[i] for i in range(3)); sb=sum(b[i]*s[i] for i in range(3))
    w1=max(w1,np.abs(sb@sa@sb+sa).max())
    w2=max(w2,abs(abs(sing.conj()@np.kron(sb,sb)@sing)-1))
    w3=max(w3,np.abs(np.kron(sa,sa)@sing+sing).max())
print('K2 half turn reverses the record: miss %.1e ; both half turns return the state: miss %.1e ; joint record sharp: miss %.1e'%(w1,w2,w3))
# K3
def complete(cols,dim):
    M=np.column_stack(cols+[rng.normal(size=dim)+1j*rng.normal(size=dim) for _ in range(dim-len(cols))])
    Q,_=np.linalg.qr(M); 
    for i,c in enumerate(cols): Q[:,i]=c
    Q,_r=np.linalg.qr(Q); ph=np.diag(_r)/np.abs(np.diag(_r)); return Q*ph
dc,de=4,8
def ce(c,ei): v=np.zeros(dc*de,complex); v[c*de+ei]=1; return v
for m,N in((1,3),(1,4),(1,5),(2,5),(3,7)):
    A0=ce(0,0); A1=ce(0,1)
    T0=sum(ce(j,j) for j in range(m))/np.sqrt(m); T1=sum(ce(j-m,j) for j in range(m,N))/np.sqrt(N-m)
    U=complete([T0,T1],dc*de)@complete([A0,A1],dc*de).conj().T
    full=np.kron(I2,U)                                   # identity on site 1 by construction
    psi0=np.sqrt(m/N)*np.kron([1,0],A0)+np.sqrt((N-m)/N)*np.kron([0,1],A1)
    psi=full@psi0
    Mx=psi.reshape(2*dc,de); sv=np.linalg.svd(Mx,compute_uv=False); sv=sv[sv>1e-12]
    unit=np.abs(U.conj().T@U-np.eye(dc*de)).max()
    # exchanges: pieces j <-> k on (site1+counter) side and on the rest
    lab=[(0,j) for j in range(m)]+[(1,j-m) for j in range(m,N)]
    worst=0
    for j,k in itertools.combinations(range(N),2):
        Pa=np.eye(2*dc); ia=lab[j][0]*dc+lab[j][1]; ib=lab[k][0]*dc+lab[k][1]; Pa[[ia,ib]]=Pa[[ib,ia]]
        Pe=np.eye(de); Pe[[j,k]]=Pe[[k,j]]
        worst=max(worst,abs(abs(psi.conj()@np.kron(Pa,Pe)@psi)-1))
    print('K3 (m,N)=(%d,%d): operation unitary (miss %.0e), identity on site 1; pieces %d, weights %s; exchanges undone, worst miss %.1e; odds m/N = %.4f = amplitude squared %.4f'%(m,N,unit,len(sv),np.round(sv**2,4).tolist(),worst,m/N,abs(np.sqrt(m/N))**2))
# K4
X=s[0]
for a0 in(np.sqrt(.5),np.sqrt(.6),np.sqrt(.8),np.sqrt(.95),1.0):
    a1=np.sqrt(1-a0**2); psi=np.array([a0,0,0,a1],complex)
    # best overlap over all operations U at site 2: sum of singular values of M, M_kl = sum psi*_{k'l'} X_{k'k} psi_{kl}...
    A=psi.reshape(2,2); Mm=A.conj().T@X@A      # <psi|(X x U)|psi> = trace(U^T-like @ Mm)
    best=np.linalg.svd(Mm,compute_uv=False).sum()
    print('K4 amplitudes %.3f, %.3f: best undoing reaches %.4f ; 2 a0 a1 = %.4f'%(a0,a1,best,2*a0*a1))
a=np.array([1/3,2/3]); print('K5 at (1,3): this route %.4f ; plain size %.4f ; fourth power %.4f'%(1/3,np.sqrt(a[0])/np.sqrt(a).sum(),a[0]**2/(a**2).sum()))
