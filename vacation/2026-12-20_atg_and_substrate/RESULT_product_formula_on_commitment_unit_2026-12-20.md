# RESULT (derivation from [ACH] Theorem A.1): the adelic comparison on the commitment unit
Tally with Casey, 2026-12-20 ~13:05 CST. Tier D for the bounds below (each step uses only the stated rules of [ACH] Theorem A.1, Sec. A1); please check. Units: natural logs; divide by log 2 for bits.

## Object
U = sum over a, b in {0,1} of e_a (x) e_b (x) e_{a XOR b}: the three-commitment unit (even-parity [3,2] code), legs at the corners of a unit equilateral triangle S, so W(S) = 3/2. Entries: four 1s. F_inf(U) = Euclidean norm = 2; F_v(U) = 1 at every finite v.
Key identity (checked 2026-12-19, NOTE Sec. 13): (H (x) H (x) H/2) U = 2 GHZ, H = [[1,1],[1,-1]], GHZ = D_S(2). Equivalently, with the unitary h = H/sqrt2 on every leg: (h (x) h (x) h) U = sqrt2 GHZ.

## Values (Theorem A.1 rules: scalar rule, direct-sum rule, maps of norm <= 1 cannot increase, rule (4))
1. Geometric: H(U) = H(GHZ) = W(S) log 2 = (3/2) log 2 (invertible local maps both ways; scalar invariance).
2. Archimedean: h is unitary (norm 1, inverse norm 1), so P_inf(U) = P_inf(sqrt2 GHZ) = (W + lambda/2) log 2 + lambda log sqrt2 = W log 2 + lambda log 2.
   Gap at infinity = H + lambda log F_inf - P_inf = W log2 + lambda log2 - (W log2 + lambda log2) = 0 EXACTLY.
3. Odd primes p: H and H/2 have entries integral at p with integral inverses (|2|_p = 1), operator norm 1 both ways. P_v(U) = P_v(2 GHZ) = W log 2 + lambda log|2|_v = H(U). Gap = 0 EXACTLY at every odd place.
4. The prime 2: upper bound P_2(U) <= H(U) + lambda log F_2(U) = H(U). Lower bound: applying H (x) H (x) H/2 (operator norm 1*1*2 at 2) to U gives 2 GHZ, so W log2 - lambda log2 = P_2(2 GHZ) <= P_2(U) + lambda log 2. Hence 0 <= gap at 2 <= 2 lambda log 2 from local rules alone.
5. Product inequality (Theorem A.1 (3)): the weighted sum of expected gaps is at most lambda times the height, = lambda (log F_inf + 0) = lambda log 2. With gaps 0 at infinity and at every odd prime: 0 <= expected gap at 2 <= lambda log 2.

## Conclusion
- The archimedean side of the commitment unit is exactly tight (zero gap) and every odd prime is exactly tight. The entire height budget, lambda log 2 (one bit at lambda = 1, the normalization [ERH] uses), is available only at the prime 2.
- So the unit's arithmetic content lives only at 2, capped at one bit: the parity bit (S reading).
- Whether the 2-adic gap SATURATES the one-bit cap is NOT determined by the axioms: [ACH] gives the local functionals at 2 only as a distribution whose existence is proved; its value on U depends on the construction (Sections A2-A9), not on the stated rules. The hypothesis "exactly one bit" therefore cannot be tested from the published rules; recorded as open, not as pass or fail.
