import numpy as np
rng=np.random.default_rng(9)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2); I4=np.eye(4)
J=[np.kron(x,x) for x in s]; S=[(np.kron(x,I2)+np.kron(I2,x))/2 for x in s]
sing=np.array([0,1,-1,0],complex)/np.sqrt(2); W=[sing]+[np.kron(s[k],I2)@sing for k in range(3)]
ev=lambda psi,A:(psi.conj()@A@psi).real
print('S1 word k: turn about k and what it registers on (axes 1,2,3):')
for k in range(3): print('   word %d: turn about axis %d = %+.3f ; registers %s'%(k+1,k+1,ev(W[k+1],S[k]),[round(ev(W[k+1],S[i]@S[i]),3) for i in range(3)]))
print('S2 circular states about axis k = (word i) + sign x handedness x (word j):')
ok=True
for k in range(3):
    i,j=(k+1)%3,(k+2)%3
    for sg in(+1,-1):
        psi=(W[i+1]+sg*1j*W[j+1])/np.sqrt(2); t=ev(psi,S[k]); reg=[round(ev(psi,S[a]@S[a]),3) for a in range(3)]
        ok&= abs(abs(t)-1)<1e-12 and abs(sum(reg)-2)<1e-9
        print('   axis %d, sign %+d: turn %+.3f ; registers %s'%(k+1,sg,t,reg))
print('   every circular state has turn +-1 and total registration 2:',ok)
# S3: Dirac pieces, one handed half
E=[np.kron(np.array([[1,0],[0,-1]]),x) for x in s]+[np.kron(np.array([[0,1],[1,0]]),I2)]
Pm=np.diag([0,0,1,1]).astype(complex); Pp=np.diag([1,1,0,0]).astype(complex)
def piece_weights(v,half):
    m=np.sqrt(1-v*v); H=v*E[2]+m*E[3]; Sig=np.kron(I2,s[2]); w,vec=np.linalg.eigh(H+1e-9*Sig); out={}
    for k in range(4):
        if w[k]<0: continue
        psi=vec[:,k]; h=int(round(ev(psi,Sig))); out[h]=ev(psi,half)
    tot=sum(out.values()); return {h:x/tot for h,x in out.items()}
worst=0
print('S3  v/c   turn+1   turn-1   no turn   (formula)                      third word   null')
for v in(0.0,0.3,0.6,0.9,0.99,1.0-1e-9):
    p=piece_weights(v,Pp); pp,pm=p[1],p[-1]           # + half: spin along the motion favoured
    t1=pp*pp; tm=pm*pm; t0=2*pp*pm
    f1=((1+v)/2)**2; fm=((1-v)/2)**2; f0=(1-v*v)/2; worst=max(worst,abs(t1-f1),abs(tm-fm),abs(t0-f0))
    # split of 'no turn' between third word and null for the pair up-down + down-up (equal weights, no phase fixed): half each
    ud=np.kron([1,0],[0,1]).astype(complex); third=abs(W[3].conj()@ud)**2; null=abs(W[0].conj()@ud)**2
    print('   %.3f  %.4f   %.4f   %.4f    (%.4f, %.4f, %.4f)        %.4f      %.4f'%(v,t1,tm,t0,f1,fm,f0,t0*third,t0*null))
print('S3 worst miss against the formulas: %.1e'%worst)
