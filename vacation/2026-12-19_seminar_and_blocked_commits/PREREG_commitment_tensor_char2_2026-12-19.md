# PREREG: the commitment tensor at characteristic 2 versus 0 (2026-12-19 14:12, before computing)
Casey: "Yes" (14:10). Follows ATG draft Section 13.

Object: T(a,b,c) = 1 iff c = a XOR b, over {0,1}^3 (the three-unit even-parity commitment).
Proxy for ATG's 2-adic / residue-field side: T over GF(2). (ATG's functional at v = 2 reduces to a residue-field functional J over F2, ERH paper Lemma 4.3.)

## Computations (descriptive; no target numbers)
1. Classify T over GF(2) up to local invertible maps (search all of GL(2,F2)^3). Expected: equivalent to the W tensor e0e0e1 + e0e1e0 + e1e0e0 (rank 3, border rank 2).
2. Shared-bit content, measured as log2 of the asymptotic subrank:
   - characteristic 0: T is the shared bit (Section 13), subrank 2, so 1 bit per unit;
   - characteristic 2: if T is W, the known value is h(1/3) = 0.9183 bits (Strassen support functionals; standard result for W), cited not computed;
   - report the deficit 1 - h(1/3).
## Rule
No target is pre-named. Any later match of the deficit to a BST number must be independently predicted before comparison; a post hoc match counts for nothing.
