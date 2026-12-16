# PREREG — A3 (the ×n_C step, Lyra F934): the literal geometric reading (2026-12-16 18:55, before computing)
F934 candidate: bound-mode space ≅ H⁰(Q⁵, O(2)) ⊗ 𝔭, dim 27 × 5 = 135. As vector spaces this is trivially 135; the open question is whether it is a NATURAL geometric space.
## Frozen test
Literal geometric reading: the sections of the twisted tangent bundle, H⁰(Q⁵, T_Q ⊗ O(2)), Q⁵ = SO(7)/P₁.
- Borel–Weil convention fixed by the two known checks: H⁰(O(1)) = V(ω₁) = 7, H⁰(T_Q) = V(θ) = 𝔤 = 21 (θ = highest root = ω₂ = ε₁+ε₂). Then H⁰(T_Q ⊗ O(k)) = V(θ + kω₁) = V((k+1, 1, 0)) in ε-coordinates, k = 1, 2 (irreducible fiber, G-dominant weight).
- Prediction under the literal reading: dim V((3,1,0)) = 135. If ≠ 135, the literal geometric reading FAILS and F934's product is a vector-space count only (no bundle meaning); A3 remains open and must be defined differently.
- Also reported (no pass/fail): dims for k = 0, 1, 3, and the K-decomposition of 27 ⊗ 𝔭⁺ restricted to SO(5)×SO(2). Validation: Weyl formula must give 7, 21, 27, 77 for (1,0,0), (1,1,0), (2,0,0), (3,0,0).
- Look-elsewhere guard: no scanning of other bundles for 135 or 137 in this test.

## RESULT (computed after freezing; a3_weyl_dims.py / a3_weyl_dims_output.txt)
- Validation PASS: Weyl formula gives 7, 21, 27, 77.
- H⁰(Q⁵, T_Q ⊗ O(k)) = 21, 105, **330**, 819 for k = 0, 1, 2, 3.
- **Literal geometric reading FAILS: H⁰(T_Q ⊗ O(2)) = 330, not 135.** Sections of the twisted tangent bundle are not the product of section spaces; the natural geometric object attached to "degree-2 sections ⊗ tangent directions" has dimension 330.
- No k gives 135 (reported for completeness; not a scan — no other bundles tried).
- For the record, as K = SO(5)×SO(2) modules: 27 = 14₀ ⊕ 1₀ ⊕ 5₊₁ ⊕ 5₋₁ ⊕ 1₊₂ ⊕ 1₋₂; 27 ⊗ 𝔭⁺ = 135 is a K-module (vector-space product), with no G-equivariant geometric meaning established.
## Consequence for the ledger
A3 stays OPEN, and its gap is now sharper: F934's 27 × n_C is a vector-space count, not the sections of the natural bundle. Closing A3 needs an INDEPENDENT definition of the "matter-window bound-mode space" (e.g. inside the Bergman / discrete-series K-type structure, where 𝔭⁺ raises the level) from which 27 ⊗ 𝔭⁺ follows, written before counting. This does not refute N_max = 137; it removes the most natural candidate for its ×n_C mechanism.
