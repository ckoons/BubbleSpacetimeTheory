# Weyl dimension formula: find irreps of dimension 27 and 135 for small Lie algebras.
import itertools, numpy as np
from fractions import Fraction
def simple_roots(t,n):
    e=np.eye(n+1) if t=='A' else np.eye(n)
    if t=='A': return [e[i]-e[i+1] for i in range(n)]
    if t=='B': return [e[i]-e[i+1] for i in range(n-1)]+[e[n-1]]
    if t=='C': return [e[i]-e[i+1] for i in range(n-1)]+[2*e[n-1]]
    if t=='D': return [e[i]-e[i+1] for i in range(n-1)]+[e[n-2]+e[n-1]]
def G2():
    a=np.array([1,-1,0.]); b=np.array([-2,1,1.])/1.0
    return [a,b]
def positive_roots(S):
    roots=[tuple(np.round(s,6)) for s in S]; R=set(roots); frontier=list(roots)
    while frontier:
        new=[]
        for r in frontier:
            for s in S:
                c=np.array(r)+s; ct=tuple(np.round(c,6))
                # accept if it is a root: check via reflection closure approximate (use length set)
                new.append(ct)
        # generate full root system by reflections instead
        break
    # reflections
    allr=set(roots)|{tuple(-np.array(r)) for r in roots}; changed=True
    while changed:
        changed=False
        for r in list(allr):
            for s in S:
                rr=np.array(r)-2*np.dot(r,s)/np.dot(s,s)*s; t=tuple(np.round(rr,6))
                if t not in allr: allr.add(t); changed=True
    # positive: nonneg combination of simple roots
    M=np.array(S).T
    pos=[]
    for r in allr:
        c=np.linalg.lstsq(M,np.array(r),rcond=None)[0]
        if all(x>-1e-6 for x in c): pos.append(np.array(r))
    return pos
def dims(S,maxw=8):
    pos=positive_roots(S)
    # fundamental weights: solve 2<w_i,s_j>/<s_j,s_j> = delta
    n=len(S); M=np.array([[2*np.dot(S[j],S[j])**-1*0+0 for j in range(n)] for i in range(n)])
    A=np.array([2*np.array(s)/np.dot(s,s) for s in S])  # coroots
    W=np.linalg.lstsq(A,np.eye(n),rcond=None)[0].T  # rows = fund weights (in span)
    rho=W.sum(0); out={}
    for lam in itertools.product(range(maxw+1),repeat=n):
        L=np.dot(lam,W); d=1.0
        for a in pos: d*=np.dot(L+rho,a)/np.dot(rho,a)
        out.setdefault(int(round(d)),[]).append(lam)
    return out
algs={'A1(SU2)':simple_roots('A',1),'A2(SU3)':simple_roots('A',2),'A3(SU4~SO6)':simple_roots('A',3),
      'B2(SO5)':simple_roots('B',2),'B3(SO7)':simple_roots('B',3),'C3(Sp6)':simple_roots('C',3),'G2':G2()}
for name,S in algs.items():
    d=dims(S, 8 if len(S)<3 else 5)
    print(f"{name:12s} dim27:{d.get(27,[])}  dim135:{d.get(135,[])}")
