"""Point counts of the 5-dimensional quadric Q^5 (compact dual of D_IV^5) over F_q, by brute force,
vs the formula [6]_q = 1+q+...+q^5 = (q^6-1)/(q-1); evaluations at q = 1 and q = -1.
Quadric in P^6: x1^2+...+x5^2 - x6^2 - x7^2 = 0 (any nondegenerate quadric in P^6 has the same count over F_q, q odd).
Run: python3 -I q5_point_counts.py"""
from itertools import product
def count(q):
    n = 0
    for v in product(range(q), repeat=7):
        if any(v) and (sum(x*x for x in v[:5]) - v[5]*v[5] - v[6]*v[6]) % q == 0: n += 1
    return n // (q - 1)          # projective points
for q in (3, 5):
    print(f"q={q}: brute force {count(q)}  formula {(q**6-1)//(q-1)}")
f = lambda q: sum(q**k for k in range(6))
print("[6]_q at q=1:", f(1), " at q=-1:", f(-1))
print("cyclotomic: [6]_q = (1+q)(1+q+q^2)(1-q+q^2); at q=1 -> 2*3*1; at q=-1 -> 0*1*3")
