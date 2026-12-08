# POST-HOC diagnostic (not a test): are the far swaps free-surface hull artifacts?
import sys, numpy as np
sys.argv=["x","1"]
src=open("settle_v2.py").read().split('print("== S1 single commits")')[0]
exec(src)
for t in range(5):
    x=rand_x(); q,fx=insert(p0,fx0,[x]); q=relax(q,fx)
    e1=neighbors(q[:n0]); dist=np.linalg.norm(wrapd(q[:n0],q[n0]),axis=1)
    disp=np.linalg.norm(wrapd(q[:n0],p0),axis=1)
    rows=[]
    for e in e0^e1:
        i,j=tuple(e); L=np.linalg.norm(wrapd(p0[i],p0[j]))
        rows.append((max(dist[i],dist[j]),L,max(disp[i],disp[j]),p0[i,1]>LAYERS*H+0.4 or p0[j,1]>LAYERS*H+0.4))
    rows=np.array(rows)
    short=rows[rows[:,1]<1.5]
    print(f"t{t}: swaps={len(rows)}, long-edge (>1.5) swaps={int((rows[:,1]>=1.5).sum())}, "
          f"short-edge swaps={len(short)}, short-edge maxR={short[:,0].max() if len(short) else 0:.2f}, "
          f"involving loose layer={int(rows[:,3].sum())}")
