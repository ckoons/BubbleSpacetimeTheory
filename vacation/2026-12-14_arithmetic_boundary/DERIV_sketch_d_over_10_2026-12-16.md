# Derivation sketch — the d/10 share (ΔΣ = 3/10), 2026-12-16
Status: **sketch**. Step 1 is a theorem (checked numerically). Steps 2–3 are the open links. Casey's framing: information theory, not scattering.

## Setting
D_IV⁵ = SO₀(5,2)/K, K = SO(5)×SO(2). Tangent space at a point: p ≅ ℝ⁵ ⊗ ℝ² (real 5×2 matrices), 10 real dimensions; K acts by X ↦ A X Bᵀ.

## Step 1 (theorem): every K-invariant quadratic form on p is a multiple of |X|²
- p is an irreducible K-module (the isotropy representation of an irreducible symmetric space). By Schur's lemma the K-invariant symmetric bilinear forms form a 1-dimensional space.
- Numerical check (check_K_invariant_forms.py): with all 11 generators of K, the space of invariant symmetric forms has dimension **1**.
- Consequence: for ANY K-invariant quadratic quantity Q and ANY d-dimensional subspace W ⊂ p, tr(Q|_W) / tr(Q) = **d/10**. For d = 3: **3/10**, with no free parameter.
- **The SO(2) is essential.** Control: with SO(5) alone the invariant forms are 3-dimensional (any symmetric 2×2 form on the ℝ² factor), and the share of a slice is NOT fixed. The charge/phase circle is what forces equipartition. (Fits Casey's "charge and phase together is full information".)

## Information-theory reading (equivalent)
- Maximum entropy under K-invariance: the max-entropy Gaussian on p with a fixed total second moment has isotropic covariance (it must be K-invariant, hence ∝ identity by Step 1). Each real direction carries 1/10 of the information-weighted variance.
- Additivity: independent equal channels add; an observer reading 3 of the 10 gets 3/10. The remaining 7/10 is present but not readable as 3D spin ("blurry in 3D"). QCD agrees that the remainder has no unique split (Jaffe–Manohar vs Ji); only ΔΣ is sharply defined.

## Open links (must be closed for a derivation)
2. **Spin is a K-invariant quadratic quantity on p.** Plausible (spin = rotation generator; its expectation is quadratic in the state), but the map from the quark-helicity matrix element ΔΣ to a quadratic form on p must be written explicitly.
3. **The quark legs span a 3-dimensional subspace of p.** Needs the identification of the 3 spatial legs (N_c = 3 colors vs 3 spatial directions — corpus writes N_c; Casey reads 3 spatial 1D legs). If both, say why they coincide.

## Consequences and checks
- Universal baseline: 3/10 for every baryon in the K-symmetric limit; symmetry breaking (strange mass) shifts ratios. Octet test (relativistic legs, untuned): Σ/N 0.935, Ξ/N 1.26 vs lattice 0.92±0.13, 1.61±0.33, pass.
- Baseline test: ΔΣ = 0.30 vs COMPASS 0.32±0.067 (pass), PNDME 0.286±0.095 (pass), ETMC 0.382±0.030 (−2.7σ).
- Corpus conflict: 3/11 (= N_c/c₂) is NOT produced by this mechanism (11 is not a dimension count of p). If Step 1 is the mechanism, 3/11 should be retired.
