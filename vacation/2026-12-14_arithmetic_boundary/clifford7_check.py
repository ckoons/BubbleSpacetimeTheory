import numpy as np, itertools
# 7 anticommuting 8x8 gamma matrices: Pauli tensor products
s0=np.eye(2);sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1])
k=lambda *m: np.kron(np.kron(m[0],m[1]),m[2])
G=[k(sx,s0,s0),k(sy,s0,s0),k(sz,sx,s0),k(sz,sy,s0),k(sz,sz,sx),k(sz,sz,sy),k(sz,sz,sz)]
ok=all(np.allclose(G[i]@G[j]+G[j]@G[i],2*(i==j)*np.eye(8)) for i in range(7) for j in range(7))
print("Clifford relations {g_i,g_j}=2δ_ij:",ok)
prods=[]
for r in range(8):
    for S in itertools.combinations(range(7),r):
        M=np.eye(8,dtype=complex)
        for i in S: M=M@G[i]
        prods.append(M.ravel())
P=np.array(prods); rk=np.linalg.matrix_rank(P)
print("monomials:",len(prods),"(=2^7)  image rank on S:",rk,"(=64 means Cl(7) -> End(S) onto)")
w=G[0]@G[1]@G[2]@G[3]@G[4]@G[5]@G[6]
print("omega central:",all(np.allclose(w@g,g@w) for g in G)," omega =",np.round(w[0,0],6),"x I" if np.allclose(w,w[0,0]*np.eye(8)) else "")
print("=> Cl(7) = End(S+) + End(S-) (omega = +/- scalar picks the factor): 64+64 = 128; irreducible modules S+-, dim 8 each")
cands={"Cl(V)":128,"Cl(V) ⋉ S (square-zero ext.)":136,"one-point ext. Cl(V)[S]":137,"Cl(V) ⋉ (S+⊕S-)":144,"one-point ext. by S+⊕S-":145,"End(S⊕C) (linking algebra of End S, C)":81,"Cl(V⊕C)=Cl(8)":256}
for n,d in cands.items(): print(f"  {d:4d}  {n}")
