import numpy as np, itertools, math
rng=np.random.default_rng(10)
print('=== W4: topology ===')
def winding(pts,p):
    d=pts-p; a=np.unwrap(np.arctan2(d[:,1],d[:,0])); return (a[-1]-a[0])/(2*np.pi)
t=np.linspace(0,2*np.pi,4001)
for turns in(1,2,-3):
    vals=[]
    for _ in range(200):
        r=1+0.4*np.sin(rng.integers(1,6)*t+rng.uniform(0,6))*rng.uniform(0,1)     # wobbly loop, never reaching the origin
        c=rng.uniform(-.3,.3,2)
        pts=np.c_[r*np.cos(turns*t)+c[0]*0,r*np.sin(turns*t)+c[1]*0]
        vals.append(winding(pts,np.array([0.0,0.0])))
    print('W4a loop of %+d turns round the point, 200 random deformations: count min %.6f max %.6f'%(turns,min(vals),max(vals)))
far=winding(np.c_[np.cos(t),np.sin(t)],np.array([3.0,0.0])); print('    point outside the loop: %.6f'%far)
def link(A,B):
    dA=np.roll(A,-1,0)-A; dB=np.roll(B,-1,0)-B; mA=A+dA/2; mB=B+dB/2
    R=mA[:,None,:]-mB[None,:,:]; cr=np.cross(dA[:,None,:],dB[None,:,:]); return (np.einsum('ijk,ijk->ij',cr,R)/np.linalg.norm(R,axis=2)**3).sum()/(4*np.pi)
u=np.linspace(0,2*np.pi,1200,endpoint=False)
C1=np.c_[np.cos(u),np.sin(u),0*u]; C2=np.c_[1+np.cos(u),0*u,np.sin(u)]; C3=np.c_[5+np.cos(u),0*u,np.sin(u)]
C4=np.c_[1+np.cos(2*u)*(1+0.2*np.cos(u)),0.2*np.sin(u),np.sin(2*u)*(1+0.2*np.cos(u))]
print('W4b linking count: linked once %.4f ; apart %.4f ; second loop going round twice %.4f'%(link(C1,C2),link(C1,C3),link(C1,C4)))
tre=np.array([[2,-1,-1],[-1,2,-1],[-1,-1,2]]); print('    trefoil diagram determinant %d ; round loop 1'%round(abs(np.linalg.det(tre[:2,:2]))))
print('=== W2: tensor operator on the words ===')
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2)
J=[np.kron(x,x) for x in s]; sing=np.array([0,1,-1,0],complex)/np.sqrt(2); W=[sing]+[np.kron(s[k],I2)@sing for k in range(3)]
worst=0
for _ in range(500):
    r=rng.normal(size=3); r/=np.linalg.norm(r); sr=sum(r[i]*s[i] for i in range(3))
    S12=3*np.kron(sr,sr)-sum(J)
    a=np.cross(r,rng.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(r,a)
    Jr=np.kron(sr,sr); Ja=np.kron(sum(a[i]*s[i] for i in range(3)),sum(a[i]*s[i] for i in range(3))); Jb=np.kron(sum(b[i]*s[i] for i in range(3)),sum(b[i]*s[i] for i in range(3)))
    worst=max(worst,np.abs(S12-(2*Jr-Ja-Jb)).max())
S12=3*J[2]-sum(J)
print('W2a identity 3(s1.r)(s2.r) - s1.s2 = 2 J_r - J_a - J_b, worst miss over 500 directions: %.1e'%worst)
print('    line along axis 3: value on null %.0f ; word with odd axis 3: %.0f ; odd axis 1: %.0f ; odd axis 2: %.0f'%tuple((w.conj()@S12@w).real for w in W))
print('    joint record on the line (axis 3) for those four: %s'%[int(round((w.conj()@J[2]@w).real)) for w in W])
print('=== W1: counting against the table ===')
from mendeleev import element
unit={'ys':1e-24,'zs':1e-21,'as':1e-18,'fs':1e-15,'ps':1e-12,'ns':1e-9,'us':1e-6,'ms':1e-3,'s':1,'m':60,'min':60,'h':3600,'d':86400,'y':3.156e7,'ky':3.156e10,'My':3.156e13,'Gy':3.156e16,'Ty':3.156e19,'Py':3.156e22,'Ey':3.156e25,'Zy':3.156e28,'Yy':3.156e31}
bound=[]; stable=[]; odd=set()
for Z in range(1,119):
    for iso in element(Z).isotopes:
        A=iso.mass_number; N=A-Z
        if A<2: continue
        if not iso.is_radioactive: bound.append((Z,N,True)); stable.append((Z,N)); continue
        if iso.half_life is None: continue
        if iso.half_life_unit not in unit: odd.add(iso.half_life_unit); continue
        if iso.half_life*unit[iso.half_life_unit]>1e-12: bound.append((Z,N,False))
print('    half-life units not recognised (treated as not bound):',sorted(odd))
print('    bound nuclei in the table (A >= 2):',len(bound),'; not radioactive:',len(stable))
ratios=[(N/Z,Z,N) for Z,N,_ in bound]
mx=max(ratios); mn=min(ratios)
sym=lambda Z:element(Z).symbol
print('W1a neutrons per proton: least %.4f (%s-%d) ; most %.4f (%s-%d)'%(mn[0],sym(mn[1]),mn[1]+mn[2],mx[0],sym(mx[1]),mx[1]+mx[2]))
top=sorted(ratios,reverse=True)[:6]; print('    six most neutron-rich:',['%s-%d %.3f'%(sym(z),z+n,r) for r,z,n in top])
low=sorted(ratios)[:6]; print('    six most proton-rich:',['%s-%d %.3f'%(sym(z),z+n,r) for r,z,n in low])
print('    hydrogen, bound:',['H-%d'%(1+n) for z,n,_ in bound if z==1],'; helium:',['He-%d'%(2+n) for z,n,_ in bound if z==2])
st=[(N/Z,Z,N) for Z,N in stable]
print('W1d not-radioactive nuclei: least %.3f (%s-%d) most %.3f (%s-%d) ; count above 1.5: %d of %d'%(min(st)[0],sym(min(st)[1]),sum(min(st)[1:]),max(st)[0],sym(max(st)[1]),sum(max(st)[1:]),sum(1 for r,_,_ in st if r>1.5),len(st)))
for lo,hi in((1,20),(21,40),(41,60),(61,83)):
    rr=[r for r,z,n in st if lo<=z<=hi]; print('    protons %d-%d: mean neutrons per proton %.3f  -> links used per neutron if every proton uses three: %.2f'%(lo,hi,np.mean(rr),3/np.mean(rr)))
d=[i for i in element(1).isotopes if i.mass_number==2][0]
print('W2b deuteron quadrupole moment in the table:',d.quadrupole_moment,'+-',d.quadrupole_moment_uncertainty,'(barn) ; spin',d.spin)
print('=== W3: tetrahedron of words ===')
signs=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
ang=[math.degrees(math.acos(np.dot(a,b)/3)) for a,b in itertools.combinations(signs,2)]
print('W3b the four zero-parity sign patterns: all six angles',np.round(ang,4).tolist(),'; arccos(-1/3) = %.4f'%math.degrees(math.acos(-1/3)))
