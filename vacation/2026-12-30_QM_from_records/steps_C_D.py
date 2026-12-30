import numpy as np, math, itertools
from scipy.stats import ortho_group
rng=np.random.default_rng(3)
rules={
 "cos^2 (squares)":            lambda t: math.cos(t)**2,
 "triangle 1 - 2t/pi":         lambda t: 1-2*t/math.pi,
 "cos^4":                      lambda t: math.cos(t)**4,
 "|cos|":                      lambda t: abs(math.cos(t)),
 "cos^2 + 0.05 sin^2(2t)":     lambda t: math.cos(t)**2+0.05*math.sin(2*t)**2,
}
def ang(u,v): return math.acos(min(1,abs(float(u@v))))      # angle between AXES (0..90 deg)
print("STEP C")
print(" C1/C2 three perpendicular alternatives, 20000 random orientations: smallest and largest sum of odds")
psi=np.array([0,0,1.0])
for name,f in rules.items():
    sums=[]
    for _ in range(20000):
        R=ortho_group.rvs(3,random_state=rng)
        sums.append(sum(f(ang(psi,R[:,k])) for k in range(3)))
    print(f"    {name:26s} {min(sums):.6f} .. {max(sums):.6f}   {'ADDS TO ONE' if max(sums)-min(sums)<1e-3 and abs(min(sums)-1)<1e-3 else 'rejected'}")
print(" C3 two perpendicular alternatives in a plane, 20000 orientations")
for name,f in rules.items():
    sums=[f(t)+f(math.pi/2-t) for t in rng.uniform(0,math.pi/2,20000)]
    print(f"    {name:26s} {min(sums):.6f} .. {max(sums):.6f}   {'ADDS TO ONE' if max(sums)-min(sums)<1e-3 and abs(min(sums)-1)<1e-3 else 'rejected'}")
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.array([[1,0],[0,-1]],complex); I2=np.eye(2)
sig=[X,Y,Z]
S=[(np.kron(s,I2)+np.kron(I2,s))/2 for s in sig]; S2=[s@s for s in S]
print(" C4 the three squared pair-sums commute:",all(np.allclose(S2[i]@S2[j],S2[j]@S2[i]) for i in range(3) for j in range(3)))
M=S2[0]+2.3*S2[1]+5.1*S2[2]                     # generic combination to split the joint values
w,v=np.linalg.eigh(M)
words=[]
for k in range(4):
    vec=v[:,k]; words.append(tuple(int(round((vec.conj()@s@vec).real)) for s in S2))
print("    joint values (x,y,z) on the four pair states:",sorted(words))
print("    parity of each word (sum mod 2):",[sum(wd)%2 for wd in sorted(words)])
singlet=np.array([0,1,-1,0],complex)/math.sqrt(2)
print(" C5 word of the pair state with total zero:",tuple(int(round((singlet.conj()@s@singlet).real)) for s in S2))
print("\nSTEP D")
PP=[np.kron(s,s) for s in sig]
A=sum((p+np.eye(4)) @ (p+np.eye(4)) for p in PP)          # zero exactly where every product is -1
w=np.linalg.eigvalsh(A); print(" D1 number of pair states with product -1 on all three axes:",int(np.sum(np.abs(w)<1e-12)))
print(" D2 largest possible value of the sum of the three products:",round(float(np.linalg.eigvalsh(sum(PP)).max()),6),"(+3 would be needed for +1 on all three)")
errs=[]; 
def E(a,b):
    Aop=sum(a[i]*sig[i] for i in range(3)); Bop=sum(b[i]*sig[i] for i in range(3))
    return (singlet.conj()@np.kron(Aop,Bop)@singlet).real
for _ in range(5000):
    a=rng.normal(size=3); a/=np.linalg.norm(a); b=rng.normal(size=3); b/=np.linalg.norm(b)
    errs.append(abs(E(a,b)+a@b))
print(f" D3 largest difference between E(a,b) and -cos(angle) over 5000 random pairs: {max(errs):.2e}")
ts=np.linspace(0,2*math.pi,4001)[:-1]; a=np.array([0,0,1.0])
Et=np.array([E(a,np.array([math.sin(t),0,math.cos(t)])) for t in ts])
h=[2*np.mean(Et*np.cos(k*ts)) for k in (1,2,3,5)]
print("    harmonics of E(t) (1st, 2nd, 3rd, 5th):",np.round(h,12))
a,a2=np.array([0,0,1.0]),np.array([1.0,0,0]); b=np.array([1,0,1.0])/math.sqrt(2); b2=np.array([-1,0,1.0])/math.sqrt(2)
print(f" D4 S at 45 degree spacing: {abs(E(a,b)+E(a,b2)+E(a2,b)-E(a2,b2)):.6f} (2 sqrt 2 = {2*math.sqrt(2):.6f})")
