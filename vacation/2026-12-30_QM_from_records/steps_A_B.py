import numpy as np, itertools, math
from scipy.optimize import minimize
np.set_printoptions(precision=4, suppress=True)
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.array([[1,0],[0,-1]],complex); I2=np.eye(2)
def gens(n):
    """n mutually anticommuting operations, each of square +1 (Jordan-Wigner). Size 2^(n//2)."""
    m=n//2; G=[]
    for k in range(m):
        for P in (X,Y):
            ops=[Z]*k+[P]+[I2]*(m-k-1); M=ops[0]
            for o in ops[1:]: M=np.kron(M,o)
            G.append(M)
    if n%2==1:
        M=Z
        for _ in range(m-1): M=np.kron(M,Z)
        G.append(M)
    return G
def rank_of_products(G):
    d=G[0].shape[0]; els=[]
    for r in range(len(G)+1):
        for c in itertools.combinations(range(len(G)),r):
            M=np.eye(d,dtype=complex)
            for i in c: M=M@G[i]
            els.append(M.flatten())
    A=np.array(els); A=np.concatenate([A.real,A.imag],axis=1)
    return len(els), np.linalg.matrix_rank(A)
print("STEP A")
e=gens(3)
print(" squares +1:",all(np.allclose(g@g,np.eye(2)) for g in e)," pairs anticommute:",all(np.allclose(e[i]@e[j],-e[j]@e[i]) for i in range(3) for j in range(3) if i!=j))
n,r=rank_of_products(e); print(f" A1 products: {n} elements, {r} independent")
V=e[0]@e[1]@e[2]
print(" A2 V commutes with each axis:",all(np.allclose(V@g,g@V) for g in e),"; V V = -1:",np.allclose(V@V,-np.eye(2)))
print(" A3 e1e2 = V e3:",np.allclose(e[0]@e[1],V@e[2]),"; e2e3 = V e1:",np.allclose(e[1]@e[2],V@e[0]),"; e3e1 = V e2:",np.allclose(e[2]@e[0],V@e[1]))
Pp=[(np.eye(2)+g)/2 for g in e]; Pm=[(np.eye(2)-g)/2 for g in e]
print(" A4 idempotent:",all(np.allclose(P@P,P) for P in Pp+Pm),"; exclusive:",all(np.allclose(Pp[i]@Pm[i],0) for i in range(3)),"; add to one:",all(np.allclose(Pp[i]+Pm[i],np.eye(2)) for i in range(3)))
rng=np.random.default_rng(0); vals=[]
for _ in range(2000):
    v=rng.normal(size=2)+1j*rng.normal(size=2); v/=np.linalg.norm(v)
    vals.append(sum((v.conj()@g@v).real**2 for g in e))
print(f" A5 <e1>^2+<e2>^2+<e3>^2 over 2000 random states: min {min(vals):.6f}, max {max(vals):.6f}")
print(" C1 commuting axes (order does not matter): triple squared = +1 always (each axis squares to +1 and they commute); no square root of -1")
print(" C2 number of axes n | product of all central? | its square")
for n in range(2,8):
    G=gens(n); d=G[0].shape[0]; W=np.eye(d,dtype=complex)
    for g in G: W=W@g
    ok=all(np.allclose(g@g,np.eye(d)) for g in G) and all(np.allclose(G[i]@G[j],-G[j]@G[i]) for i in range(n) for j in range(i))
    assert ok
    central=all(np.allclose(W@g,g@W) for g in G); sq=(W@W)[0,0].real
    print(f"    n={n} | {central} | {sq:+.0f}")
print("\nSTEP B")
def chsh(E,x): a,a2,b,b2=x; return E(a-b)+E(a-b2)+E(a2-b)-E(a2-b2)
def best(E):
    bestv=0; bestx=None
    for s in range(200):
        x0=np.random.default_rng(s).uniform(0,2*math.pi,4)
        res=minimize(lambda x:-abs(chsh(E,x)),x0,method='Nelder-Mead',options={'xatol':1e-9,'fatol':1e-12,'maxiter':4000})
        if -res.fun>bestv: bestv=-res.fun; bestx=res.x
    return bestv,bestx
# B1: shared random direction on a circle, each site records the sign along its axis
N=400000; lam=np.random.default_rng(5).uniform(0,2*math.pi,N)
ts=np.linspace(0,math.pi,7)
print(" B1 sign records, E(t) simulated vs 1-2t/pi:",[ (round(float(np.mean(np.sign(np.cos(lam))*np.sign(np.cos(lam-t)))),3), round(1-2*t/math.pi,3)) for t in ts])
tri=lambda t: 1-2*abs(((t+math.pi)%(2*math.pi))-math.pi)/math.pi
v,x=best(tri); print(f"    largest S for the triangle: {v:.4f}")
v,x=best(math.cos); d=np.degrees(np.mod(x-x[0],2*math.pi)); print(f" B2 single harmonic cos t: largest S = {v:.5f} (2 sqrt 2 = {2*math.sqrt(2):.5f}); angles relative to the first: {np.round(d,1)}")
print(" B3 E = (1-b) cos t + b cos 3t:")
for b in (-0.2,-0.125,-0.1,-0.05,0,0.05,0.1,0.2):
    Eb=lambda t,b=b:(1-b)*math.cos(t)+b*math.cos(3*t)
    mx=max(abs(Eb(t)) for t in np.linspace(0,math.pi,20001))
    v,_=best(Eb); print(f"    b = {b:+.2f}: largest S = {v:.4f}; largest |E| = {mx:.4f} ({'admissible' if mx<=1+1e-9 else 'NOT admissible: exceeds 1'})")
tt=np.linspace(-math.pi,math.pi,200001); f=np.array([tri(t) for t in tt])
c1=np.trapezoid(f*np.cos(tt),tt)/math.pi; c3=np.trapezoid(f*np.cos(3*tt),tt)/math.pi
print(f" B4 triangle's harmonics: first {c1:.5f} (8/pi^2 = {8/math.pi**2:.5f}), third {c3:.5f} (8/(9 pi^2) = {8/(9*math.pi**2):.5f}); all positive")
