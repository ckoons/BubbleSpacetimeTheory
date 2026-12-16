# PREREG — 137 = Λ•V ⊕ S ⊕ 1 (option b, Casey 19:48), before computing
V = H⁰(Q⁵, O(1)) ≅ ℂ⁷ (vector of SO(7)); S = 8-dim spinor of Spin(7); 1 = trivial.
## Check A (naturalness of each term on the compact dual Q⁵ = SO(7)/P₁), standard facts to be verified numerically where possible:
- dim Λ•V = 2⁷ = 128; Spin(7)-decomposition 1+7+21+35+35+21+7+1 (Weyl dimensions of Λᵏ).
- S = H⁰(Q⁵, spinor bundle)^∨ (Ottaviani 1988: Q^{2k+1} carries a rank-2^k spinor bundle whose sections are the Spin(2k+3) spinor; k = 2): dim 8 = Weyl dim of (½,½,½).
- 1 = H⁰(Q⁵, O).
PASS if all three dimensions verify with no reference to 137.
## Check B (one object): PASS only if a SINGLE natural object has dimension 137:
- B1: is 137 the dimension of any irreducible Spin(7)-representation? (Weyl formula over all dominant weights up to dim 300.) An irreducible 137 would be one object.
- B2: is S ⊗ S ≅ Λ⁰ ⊕ Λ¹ ⊕ Λ² ⊕ Λ³ (so Λ•V = 2·(S ⊗ S)) — reported as structure, not pass/fail.
If B1 fails, option (b) is three natural pieces summed — a natural DECOMPOSITION, not yet the "one irreducible count" K1405 asks for.

## RESULT (option_b_output.txt)
- **Check A: PASS.** Λ•V = 1+7+21+35+35+21+7+1 = 128; spinor (½,½,½) = 8; trivial 1. All three are natural objects of the compact dual's group, with no reference to 137 (the spinor-bundle realization of S on Q⁵ is Ottaviani's theorem, cited, not recomputed).
- **Check B1: FAIL.** Spin(7) irreducible dimensions ≤ 300: 1, 7, 8, 21, 27, 35, 48, 77, 105, 112, 168, 182, 189, 294 — 137 is not among them. No single irreducible object of dimension 137.
- **B2 (structure):** S ⊗ S ≅ Λ⁰ ⊕ Λ¹ ⊕ Λ² ⊕ Λ³ (dimension 64 checked), so Λ•V ≅ 2·(S ⊗ S) and 137 = 2·dim(S)² + dim(S) + 1 at dim S = 8: the whole count is built from the spinor alone (as a reducible module, the Clifford algebra Cl(V) ≅ End S ⊕ End S plus its module S plus the scalars).
## Reading
Option (b) is the right symmetry group and every term is natural: a natural DECOMPOSITION of 137 into Spin(7) objects. It is not one irreducible count (B1). Open: whether "Cl(V) together with its spinor module and the unit" is one natural algebraic object (a reducible but single structure); that would meet K1405's demand in a weaker form. Not claimed.
