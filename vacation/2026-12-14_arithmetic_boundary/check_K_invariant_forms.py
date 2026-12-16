# p = real 5x2 matrices X; K = SO(5)xSO(2) acts X -> A X B^T. Find all symmetric S (10x10) with S·G + G^T·S = 0 for every Lie generator G.
import numpy as np, itertools
n=5; idx=lambda i,j:2*i+j
def gen_so(m):
    out=[]
    for a,b in itertools.combinations(range(m),2):
        E=np.zeros((m,m)); E[a,b]=1; E[b,a]=-1; out.append(E)
    return out
G=[]
for E in gen_so(n): G.append(np.kron(E,np.eye(2)))      # left SO(5)
for E in gen_so(2): G.append(np.kron(np.eye(n),E))      # right SO(2)
# unknown symmetric S: basis of symmetric 10x10 matrices
basis=[]
for i in range(10):
    for j in range(i,10):
        M=np.zeros((10,10)); M[i,j]=M[j,i]=1; basis.append(M)
rows=[]
for g in G:
    rows.append(np.array([(B@g+g.T@B).ravel() for B in basis]).T)
A=np.vstack(rows); s=np.linalg.svd(A,compute_uv=False)
null=(s<1e-10).sum()
print("K generators:",len(G)," invariant symmetric forms (dimension):",null)
# also check: SO(5) alone and full GL-type? then the trace share of a 3-dim slice
I=np.eye(10); W=[idx(i,0) for i in range(3)]
print("share of identity form on a 3-dim slice:", np.trace(I[np.ix_(W,W)])/np.trace(I))
# control: drop SO(2) -> forms on R^5⊗R^2 under SO(5) only
A2=np.vstack([np.array([(B@g+g.T@B).ravel() for B in basis]).T for g in G[:10]])
print("control, SO(5) only:", (np.linalg.svd(A2,compute_uv=False)<1e-10).sum())
