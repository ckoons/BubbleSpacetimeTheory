import numpy as np
rng=np.random.default_rng(6)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2)
sing=np.array([0,1,-1,0],complex)/np.sqrt(2); W=[sing]+[np.kron(s[k],I2)@sing for k in range(3)]
def S(r):
    w=np.linalg.eigvalsh(r); w=w[w>1e-13]; return float(-(w*np.log2(w)).sum())
def h(q): return 0.0 if q<1e-13 or q>1-1e-13 else float(-q*np.log2(q)-(1-q)*np.log2(1-q))
def H(p): p=np.array(p); p=p[p>1e-13]; return float(-(p*np.log2(p)).sum())
def parts(p):
    rho=sum(pi*np.outer(w,w.conj()) for pi,w in zip(p,W)); r4=rho.reshape(2,2,2,2)
    ra=np.einsum('ikjk->ij',r4); rb=np.einsum('kikj->ij',r4)
    return rho,S(ra),S(rb),S(rho)
def axis_info(rho,i):
    w,v=np.linalg.eigh(s[i]); P=[np.outer(v[:,k],v[:,k].conj()) for k in range(2)]
    joint=np.array([[np.trace(rho@np.kron(P[a],P[b])).real for b in range(2)] for a in range(2)])
    pa=joint.sum(1); pb=joint.sum(0); mi=sum(joint[a,b]*np.log2(joint[a,b]/(pa[a]*pb[b])) for a in range(2) for b in range(2) if joint[a,b]>1e-13)
    return mi, joint[0,0]+joint[1,1]
w1=w3=0
for _ in range(3000):
    p=rng.dirichlet(np.ones(4)); rho,sa,sb,sab=parts(p)
    w1=max(w1,abs(sa-1),abs(sb-1),abs(sab-H(p)),abs((sa+sb-sab)-(2-H(p))))
    for i in range(3):
        mi,q=axis_info(rho,i); w3=max(w3,abs(mi-(1-h(q))))
print('O1 site entropies 1 bit, pair entropy H(p), mutual information 2 - H(p): worst miss %.1e (3000 random p)'%w1)
print('O3 per-axis mutual information minus (1 - h(q_i)): worst miss %.1e'%w3)
for name,p in(('null known',[1,0,0,0]),('word 1 known',[0,1,0,0]),('nothing known',[.25]*4),('three written, equal',[0,1/3,1/3,1/3]),('free-neutron routes',[0.1701,0.2766,0.2766,0.2767])):
    rho,sa,sb,sab=parts(p); ax=[axis_info(rho,i) for i in range(3)]
    print('   %-22s H = %.4f bits ; mutual information = %.4f ; per axis %s ; agree-odds per axis %s'%(name,H(p),sa+sb-sab,np.round([a[0] for a in ax],4).tolist(),np.round([a[1] for a in ax],4).tolist()))
print('O5 ln 3 in bits: %.4f'%np.log2(3))
