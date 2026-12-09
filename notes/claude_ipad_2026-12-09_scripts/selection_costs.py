"""Cost comparisons across D_IV^n (pre-stated list; all results reported).
 C1: corpus Max-Alpha formula, prefactor N_c^2 with current identification N_c = d = n-2
 C2: same formula, prefactor (C_2/rank)^2 with C_2 = lambda_1 = n+1 (Bergman Casimir), rank 2  [repair candidate]
 R1: Shannon rate log2 N_max(n) / dim_R(D) ,  N_max(n) = (n-2)^3 n + 2, dim_R = 2n
 R2: Shannon rate log2 N_max(n) / dim SO(n,2) = (n+2)(n+1)/2
 S:  consistency: colour multiplicity d = n-2 vs C_2/rank = (n+1)/2
Run: python3 -I selection_costs.py"""
import math
V = lambda n: math.pi**n/(math.factorial(n)*2**(n-1))
inv = lambda pref, n: 1/(pref*V(n)**0.25/(8*math.pi**4))
print(" n |  C1 1/alpha (Nc=n-2) | C2 1/alpha ((n+1)/2)^2 | R1 log2Nmax/2n | R2 log2Nmax/dimG | d=n-2 vs (n+1)/2")
rows=[]
for n in range(1,16):
    c1 = inv((n-2)**2, n) if n != 2 else float('inf')
    c2 = inv(((n+1)/2)**2, n)
    N = (n-2)**3*n+2
    r1 = math.log2(N)/(2*n) if N > 1 else float('nan')
    r2 = math.log2(N)/((n+2)*(n+1)/2) if N > 1 else float('nan')
    rows.append((n,c1,c2,r1,r2))
    print(f"{n:2d} | {c1:19.2f} | {c2:22.3f} | {r1:14.4f} | {r2:16.4f} | {n-2} vs {(n+1)/2}{'  EQUAL' if n-2==(n+1)/2 else ''}")
best = lambda k, f: f(rows, key=lambda r: r[k] if r[k]==r[k] else float('inf'))
print("C1 min 1/alpha (max alpha) at n =", min(rows[2:], key=lambda r: r[1])[0])
print("C2 min 1/alpha (max alpha) at n =", min(rows, key=lambda r: r[2])[0], " value", round(min(r[2] for r in rows),3))
print("R1 max at n =", max((r for r in rows if r[3]==r[3]), key=lambda r: r[3])[0])
print("R2 max at n =", max((r for r in rows if r[4]==r[4]), key=lambda r: r[4])[0])
