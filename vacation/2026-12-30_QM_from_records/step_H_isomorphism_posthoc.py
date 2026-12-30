import numpy as np, itertools
code={(0,0,0),(0,1,1),(1,0,1),(1,1,0)}
# symmetries of the word set: leg permutations x bit flips
n=0; kinds={}
for perm in itertools.permutations(range(3)):
    for fl in itertools.product((0,1),repeat=3):
        img={tuple((w[perm[i]]+fl[i])%2 for i in range(3)) for w in code}
        if img==code: n+=1
print('symmetries of the four words (leg permutations with bit flips):',n,'= 6 permutations x 4 even flips')
# pair side: one-site half turn about axis 1 = conjugation by e1 at site 1
def R(M): return np.block([[M.real,-M.imag],[M.imag,M.real]])
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
e=[R(x) for x in s]; I4=np.eye(4)
E=[np.kron(x,I4) for x in e]; F=[np.kron(I4,x) for x in e]; J=[E[i]@F[i] for i in range(3)]
for k in range(3):
    print('half turn about axis',k+1,'at site 1 only: joint records become',[int(round(np.trace(E[k]@J[i]@E[k]@J[i])/16)) for i in range(3)],'x original')
print('same half turn at BOTH sites:',[int(round(np.trace(E[0]@F[0]@J[i]@F[0]@E[0]@J[i])/16)) for i in range(3)],'x original (words unchanged)')
# geometry: three perpendicular axes seen down the diagonal
d=np.ones(3)/np.sqrt(3); ax=np.eye(3); pr=[a-(a@d)*d for a in ax]
ang=[np.degrees(np.arccos(pr[i]@pr[j]/np.linalg.norm(pr[i])/np.linalg.norm(pr[j]))) for i,j in((0,1),(1,2),(0,2))]
print('three perpendicular axes seen down their diagonal: angles',np.round(ang,3),' tip-to-tip distances',[round(float(np.linalg.norm(ax[i]-ax[j])),4) for i,j in((0,1),(1,2),(0,2))])
print('rotations that map the axis set to itself: 24; acting on the three joint records only through the 6 permutations (the 4 half turns act on both sites and leave the words fixed)')
