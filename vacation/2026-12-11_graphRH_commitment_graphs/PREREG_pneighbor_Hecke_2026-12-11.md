# Pre-registration: p-adic fingerprint of BST's Γ via definite inner forms
Written 2026-12-11 before any computation.

Setup. BST's Γ = SO(Q)(Z), Q = I_5 ⊕ (−I_2) (corpus: Koons_Riemann_BST_2026 Sec. 2).
Its definite inner form is SO(I_7). The rational quadratic spaces Q⊗Q and I_7⊗Q have the same
discriminant and the same Hasse invariant at every odd prime, so the two groups are isomorphic at every odd p
and have the same Bruhat–Tits buildings there. The definite side is a finite counting problem:
the genus classes are the vertices, p-neighbors are the edges, and the Hecke operator T_p is the adjacency matrix.

Computation. Enumerate each genus by Kneser p-neighbors (p = 3, 5, 7), test isometry with PARI qfisom,
check completeness against the Smith–Minkowski–Siegel mass where it is known, and build T_p plus its characteristic polynomial.

Lattices: I_7 (BST's partner) as the primary case. Controls with class number > 1, so that cusp eigenvalues exist:
E7, A7, D7, A1^7, and others as time allows.

Predictions / kill lines
- P1 (expected, standard math): the genus of I_7 has class number 1, so at trivial weight and level 1 the only
  eigenform is Eisenstein, with T_p = (number of p-neighbors). Nothing BST-specific can appear at level 1.
- P2 (BST hit): 137 appears as a class number, a prime factor of a T_p characteristic-polynomial discriminant
  or eigenvalue, or in a mass, in a NATURAL lattice (I_7 at some level, or a root lattice) and not in the controls.
- Null: the small primes 2, 3, 5, 7 appear everywhere in rank 7 (Weyl group orders, Bernoulli numbers B2–B6),
  so their appearance counts for NOTHING.
- Not tested here: level-137 structure (Γ(137)). There are ≥ 7×10^4 orbits of isotropic lines mod 137, too large for this pass.
