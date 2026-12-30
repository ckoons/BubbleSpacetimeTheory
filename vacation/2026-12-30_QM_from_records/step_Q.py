import numpy as np
rng=np.random.default_rng(8); n=5
def dot(a,b): return (a*b).sum()                     # plain product, no conjugate
def radial(z):
    m=np.vdot(z,z).real; q=abs(dot(z,z)); r=np.sqrt(max(m*m-q*q,0)); return np.sqrt(m+r),np.sqrt(max(m-r,0))
def defining(z): m=np.vdot(z,z).real; return 1-2*m+abs(dot(z,z))**2
def trip():
    a=rng.normal(size=n);a/=np.linalg.norm(a); b=rng.normal(size=n); b-=(b@a)*a; b/=np.linalg.norm(b); return (a+1j*b)/2
# Q1
w1=0; inside=True
for _ in range(5000):
    e=trip(); s1,s2=sorted(rng.uniform(0,1,2),reverse=True); th=rng.uniform(0,2*np.pi)
    z=np.exp(1j*rng.uniform(0,2*np.pi))*(s1*e+s2*np.exp(1j*th)*e.conj())
    r1,r2=radial(z); w1=max(w1,abs(r1-s1),abs(r2-s2),abs(defining(z)-(1-s1**2)*(1-s2**2))); inside&= defining(z)>0 and np.vdot(z,z).real<1
print('Q1 radial values recovered and (1-s1^2)(1-s2^2) identity: worst miss %.1e ; all such points inside: %s'%(w1,inside))
# Q2
w2=0; w2b=0; rim=0
for _ in range(5000):
    e=trip(); w=np.sqrt(rng.uniform())*np.exp(1j*rng.uniform(0,2*np.pi)); z=e+w*e.conj()
    r1,r2=radial(z); w2=max(w2,abs(defining(z)),abs(r1-1),abs(r2-abs(w)))
    zr=e+np.exp(1j*rng.uniform(0,2*np.pi))*e.conj(); r1,r2=radial(zr); rim=max(rim,abs(r1-1),abs(r2-1))
    # a rim point is a phase times a real unit vector
    ph=np.sqrt(dot(zr,zr)); u=zr/ph; w2b=max(w2b,np.abs(u.imag).max(),abs(np.linalg.norm(u.real)-1))
print('Q2 disc points e + w e*: on the edge (defining function 0, s1 = 1, s2 = |w|): worst miss %.1e ; rim: both pinned, miss %.1e ; rim point = phase x real unit vector, miss %.1e'%(w2,rim,w2b))
# every edge point lies on such a disc: recover e from a random edge point
w2c=0
for _ in range(2000):
    e=trip(); s2=rng.uniform(0,.99); th=rng.uniform(0,2*np.pi); g=np.exp(1j*rng.uniform(0,2*np.pi)); z=g*(e+s2*np.exp(1j*th)*e.conj())
    # solve z = e' + w e'* : e' = (z - w z*)/(1-|w|^2) with w = z.z
    w=dot(z,z); ep=(z-w*z.conj())/(1-abs(w)**2)
    w2c=max(w2c,abs(dot(ep,ep)),abs(np.vdot(ep,ep).real-.5),np.abs(ep+w*ep.conj()-z).max())
print('   every edge point with s2 < 1 lies on exactly such a disc (centre recovered from the point): worst miss %.1e'%w2c)
# Q3
e=trip(); eb=e.conj()
D=np.eye(n)/2+np.outer(e,eb)-np.outer(eb,e)          # z -> z/2 + (z.e*) e - (e.z) e*
ev=np.sort(np.linalg.eigvals(D).real)
print('Q3 weights around e:',np.round(ev,6).tolist(),' ; {e,e,e} = e:',np.allclose(D@e,e),' ; e* has weight 0:',np.allclose(D@eb,0))
# Q4: dimension of the family of e (constraints e.e = 0 (2 real), |e|^2 = 1/2 (1 real)) by Jacobian rank
x=np.concatenate([e.real,e.imag])
def cons(x):
    z=x[:n]+1j*x[n:]; return np.array([dot(z,z).real,dot(z,z).imag,np.vdot(z,z).real-.5])
Jm=np.array([(cons(x+1e-6*np.eye(2*n)[k])-cons(x-1e-6*np.eye(2*n)[k]))/2e-6 for k in range(2*n)]).T
print('Q4 family of discs: %d real dimensions (10 - %d constraints) ; disc: 2 ; edge: %d'%(2*n-np.linalg.matrix_rank(Jm,tol=1e-6),np.linalg.matrix_rank(Jm,tol=1e-6),2*n-np.linalg.matrix_rank(Jm,tol=1e-6)+2))
