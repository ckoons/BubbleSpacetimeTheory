# AFTER THE FACT (not frozen): E4 failed; how rare must the random arrivals be for the wait to be memoryless?
import numpy as np
rng=np.random.default_rng(12); T1,T2,wd=13.0,17.0,0.2
print("pattern of the two clocks repeats every", int(T1*T2), "ticks; both inside the window for a fraction", wd*wd)
for mean_gap in (1,10,50,221,1000,5000):
    ts=np.cumsum(rng.exponential(mean_gap,size=3_000_000))
    hit=(np.mod(ts/T1,1.0)<wd)&(np.mod(ts/T2,1.0)<wd); w=np.diff(ts[hit]); mu=w.mean()
    sv=[float(np.mean(w>j*mu)) for j in (1,2,3)]
    dev=max(abs(s-e) for s,e in zip(sv,(0.3679,0.1353,0.0498)))
    print(f"mean gap between arrivals {mean_gap:5d} ticks: mean wait {mu:10.1f}; waiting after 1,2,3 means {np.round(sv,4)}; worst miss {dev:.4f} {'memoryless' if dev<0.01 else 'not memoryless'}")
