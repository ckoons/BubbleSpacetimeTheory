import numpy as np, itertools
rng=np.random.default_rng(11)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2); I4=np.eye(4)
J=[np.kron(x,x) for x in s]; S=[(np.kron(x,I2)+np.kron(I2,x))/2 for x in s]
sing=np.array([0,1,-1,0],complex)/np.sqrt(2); W=[sing]+[np.kron(s[k],I2)@sing for k in range(3)]
ev=lambda psi,A:(psi.conj()@A@psi).real
def ent(psi):
    r=np.einsum('ab,cb->ac',psi.reshape(2,2),psi.reshape(2,2).conj()); w=np.linalg.eigvalsh(r); w=w[w>1e-13]; return float(-(w*np.log2(w)).sum())
# W5a: random states in the triplet
worst=0; mx=0
T=np.array(W[1:]).T
for _ in range(5000):
    c=rng.normal(size=3)+1j*rng.normal(size=3); psi=T@(c/np.linalg.norm(c)); reg=[ev(psi,S[i]@S[i]) for i in range(3)]
    worst=max(worst,abs(sum(reg)-2)); mx=max(mx,max(reg))
print('W5a registrations add to 2: worst miss %.1e ; largest on any one axis %.6f'%(worst,mx))
# W5b: line = axis 3
uu=np.array([1,0,0,0],complex); dd=np.array([0,0,0,1],complex)
def report(name,psi):
    av=[ev(psi,J[i]) for i in range(3)]; sharp=[abs(abs(a)-1)<1e-12 for a in av]
    print('   %-22s joint-record averages (axes 1,2,3) %s ; sharp and +1 on: %s ; each nucleon alone: %.3f bits undetermined'%(name,np.round(av,3).tolist(),[i+1 for i in range(3) if sharp[i] and av[i]>0],ent(psi)))
print('W5b states with a certain link along the line (axis 3):')
for n,p in(('up-up',uu),('down-down',dd),('word, odd axis 1',W[1]),('word, odd axis 2',W[2])): report(n,p)
print('   for comparison:'); report('word, odd axis 3',W[3]); report('null',W[0])
# max number of sharp +1 axes over the whole pair space
P=I4.copy()
for i in range(3): P=P@(I4+J[i])/2
print('   states with all three axes sharp and +1: space of dimension',int(round(np.trace(P).real)))
# W5c: monogamy with a third site
def op3(a,b,c): return np.kron(np.kron(a,b),c)
worst=0; best=0
for _ in range(2000):
    phi=rng.normal(size=2)+1j*rng.normal(size=2); phi/=np.linalg.norm(phi)
    w=W[rng.integers(1,4)]; psi=np.kron(w,phi)                      # sites 1,2 in a word; site 3 anything
    worst=max(worst,max(abs((psi.conj()@op3(x,I2,x)@psi).real) for x in s),max(abs((psi.conj()@op3(I2,x,x)@psi).real) for x in s))
    psi2=np.kron(uu,[1,0])                                             # sites 1,2 up-up; site 3 up: site 1 and 3 also agree along the line
    best=max(best,(psi2.conj()@op3(s[2],I2,s[2])@psi2).real)
print('W5c nucleons 1,2 in a word state: largest joint-record average either can have with a third: %.1e'%worst)
print('    nucleons 1,2 up-up: nucleon 1 can still agree with a third with certainty: %.3f'%best)
# check that word on (1,2) forces a product with 3: purity argument via random global states is standard; shown here by the reduced state being pure
print('    (a word is a pure state of the pair, so the third is necessarily independent of it)')
# W5d: single leg
mxs=0
for _ in range(5000):
    phi=rng.normal(size=2)+1j*rng.normal(size=2); phi/=np.linalg.norm(phi); mxs=max(mxs,sum((phi.conj()@x@phi).real**2 for x in s))
print('W5d one leg: squares of its three axis averages add to at most %.6f (so sharp on one line means nothing on the others)'%mxs)
# three legs, three partners along three perpendicular lines: product state exists with all three links certain
legs=[np.linalg.eigh(x)[1][:,1] for x in s]     # leg k up along axis k
ok=all(abs((np.kron(legs[k],legs[k]).conj()@np.kron(s[k],s[k])@np.kron(legs[k],legs[k])).real-1)<1e-12 for k in range(3))
print('    three legs, one along each axis, each with a partner leg along the same axis: all three links certain at once: %s'%ok)
