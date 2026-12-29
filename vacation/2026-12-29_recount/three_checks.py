import numpy as np, itertools
np.set_printoptions(precision=3, suppress=True)
print("C1. Peirce split of the tube's real form R^{1,4} (T2625): product (t,x)o(s,y) = (ts + x.y, t y + s x)")
def L(a):                       # multiplication by a, as a 5x5 matrix; index 0 = time
    M=np.zeros((5,5)); t,x=a[0],a[1:]
    M[0,0]=t; M[0,1:]=x; M[1:,0]=x; M[1:,1:]=t*np.eye(4); return M
c=np.array([.5,.5,0,0,0])       # idempotent: half of (time + one space direction)
print("   c o c = c:",np.allclose(L(c)@c,c))
w,v=np.linalg.eigh(L(c)); print("   eigenvalues of multiplication by c:",np.round(w,3))
half=v[:,np.isclose(w,.5)]
print("   the half-eigenspace (the slot) has dimension",half.shape[1],"and its time and chosen-space components are",np.round(np.abs(half[:2]).max(),12))
print("   so: slot = the three space directions other than the chosen one; frame plane = time + chosen space direction")
print("   descent (4,1)->(3,1)->(2,1)->(1,1) drops three space directions and leaves that plane: 5 - 3 = 2 = rank")

print("\nC2. Which combinations of slot axes lie in K-types with lambda_2 = 0 (A1: only those have a boundary value)")
def gens(n):
    G=[]
    for i,j in itertools.combinations(range(n),2):
        A=np.zeros((n,n)); A[i,j]=1; A[j,i]=-1; G.append(A)
    return G
G5=gens(5)
def casimir_on(vecs, rank):     # quadratic Casimir of so(5) on tensors of given rank (flattened)
    n=5; dim=n**rank; C=np.zeros((dim,dim))
    for A in G5:
        T=np.zeros((dim,dim))
        for k in range(rank):
            ops=[np.eye(n)]*rank; ops[k]=A
            M=ops[0]
            for o in ops[1:]: M=np.kron(M,o)
            T+=M
        C-=T@T
    return [float(v@C@v/(v@v)) for v in vecs]
# so(5) Casimir values: weight (a,b) -> a(a+3)+b(b+1):  (1,0)=4  (2,0)=10  (1,1)=6  (0,0)=0
e=np.eye(5)
single=e[2]                                                   # one slot axis
length=sum(np.kron(e[i],e[i]) for i in (2,3,4))               # delta on the slot
trace5=sum(np.kron(e[i],e[i]) for i in range(5))
length_tl=length-(3/5)*trace5                                 # its traceless part
vol=np.zeros(125)
for p in itertools.permutations((2,3,4)):
    s=np.linalg.det(np.eye(3)[[q-2 for q in p]]); vol+=s*np.kron(np.kron(e[p[0]],e[p[1]]),e[p[2]])
print("   single axis        : Casimir",np.round(casimir_on([single],1),6),"-> (1,0), lambda_2 = 0: HAS a boundary value")
print("   length, trace part : Casimir",np.round(casimir_on([trace5],2),6),"-> (0,0), lambda_2 = 0: HAS a boundary value")
print("   length, other part : Casimir",np.round(casimir_on([length_tl],2),6),"-> (2,0), lambda_2 = 0: HAS a boundary value")
print("   volume (all three) : Casimir",np.round(casimir_on([vol],3),6),"-> (1,1), lambda_2 = 1: NO boundary value")
plane=np.kron(e[0],e[1])-np.kron(e[1],e[0])
print("   area of the frame plane: Casimir",np.round(casimir_on([plane],2),6),"-> (1,1): the same type as the volume (they are duals in five dimensions)")

print("\nC3. How the five real directions turn under the slot's rotations, against what the colour group needs")
S=[np.zeros((5,5)) for _ in range(3)]
for k,(i,j) in enumerate([(2,3),(2,4),(3,4)]): S[k][i,j]=1; S[k][j,i]=-1
C=-sum(A@A for A in S); print("   slot rotations on the five directions: Casimir eigenvalues",np.round(np.linalg.eigvalsh(C),3),"-> 1 + 1 + 3")
# colour group's eight under its rotation subgroup (Gell-Mann 2,5,7)
l=np.zeros((8,3,3),complex)
l[0][0,1]=l[0][1,0]=1; l[1][0,1]=-1j; l[1][1,0]=1j; l[2][0,0]=1; l[2][1,1]=-1
l[3][0,2]=l[3][2,0]=1; l[4][0,2]=-1j; l[4][2,0]=1j; l[5][1,2]=l[5][2,1]=1; l[6][1,2]=-1j; l[6][2,1]=1j
l[7]=np.diag([1,1,-2])/np.sqrt(3)
def ad(X): return np.array([[np.trace(l[a]@(X@l[b]-l[b]@X)).real/2 for b in range(8)] for a in range(8)])
R=[ad(-0.5j*l[k]) for k in (1,4,6)]
C8=-sum(A@A for A in R); print("   colour group's eight under its rotations: Casimir eigenvalues",np.round(np.linalg.eigvalsh(C8),3),"-> 3 + 5 (2 = rotations, 6 = the five others)")
print("   needed for S3: the five directions as one five-fold piece (Casimir 6 five times). Found: 0, 0, 2, 2, 2.")
