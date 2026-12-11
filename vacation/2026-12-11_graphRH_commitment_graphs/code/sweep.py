import sys, time, signal
from pneighbor import *
for N in range(2, 40):
    if N % 3 == 0: continue
    G0 = [[int(i == j) for j in range(7)] for i in range(7)]; G0[6][6] = N
    t=time.time()
    try:
        g, T3 = enumerate_genus(G0, 3, max_classes=60)
    except RuntimeError:
        print(N, '>60 classes'); continue
    cp, fac = charpoly_info(T3)
    print(f"N={N} h={len(g.classes)} T3 factors: {fac}  ({time.time()-t:.0f}s)", flush=True)
