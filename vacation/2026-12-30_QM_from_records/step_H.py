import numpy as np, itertools
np.random.seed(0)
def R(M):  # complex n x n -> real 2n x 2n
    return np.block([[M.real,-M.imag],[M.imag,M.real]])
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
e=[R(x) for x in s]; I4=np.eye(4); I=np.eye(16)
E=[np.kron(x,I4) for x in e]; F=[np.kron(I4,x) for x in e]
G=E+F
# H-1, H-2 as inputs: verify
ok1=all(np.allclose(g@g,I) for g in G)
ok2=all(np.allclose(E[i]@E[j]+E[j]@E[i],0) and np.allclose(F[i]@F[j]+F[j]@F[i],0) for i in range(3) for j in range(3) if i!=j)
ok3=all(np.allclose(E[i]@F[j],F[j]@E[i]) for i in range(3) for j in range(3))
print('inputs: squares',ok1,' anticommute within site',ok2,' commute across sites',ok3)
mons=[]
for bits in itertools.product((0,1),repeat=6):
    M=I.copy()
    for b,g in zip(bits,G):
        if b: M=M@g
    mons.append(M.flatten())
print('H1 independent elements:',np.linalg.matrix_rank(np.array(mons)))
V1=E[0]@E[1]@E[2]; V2=F[0]@F[1]@F[2]; Z=V1@V2
print('H2 V1,V2 central:',all(np.allclose(V@g,g@V) for V in(V1,V2) for g in G),' V1^2=-1:',np.allclose(V1@V1,-I),' V2^2=-1:',np.allclose(V2@V2,-I),' Z^2=+1:',np.allclose(Z@Z,I))
def half(sign):
    P=(I+sign*Z)/2; w,v=np.linalg.eigh(P); return v[:,w>0.5]
for name,sign in(('same-handed (Z=-1)',-1),('opposite-handed (Z=+1)',+1)):
    B=half(sign); print(name,': real dimension',B.shape[1],'-> complex',B.shape[1]//2)
    r=lambda M:B.T@M@B
    alg=np.linalg.matrix_rank(np.array([ (B.T@m.reshape(16,16)@B).flatten() for m in mons]))
    print('   independent elements acting on it:',alg,'(4x4 complex = 32)')
    J=[r(E[i]@F[i]) for i in range(3)]
    print('   joint records commute:',all(np.allclose(J[i]@J[j],J[j]@J[i]) for i in range(3) for j in range(3)),' product = Z:',np.allclose(J[0]@J[1]@J[2],sign*np.eye(B.shape[1])))
    for pat in itertools.product((-1,1),repeat=3):
        P=np.eye(B.shape[1])
        for i in range(3): P=P@(np.eye(B.shape[1])+pat[i]*J[i])/2
        d=int(round(np.trace(P)))
        if d: print('   pattern',pat,'real dim',d,'= complex',d//2)
    for label,pat in(('opposite on all three',(-1,-1,-1)),('same on all three',(1,1,1))):
        P=np.eye(B.shape[1])
        for i in range(3): P=P@(np.eye(B.shape[1])+pat[i]*J[i])/2
        if round(np.trace(P))==0: print('  ',label,': impossible'); continue
        w,v=np.linalg.eigh((P+P.T)/2); S=v[:,w>0.5]
        worst=0; marg=0; spread=0
        for _ in range(2000):
            a=np.random.randn(3);a/=np.linalg.norm(a); b=np.random.randn(3);b/=np.linalg.norm(b)
            A=r(sum(a[i]*E[i] for i in range(3))); Bm=r(sum(b[i]*F[i] for i in range(3)))
            c=np.random.randn(S.shape[1]); psi=S@(c/np.linalg.norm(c))
            val=psi@A@Bm@psi; worst=max(worst,abs(abs(val)-abs(a@b))); sg=np.sign(val*(a@b))
            marg=max(marg,abs(psi@A@psi),abs(psi@Bm@psi))
        def Ecorr(ta,tb):
            a=np.array([np.cos(ta),0,np.sin(ta)]); b=np.array([np.cos(tb),0,np.sin(tb)])
            psi=S[:,0]; return psi@r(sum(a[i]*E[i] for i in range(3)))@r(sum(b[i]*F[i] for i in range(3)))@psi
        d=np.pi/180; a0,a1,b0,b1=0,90*d,45*d,135*d
        Sv=abs(Ecorr(a0,b0)-Ecorr(a0,b1)+Ecorr(a1,b0)+Ecorr(a1,b1))
        print('  ',label,': states',S.shape[1]//2,' average =',('+' if sg>0 else '-')+'cos, worst miss %.1e'%worst,' one-site averages max %.1e'%marg,' four-setting sum %.4f'%Sv)
# K2: anticommuting across sites (six mutually anticommuting generators)
def jw(n):
    X,Y,Zp=s; g=[]; k=n//2
    for j in range(k):
        for P in(X,Y):
            m=np.array([[1]],complex)
            for t in range(k): m=np.kron(m, Zp if t<j else (P if t==j else np.eye(2)))
            g.append(m)
    return g
g6=jw(6); A=g6[:3]; Bg=g6[3:]; W1=A[0]@A[1]@A[2]
print('K2 anticommuting sites: triple product central?',all(np.allclose(W1@x,x@W1) for x in g6),
      ' site writes commute?',np.allclose((np.eye(8)+A[0])@(np.eye(8)+Bg[0]),(np.eye(8)+Bg[0])@(np.eye(8)+A[0])))
