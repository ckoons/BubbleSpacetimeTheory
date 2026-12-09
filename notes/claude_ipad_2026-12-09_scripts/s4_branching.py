"""Branching of S^4 harmonics (SO(5) irreps (l,0), dim (l+1)(l+2)(2l+3)/6) under
 (A) SO(3) x SO(2): 5 = (j=1,q=0) + (j=0,q=+-1)   ["3 spatial + 2 hidden"]
 (B) principal SO(3): 5 = spin 2.
Looks for natural ratios (e.g. 8/3). Run: python3 -I s4_branching.py"""
from collections import Counter
from fractions import Fraction as F
def sym_weights(base, l):
    # multiset of weight-tuples of Sym^l(base), base = list of weight tuples
    cur = Counter({tuple(0 for _ in base[0]): 1})
    res = [cur]
    # generate Sym^k via combinations with repetition (dynamic programming over basis elements)
    from itertools import combinations_with_replacement
    out = Counter()
    for combo in combinations_with_replacement(range(len(base)), l):
        w = tuple(sum(base[i][k] for i in combo) for k in range(len(base[0])))
        out[w] += 1
    return out
def harmonic(base, l):
    h = sym_weights(base, l)
    if l >= 2: h.subtract(sym_weights(base, l-2))
    return +h
def peel_so3(mcount):  # mcount: Counter m -> multiplicity ; returns Counter j -> number of multiplets
    mc = Counter(mcount); js = Counter()
    while +mc:
        m = max(k for k,v in mc.items() if v > 0)
        js[m] += 1
        for k in range(-m, m+1): mc[k] -= 1
        mc = +mc
    return js
A = [(1,0),(0,0),(-1,0),(0,1),(0,-1)]          # (m, q)
B = [(2,),(1,),(0,),(-1,),(-2,)]               # principal: spin 2
print("(A) SO(3)xSO(2), 5 = 3_0 + 1_{+1} + 1_{-1}")
for l in range(0,7):
    h = harmonic(A, l); dim = sum(h.values())
    byq = {}
    for (m,q),v in h.items(): byq.setdefault(q, Counter())[m] += v
    parts = []; nmult = 0; neutral = 0
    for q in sorted(byq):
        js = peel_so3(byq[q]); nmult += sum(js.values())
        if q == 0: neutral = sum((2*j+1)*n for j,n in js.items())
        parts.append(f"q={q:+d}:" + ",".join(f"j{j}x{n}" if n>1 else f"j{j}" for j,n in sorted(js.items())))
    print(f" l={l} dim={dim:3d} multiplets={nmult:3d} states/multiplet={F(dim,nmult)} neutral(q=0)={neutral} | " + " ".join(parts))
print("(B) principal SO(3), 5 = spin 2")
for l in range(0,7):
    h = harmonic(B, l); dim = sum(h.values())
    js = peel_so3(Counter({w[0]: v for w,v in h.items()}))
    print(f" l={l} dim={dim:3d} spins: " + ",".join(f"{j}x{n}" if n>1 else f"{j}" for j,n in sorted(js.items())) + f"  multiplets={sum(js.values())} states/multiplet={F(dim,sum(js.values()))}")
