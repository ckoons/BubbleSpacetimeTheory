import numpy as np, itertools
rng=np.random.default_rng(7)
def ops(N,a=1):
    w=np.exp(2j*np.pi*a/N); X=np.roll(np.eye(N),1,axis=0); Z=np.diag(w**np.arange(N))
    F=np.array([[w**(j*k) for k in range(N)] for j in range(N)])/np.sqrt(N); return w,X,Z,F
def H(p): p=p[p>1e-15]; return float(-(p*np.log2(p)).sum())
for N in(2,5,7,137):
    w,X,Z,F=ops(N)
    p1=np.allclose(Z@X,w*X@Z)
    c=F.conj().T@Z@F; d=F.conj().T@X@F
    p2=(np.allclose(c,X) or np.allclose(c,X.conj().T)) and (np.allclose(d,Z) or np.allclose(d,Z.conj().T))
    flat=np.allclose(np.abs(F)**2,1/N)
    worst=1e9
    for _ in range(2000):
        psi=rng.normal(size=N)+1j*rng.normal(size=N)
        if rng.random()<0.5: psi*= (rng.random(N)<rng.random())       # sparse states too
        if np.linalg.norm(psi)<1e-9: continue
        psi/=np.linalg.norm(psi); phi=F.conj().T@psi
        worst=min(worst,H(np.abs(psi)**2)+H(np.abs(phi)**2)-np.log2(N))
    e0=np.eye(N)[0]; eq=H(np.abs(e0)**2)+H(np.abs(F.conj().T@e0)**2)-np.log2(N)
    print('N=%3d  P1 clock.shift = w shift.clock: %s (w = %s)  P2 transform swaps them: %s, definite count is flat over places: %s  P3 least (H_pos + H_count - log2 N) over random states: %.4f ; for a definite place: %.1e'%(N,p1,np.round(w,4),p2,flat,worst,eq))
print('   N=2: clock = diag(1,-1), shift = [[0,1],[1,0]]: the two axes of step A:',np.allclose(ops(2)[2],np.diag([1,-1])) and np.allclose(ops(2)[1],[[0,1],[1,0]]))
for N in(3,5,7,4,6):
    F=ops(N)[3]; zero=0; tot=0; small=1e9
    for k in range(1,N+1):
        for r in itertools.combinations(range(N),k):
            for c in itertools.combinations(range(N),k):
                dt=abs(np.linalg.det(F[np.ix_(r,c)])); tot+=1; small=min(small,dt); zero+= dt<1e-9
    print('P4 N=%d: square blocks %d, with zero determinant %d, smallest |det| %.2e'%(N,tot,zero,small))
def primes(n): return [q for q in range(3,n) if all(q%d for d in range(2,int(q**.5)+1))]
ps=primes(150); okT=True; okL=True; okR=True; okE=True
def tr(p,a): 
    k=np.arange(p); return np.exp(2j*np.pi*a*(k*k%p)/p).sum()/np.sqrt(p)
leg={}
for p in ps:
    t=tr(p,1); okT&= abs(t-(1 if p%4==1 else 1j))<1e-9
    for a in range(1,p):
        r=tr(p,a)/t; e=pow(a,(p-1)//2,p); e=1 if e==1 else -1
        okL&= abs(r-e)<1e-8
    leg[p]={q:int(round((tr(p,q)/t).real)) for q in ps if q!=p}
for p in ps:
    for q in ps:
        if p<q: okR&= leg[p][q]*leg[q][p]==(-1 if (p%4==3 and q%4==3) else 1)
print('P5 trace of F is 1 (p=1 mod 4) or i (p=3 mod 4), all %d odd primes below 150: %s ; trace ratio = square-or-not for every a: %s ; reciprocity for all %d pairs: %s ; p=137: trace %s'%(len(ps),okT,okL,len(ps)*(len(ps)-1)//2,okR,np.round(tr(137,1),6)))
for N in(5,7,137):
    F=ops(N)[3]; ev=np.linalg.eigvals(F); cnt={n:int(np.isclose(ev,v,atol=1e-6).sum()) for n,v in(('1',1),('-1',-1),('i',1j),('-i',-1j))}
    print('P6 N=%d: F^4 = identity: %s ; eigenvalue counts %s'%(N,np.allclose(np.linalg.matrix_power(F,4),np.eye(N)),cnt))
