# AFTER THE FACT, on Casey's 15:46 statement: precession continues until the environment disturbs it;
# the memoryless part is "what is the current state". Not frozen; a demonstration, no weight as a test.
import numpy as np
rng=np.random.default_rng(21); M=40000; T1,T2,wd=13.0,17.0,0.05
def run(kick, maxt=60000):
    p1=rng.uniform(0,1,M); p2=rng.uniform(0,1,M); wait=np.full(M,-1.0); alive=np.ones(M,bool)
    for t in range(1,maxt):
        n=alive.sum()
        if n==0: break
        p1[alive]=(p1[alive]+1/T1+kick*rng.normal(size=n))%1; p2[alive]=(p2[alive]+1/T2+kick*rng.normal(size=n))%1
        hit=alive&(p1<wd)&(p2<wd); wait[hit]=t; alive&=~hit
    w=wait[wait>0]; mu=w.mean(); sv=[float(np.mean(w>j*mu)) for j in (1,2,3)]
    return len(w)/M,mu,sv
for kick in (0.0,0.002,0.01,0.03,0.1):
    done,mu,sv=run(kick)
    dev=max(abs(s-e) for s,e in zip(sv,(0.3679,0.1353,0.0498)))
    print(f"disturbance per tick {kick:5.3f} of a turn: {done*100:5.1f}% committed, mean wait {mu:8.1f} ticks; waiting after 1,2,3 means {np.round(sv,4)}; worst miss {dev:.4f} {'memoryless' if dev<0.01 else 'not memoryless'}")
