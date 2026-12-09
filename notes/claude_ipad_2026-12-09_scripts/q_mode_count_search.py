"""Search for a natural q-count attached to D_IV^5 whose q=1 value is 137 (pre-stated candidates only).
Run: python3 -I q_mode_count_search.py"""
from math import comb
# (1) Euler characteristics of homogeneous G/P = |W|/|W_P| divide |W|
W = {"A3 (SU4~SO6)":24, "B3 (SO7)":48, "C3 (Sp6)":48, "G2":12, "D4 (SO8)":192, "B2 (SO5)":8}
print("(1) |W| and whether 137 divides it:", {k:(v, v % 137 == 0) for k,v in W.items()})
# (2) cumulative counts at natural cutoffs
Kt = [ (L+2)**2//4 for L in range(0,30)]                       # K-types (m1>=m2>=0), m1+m2<=L
Pol = [ comb(L+5,5) for L in range(0,12)]                      # holomorphic polynomials on C^5, deg<=L
Har = [ sum((l+1)*(l+2)*(2*l+3)//6 for l in range(L+1)) for L in range(0,12)]  # S^4 harmonics, deg<=L
Spin = [ sum(2*(k+1)*(k+2)*(k+3)//3 for k in range(K+1)) for K in range(0,10)]  # S^4 spinor harmonics
Q5 = [ sum(q**k for k in range(6)) for q in range(1,6)]
for name, seq in [("K-types cumulative", Kt), ("polynomials deg<=L", Pol), ("S4 harmonics cumulative", Har), ("S4 spinor harmonics cumulative", Spin), ("[6]_q for q=1..5", Q5)]:
    print(f"(2) {name}: {seq[:14]}  contains 137: {137 in seq}")
print("(3) [6]_q at q=137 (points of Q5 over F_137):", (137**6-1)//136)
