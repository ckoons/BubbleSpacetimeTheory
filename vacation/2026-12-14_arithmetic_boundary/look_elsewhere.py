import numpy as np, math
LEAVES=[1,2,3,5,6,7,137,math.pi]; EXP=[2,3,5,6,7]
def uniq(x):
    x=x[np.isfinite(x)&(x>1e-12)&(x<1e15)]
    if x.size==0: return x
    k=np.round(np.log(x)*1e11)  # rel rounding ~1e-11
    _,i=np.unique(k,return_index=True); return np.sort(x[i])
V={1:uniq(np.array(LEAVES,float))}
def combine(A,B):
    a=A[:,None]; b=B[None,:]
    with np.errstate(all='ignore'):
        return np.concatenate([(a+b).ravel(),(a-b).ravel(),(a*b).ravel(),(a/b).ravel()])
for n in range(2,5):
    parts=[combine(V[i],V[n-i]) for i in range(1,n)]
    with np.errstate(all='ignore'):
        parts+= [V[n-1]**e for e in EXP]
    V[n]=uniq(np.concatenate(parts)); print(f"size {n}: {V[n].size} distinct values",flush=True)
ALL={L:uniq(np.concatenate([V[i] for i in range(1,L+1)])) for L in range(1,5)}
def hits5(lo,hi):
    out=[]
    for i in range(1,5):
        A,B=V[i],V[5-i]
        for f,blo,bhi in [(lambda a,b:a+b,lambda a:lo-a,lambda a:hi-a),
                          (lambda a,b:a-b,lambda a:a-hi,lambda a:a-lo),
                          (lambda a,b:a*b,lambda a:lo/a,lambda a:hi/a),
                          (lambda a,b:a/b,lambda a:a/hi,lambda a:a/lo)]:
            l=np.searchsorted(B,blo(A)); r=np.searchsorted(B,bhi(A),side='right')
            for k in np.nonzero(r>l)[0]:
                out.append(f(A[k],B[l[k]:r[k]]))
    for e in EXP:
        x=V[4]; m=(x>=lo**(1/e))&(x<=hi**(1/e)); out.append(x[m]**e)
    return uniq(np.concatenate(out)) if out else np.array([])
targets=[("m_p/m_e","6pi^5",6*math.pi**5,1836.15267343,3),
         ("sin2thetaW","3/13",3/13,0.23129,4),
         ("m_H/m_W","(pi/2)(1-1/137)",(math.pi/2)*(1-1/137),125.20/80.3692,4),
         ("m_s/m_d","20",20.0,19.944,4)]
for name,form,bst,meas,L in targets:
    tol=abs(bst/meas-1); lo,hi=meas*(1-tol*(1+1e-9)),meas*(1+tol*(1+1e-9))
    notbst=lambda x:x[np.abs(x/bst-1)>1e-9]
    res=[]
    for LL in (L,L+1):
        if LL<=4:
            x=ALL[LL]; h=notbst(x[(x>=lo)&(x<=hi)])
            win=((x>=meas/2)&(x<=meas*2)).sum()
        else:
            h5=notbst(hits5(lo,hi)); h=uniq(np.concatenate([notbst(ALL[4][(ALL[4]>=lo)&(ALL[4]<=hi)]),h5])); win=None
        E=None if win is None else win*2*tol/math.log(4)
        res.append((LL,h,win,E))
    print(f"\n{name}: BST {form} = {bst:.8g}, measured {meas:.10g}, tol {tol:.3e}")
    for LL,h,win,E in res:
        s=f"  size<={LL}: N_hit(other)={h.size}"
        if win is not None: s+=f", N_window={win}, E(chance)={E:.3g}"
        print(s+(f", examples {np.round(h[:6],8).tolist()}" if h.size else ""))
for name,meas,tol,bst in [("mu/e",206.768283,0.001121,207),("tau/e",3477.365267,0.000470,3479)]:
    lo,hi=meas*(1-tol),meas*(1+tol); ints=[k for k in range(math.ceil(lo),math.floor(hi)+1)]
    print(f"\n{name}: window [{lo:.3f},{hi:.3f}] width {hi-lo:.3f}; integers in window: {ints}")
# addendum (pre-registered "L+1" shown for all): m_p/m_e at size 5
meas=1836.15267343; bst=6*math.pi**5; tol=abs(bst/meas-1)
h=hits5(meas*(1-tol),meas*(1+tol)); h=h[np.abs(h/bst-1)>1e-9]
print(f"\nm_p/m_e size==5 hits (other): {h.size}; closest: {sorted(h,key=lambda v:abs(v/meas-1))[:5]}")
