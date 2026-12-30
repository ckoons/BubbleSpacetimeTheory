import numpy as np, itertools
rng=np.random.default_rng(1)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
I2=np.eye(2)
sing=np.array([0,1,-1,0],complex)/np.sqrt(2)
W=[sing]+[np.kron(s[k],I2)@sing for k in range(3)]     # null word, then word with odd axis k
for k,w in enumerate(W):
    print('word',k,'joint records',[int(round((w.conj()@np.kron(s[i],s[i])@w).real)) for i in range(3)])
def hyper(a):
    g=lambda i,j,k:a[i,j,k]
    return (g(0,0,0)**2*g(1,1,1)**2+g(0,0,1)**2*g(1,1,0)**2+g(0,1,0)**2*g(1,0,1)**2+g(1,0,0)**2*g(0,1,1)**2
      -2*(g(0,0,0)*g(0,0,1)*g(1,1,0)*g(1,1,1)+g(0,0,0)*g(0,1,0)*g(1,0,1)*g(1,1,1)+g(0,0,0)*g(1,0,0)*g(0,1,1)*g(1,1,1)
          +g(0,0,1)*g(0,1,0)*g(1,0,1)*g(1,1,0)+g(0,0,1)*g(1,0,0)*g(0,1,1)*g(1,1,0)+g(0,1,0)*g(1,0,0)*g(0,1,1)*g(1,0,1))
      +4*(g(0,0,0)*g(0,1,1)*g(1,0,1)*g(1,1,0)+g(0,0,1)*g(0,1,0)*g(1,0,0)*g(1,1,1)))
words=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
worst=0
for _ in range(1000):
    c=rng.normal(size=4)+1j*rng.normal(size=4); a=np.zeros((2,2,2),complex)
    for cw,w in zip(c,words): a[w]=cw
    worst=max(worst,abs(hyper(a)-4*np.prod(c)))
print('I1 invariant minus 4 x product of coefficients, worst of 1000: %.1e'%worst)
def ranks(c):
    a=np.zeros((2,2,2),complex)
    for cw,w in zip(c,words): a[w]=cw
    return [np.linalg.matrix_rank(np.moveaxis(a,i,0).reshape(2,4)) for i in range(3)],abs(hyper(a))
for name,c in(('four words',[1,1,1,1]),('three words',[0,1,1,1]),('two words',[1,1,0,0]),('one word',[1,0,0,0])):
    r,h=ranks(c); print('   %-12s leg ranks %s invariant %.1f'%(name,r,h))
print('I2 each single word, one site alone (should be 0.5, 0.5):',[np.round(np.linalg.eigvalsh(np.einsum('ab,cb->ac',w.reshape(2,2),w.reshape(2,2).conj())),6).tolist() for w in W])
def spinor(m):
    w,v=np.linalg.eigh(sum(m[i]*s[i] for i in range(3))); return v[:,1]
e3=0;e4=0;nullmax=0
for _ in range(5000):
    a=rng.normal(size=3);a/=np.linalg.norm(a); b=rng.normal(size=3);b/=np.linalg.norm(b)
    psi=np.kron(spinor(a),spinor(b)); e3=max(e3,abs(abs(W[0].conj()@psi)**2-(1-a@b)/4))
    psi=np.kron(spinor(a),spinor(a)); wt=[abs(w.conj()@psi)**2 for w in W]
    nullmax=max(nullmax,wt[0]); e4=max(e4,max(abs(wt[k+1]-(1-a[k]**2)/2) for k in range(3)))
print('I3 null-word weight minus (1-a.b)/4, worst of 5000: %.1e'%e3)
print('I4 same state at both sites: null weight max %.1e ; written weights minus (1-m_k^2)/2, worst %.1e'%(nullmax,e4))
for name,m in(('along axis 3',[0,0,1]),('along the diagonal',np.ones(3)/np.sqrt(3)),('45 deg between axes 1 and 2',[1/np.sqrt(2),1/np.sqrt(2),0])):
    psi=np.kron(spinor(np.array(m,float)),spinor(np.array(m,float))); print('   %-28s weights null, odd1, odd2, odd3:'%name,np.round([abs(w.conj()@psi)**2 for w in W],4).tolist())
