import sys, numpy as np
sys.argv=["x","1","0"]
src=open("settle.py").read().split("results = []")[0]
exec(src)
for t in range(4):
    x=rng.uniform(0,W)
    p=np.vstack([p0,[x,top+1.2]]); fx=np.append(fixed,False); p=relax(p,fx)
    new=p[-1]; c1=contacts(p)
    d=p[:-1]-new; d[:,0]-=W*np.round(d[:,0]/W); dist=np.linalg.norm(d,axis=1)
    dd=p[:-1]-p0; dd[:,0]-=W*np.round(dd[:,0]/W); disp=np.linalg.norm(dd,axis=1)
    isloose=p0[:,1]>LAYERS*H+0.4
    _,r0=forces(p0); _,r1=forces(p[:-1])
    ch=[i for i in range(len(p0)) if (c1[i]-{len(p0)})!=c0[i]]
    # how big is the distance change on flipped pairs?
    flips=[]
    for i in ch:
        for j in (c1[i]-{len(p0)})^c0[i]:
            flips.append(abs(r1[i,j]-r0[i,j]))
    far=dist>np.sqrt(7)
    print(f"trial {t}: changed={len(ch)} (loose {int(isloose[ch].sum())}), "
          f"max|dr| on flipped pairs={max(flips):.2e}, median={np.median(flips):.2e}; "
          f"max disp: near={disp[~far].max():.3e} far bed={disp[far&~isloose].max():.3e} far loose={disp[far&isloose].max() if (far&isloose).any() else 0:.3e}")
