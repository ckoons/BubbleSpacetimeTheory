"""Numerical checks for NOTE_Gamma_from_the_Tower (2026-12-11).
K = Q(cos 2pi/7) = Q(lambda^2), lambda = 2cos(pi/7). Invariant quaternion algebra of the (2,3,7) triangle group via the
Hilbert symbol (tr^2 x - 4, tr[x,y] - 2) with tr x = 0, tr y = 1, tr xy = lambda (Fricke: tr[x,y] = lambda^2 - 1).
Checks: (1) the ternary norm form on pure quaternions has signature (1,2) at the main place and is definite at the other two;
(2) the lifted 7-dim form (ternary + <1,1,1,1>) is (5,2) and (7,0),(7,0); (3) zeta_K = zeta * L(chi) * L(chibar): the prime
splitting pattern of x^3+x^2-2x-1 mod p matches the cubic character mod 7 for all p < 2000."""
import math, json
lam = [2 * math.cos(math.pi * k / 7) for k in (1, 3, 5)]   # Galois conjugates of lambda (up to sign; lambda^2 is what enters)
out = {}
sig = []
for i, l in enumerate(lam):
    a = -4.0; b = l * l - 3.0          # Hilbert symbol (a, b)
    tern = [-a, -b, a * b]             # nrd on pure quaternions x i + y j + z k: -a x^2 - b y^2 + a b z^2
    pos = sum(t > 0 for t in tern); neg = 3 - pos
    full = (pos + 4, neg)
    sig.append(dict(embedding=i, lambda2=round(l * l, 6), b=round(b, 6), ternary_signature=(pos, neg), lifted_7dim_signature=full))
out['signatures'] = sig
# splitting check
def roots_mod(p):
    return sum(1 for x in range(p) if (x**3 + x**2 - 2*x - 1) % p == 0)
primes = [p for p in range(2, 2000) if all(p % q for q in range(2, int(p**.5) + 1))]
bad = []
for p in primes:
    if p == 7: continue
    r = roots_mod(p); cube = pow(p, 2, 7) in (1,) or p % 7 in (1, 6)   # chi(p)=1 iff p = +-1 mod 7
    expect = 3 if p % 7 in (1, 6) else 0
    if r != expect: bad.append((p, r, expect))
out['splitting_check'] = dict(primes_tested=len(primes) - 1, mismatches=bad,
                              rule='3 primes of norm p if p = +-1 mod 7 (chi(p)=1), else one prime of norm p^3 (chi(p)=omega or omega^2); 7 ramified')
print(json.dumps(out, indent=1))
