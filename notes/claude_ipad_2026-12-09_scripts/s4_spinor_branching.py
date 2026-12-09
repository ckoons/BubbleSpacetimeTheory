"""Spinor harmonics on S^4: Spin(5) irreps with highest weight (k+1/2, 1/2), dim (2/3)(k+1)(k+2)(k+3).
Character via recursion: chi_S(k) = chi_H(k)*chi_spin - chi_S(k-1)  [(k,0)x(1/2,1/2) = (k+1/2,1/2)+(k-1/2,1/2)].
Branch under Spin(3)xSpin(2) with 5 = 3_0 + 1_{+1} + 1_{-1}: SO(2) charge q = first weight, SO(3) m = second weight.
Run: python3 -I s4_spinor_branching.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
h = F(1,2)
V = [(1,0),(-1,0),(0,1),(0,-1),(0,0)]                 # vector weights (a,b): a = q, b = m
SP = Counter({(h,h):1,(h,-h):1,(-h,h):1,(-h,-h):1})   # spinor 4
def sym(l):
    out = Counter()
    for c in combinations_with_replacement(range(5), l):
        out[(sum(V[i][0] for i in c), sum(V[i][1] for i in c))] += 1
    return out
def harm(l):
    x = sym(l)
    if l >= 2: x.subtract(sym(l-2))
    return +x
def mul(A, B):
    out = Counter()
    for (a1,b1),u in A.items():
        for (a2,b2),v in B.items(): out[(a1+a2, b1+b2)] += u*v
    return out
def peel(mc):
    mc = Counter(mc); js = Counter()
    while +mc:
        m = max(k for k,v in mc.items() if v > 0); js[m] += 1
        k = m
        while k >= -m: mc[k] -= 1; k -= 1
        mc = +mc
    return js
prev = None
print("Spinor harmonics on S^4 under Spin(3)xSpin(2):")
for k in range(0, 6):
    if k == 0: S = Counter(SP)
    else:
        S = mul(harm(k), SP); S.subtract(prev); S = +S
    prev = S
    dim = sum(S.values())
    byq = {}
    for (q,m),v in S.items(): byq.setdefault(q, Counter())[m] += v
    nmult = 0; parts = []
    for q in sorted(byq):
        js = peel(byq[q]); nmult += sum(js.values())
        parts.append(f"q={q}:" + ",".join((f"j{j}x{n}" if n>1 else f"j{j}") for j,n in sorted(js.items())))
    print(f" k={k} top weight ({k}+1/2,1/2) dim={dim:3d} (formula {F(2,3)*(k+1)*(k+2)*(k+3)}) multiplets={nmult:3d} states/multiplet={F(dim,nmult)}")
    print("     " + " ".join(parts))
