# NOTE for Keeper: the Lie-contact bridge from the 2D substrate to SO(5,2)
Casey & Claude, 2026-12-11. Status: the identities in Sec. 1–Sec. 3 are proved here (standard Lie sphere geometry plus lattice classification). Sec. 4 is an interpretation, NOT a derivation.
Corpus anchors: BST_Boundary_Packing_Loops_and_137_Session_Notes_2026-11-29 (Lie 1872: SO(5,2) is the symmetry group of oriented spheres in S⁴ and their tangency); Koons_Riemann_BST_2026 Sec. 2 (Q = I₅ ⊕ −I₂); the corpus's low-dimension coincidence guard on SO(3,2) ≅ Sp(4,ℝ).

## 1. Contact is linear in Lie coordinates (identity)
An oriented hypersphere in ℝⁿ with center c and signed radius r ↦ v = (1, |c|² − r², c, r) ∈ ℝ^{n+3}, with
  ⟨v,w⟩ = −½(v₀w₁ + v₁w₀) + c·c′ − r r′,   signature (n+1, 2).
Then ⟨v_a, v_b⟩ = −½ [ |c_a − c_b|² − (r_a − r_b)² ], so **oriented contact ⇔ ⟨v_a, v_b⟩ = 0**.
n = 2 (substrate circles): ℝ^{3,2}. n = 4 (spheres in S⁴): ℝ^{5,2}, BST's form. All 7 coordinates are needed to make contact linear.

## 2. Substrate contact = restriction of BST contact (identity)
Embed the substrate plane P ⊂ ℝ⁴. A 3-sphere with center (c, h), where c ∈ P and h ∈ ℝ² is the offset normal to P, and radius R meets P in the circle (c, √(R² − |h|²)).
- If h = 0 (centered on the substrate): the spheres touch ⇔ their circles touch. **Exact.** In Lie coordinates this is the slice where the 2 normal coordinates of c vanish: ℝ^{3,2} ⊂ ℝ^{5,2}.
- If h ≠ 0: touching circles do NOT imply touching spheres, and vice versa. Orthogonal projection does not preserve contact. Only restriction does.
- **What restriction discards is exactly h ∈ ℝ², two numbers per commitment.** Casey's reading (2026-12-11): the packed substrate holds the irreducible image of change; the lift to spheres is fixed only after h is supplied. Lifting is not unique, so a rule for h is a BST input that still has to be found.

## 3. The arithmetic of the slice (proved)
BST's lattice splits orthogonally: I₅ ⊕ −I₂ = (I₃ ⊕ −I₂) ⊕ I₂.
- The stabilizer of the slice in SO(5,2) is S(O(3,2) × O(2)).
- I₃ ⊕ −I₂ ≅ H ⊕ H ⊕ ⟨1⟩ over ℤ (odd indefinite unimodular lattices are classified by rank and signature). Hence SO(I₃ ⊕ −I₂)(ℤ) is commensurable with Sp(4,ℤ)/±1 via SO(3,2) ≅ PSp(4,ℝ), and the symmetric space is D_IV³ = the Siegel upper half-space of degree 2.
- SO(I₂)(ℤ) is cyclic of order 4 (the quarter-turns). Do not over-read the leftover SO(2): it is finite over ℤ.
- Guard: the isomorphism SO(3,2) ≅ Sp(4) is a low-dimension accident. The orthogonal split of BST's lattice is not.

## 4. Interpretation (NOT derived)
Sp(4,ℤ)\D_IV³ is the moduli space A₂ of principally polarized abelian surfaces. By Torelli, it is essentially the moduli space of genus-2 curves.
Gauss–Bonnet for equal-circle triangulations, Σ(6 − contacts) = 6χ = 12 − 12g, says genus 2 is the smallest surface on which 7-contact commitments are forced and are NOT cancelled by 5s (net −12).
**Observation:** BST's lattice restricted to the substrate carries exactly the group that parametrizes the minimal surfaces where curvature fails to cancel. The concrete mechanism that could link them: the mapping class group of a genus-2 surface acts on H₁ = ℤ⁴, which has a symplectic intersection form, through Sp(4,ℤ) (surjectively). Test in PREREG v2 Sec. (ii-a).

## 4b. Offset rule (Casey, 2026-12-11) and its consequence (derived here; the model assumption is flagged)
Casey's stated rule: the observer IS the newest commitment and sits at h = 0. Older commitments recede, and continuity is broken only by a full gap (a big bang).
- Forced by Sec. 2: lifting with a common h ≠ 0 turns touching circles into overlapping spheres, and turns touching spheres into circles separated by a gap of 2(R − r). Only the observer's own commitment at h = 0 keeps contact the same above and below.
- An apparent radius r(τ) = √(R² − h(τ)²) for a commitment of age τ gives a scale factor a(τ) = r/R across layers. MODEL ASSUMPTION: age acts as the depth coordinate, ds² = dτ² + a² dx², so K = −a″/a.
  - Steady recession (h ∝ τ) gives r² + h² = R², the half-circle, with K > 0 (a cap) and a horizon at finite age (h = R). That is a break in continuity that does not come from a big bang, so **Casey's rule excludes it.**
  - Saturating recession, r(τ) = R e^{−τ/ℓ}, i.e. **h(τ) = R √(1 − e^{−2τ/ℓ})**, gives K = −1/ℓ² (hyperbolic), no horizon, and a continuous record. **Adopted.**
- One free scale, ℓ (commitments of depth per factor e of shrinkage). The half-circle survives as the geometry of a single sphere cut by the plane; ℓ sets the clock along it.
- Consequence: recession alone supplies the negative curvature that graph RH needs. Exponential flattening also matches Chow–Luo (J. Diff. Geom. 63 (2003) 97–129: combinatorial Ricci flow on circle packings converges exponentially).

## 5. Open
- A rule for the offset h (Sec. 2). Without it the substrate → domain lift is not determined.
- Whether the 2 discarded coordinates relate to the rank-2 loops (Casey's suspicion). Currently unsupported; the only arithmetic content is the order-4 SO(I₂)(ℤ).
