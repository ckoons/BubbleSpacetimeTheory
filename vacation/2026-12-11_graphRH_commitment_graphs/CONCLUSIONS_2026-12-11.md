# CONCLUSIONS — commitment graphs, graph RH, and D_IV⁵ as a "shtuka" (Casey & Claude, 2026-12-11)
For Keeper. Evidence: PREREG_Ihara_Commitment_Graph_2026-12-11.md (Sec. 5b–Sec. 5x, every run reported); NOTE_Lie_Contact_Bridge_Substrate_to_SO52_2026-12-11.md; SPEC_RH_Demonstration_Commitment_System_2026-12-11.md. Code in this directory.

## A. Established mathematics (proved or standard; checked today)
1. BST's quadric Q⁵ : x₁²+…+x₅² − x₆² − x₇² = 0 over ℤ casts all the shadows:
   - D_IV⁵ ⊂ Q⁵(ℂ) (Borel embedding);
   - the Lie quadric of spheres in S⁴, where contact ⇔ Lie orthogonality;
   - #Q⁵(F_p) = 1+p+…+p⁵, which equals the computed level-1 Hecke eigenvalue of Γ = SO(I₅ ⊕ −I₂)(ℤ) (T₃ = 364, T₅ = 3906, T₇ = 19608).
2. Its zeta is ζ(s)ζ(s−1)…ζ(s−5), up to the factor at 2. Riemann's ζ is the building block; RH for Q⁵ ⇔ RH for ζ. This places ζ in BST's object; it proves nothing.
3. The substrate's contact graph is the exact RESTRICTION of 7-coordinate Lie contact (not a projection). Restriction discards 2 numbers per commitment (the offset h). With Casey's rule (newest at h = 0, older recede, continuity broken only by a big bang), the saturating law h = R√(1−e^{−2τ/ℓ}) gives constant negative curvature.
4. BST's lattice splits as (I₃ ⊕ −I₂) ⊕ I₂. The substrate slice's group is commensurable with Sp(4,ℤ).
5. Full packing of equal commitments + negative curvature ⇒ quantized curvature: {3,q} tilings only, cosh(1/ℓ_q) = cos(2π/q)/(1−cos(2π/q)). q = 7 is the least-curved fully packed option.
6. Gauss–Bonnet for equal circles: Σ(6 − contacts) = 12 − 12g. 7s that are not cancelled require genus ≥ 2, i.e. loops that do not commute. An all-7 genus-2 surface with 12 commitments exists (found today).

## B. Experimental findings (graph RH = Ihara zeta of the non-backtracking step on correlations)
1. The flat substrate fails (29% violators). Any flat finite packing fails (poor expander).
2. Closed all-7 commitment surfaces at scale fail mildly (3–7%): symmetric Hurwitz surfaces and faithful surface covers alike. The tiny minimal surfaces (Klein quartic, genus-2/12) pass, nearly automatically at that size.
3. No defect rule fixes it: vacancies, random reconnection, crystalline defects, stress release (permanent), three-zone sawtooth, incomplete correlations. Breaking triangle closure (reconnection) helps most, and passes only once essentially everything is reconnected.
4. **Main result.** In surface covers (closed triangles, every commitment with 7 contacts), the violations are entirely STRUCTURED:
   - they live in the sector "layer (sheet) modes × the base surface's slow eigenspaces";
   - on its complement, graph RH holds with margin;
   - tested on 3 surfaces (Klein, PSL(2,13), PSL(2,29)), up to 5220 commitments, 2 gauges, 2 seeds, with a cutoff fixed in advance (√6). 12/12 pass;
   - a random sector of the same size fails 12/12.
   The violators are never lifted from the base (overlap 0); about 60% is pure layer structure.
5. Limits on 4:
   - the cutoff is sufficient, not sharp, and the necessary cutoff varies by surface;
   - the sector is sizeable (17–38%), so this is not "a few exceptional forms";
   - this is probably a general property of weakly coupled covers (near-tensor structure base ⊗ layers), so it is NOT yet BST-specific.

## C. Withdrawn or unsupported today
- "Markov growth is the passing regime": withdrawn (it held only for graph lifts whose triangles do not close).
- √7 as a recurring constant: Klein-specific (PSL(2,7)); absent from PSL(2,13) and PSL(2,29).
- Period-3 sawtooth optimum: seen on one surface (−35% violators); unconfirmed. Linking it to the three-commitment unit is post-hoc.
- √6 as a law: sufficient, not sharp.

## D. What it means for "D_IV⁵ as a shtuka"
- D_IV⁵ is not the shtuka. It is the ∞ shadow of Q⁵ over ℤ, which is BST's candidate for the object behind the screen.
- What is missing is a Frobenius at ∞. In BST terms: the commitment step. Following Casey's principle (and Weil's proof on C × C), it must live on correlations (rank 2), with RH appearing in 1D only as a shadow.
- Today's finite experiments are consistent with that principle in one precise way: RH fails only on the layer structure riding on the substrate's slowest modes, and holds on everything else. Qualitatively, that is "the violations are the shadow of the layering". It is not a proof and not yet BST-specific.

## E. Next (in priority order)
1. Path (B) of the SPEC: build the same test on BST's own lattice (I₇ / I₅ ⊕ −I₂ with level structure, p-neighbour step on correlations). There the sector split becomes theorem-backed (old/new and tempered/non-tempered), and a positive result would be BST-specific.
2. A gauge-free definition of the layer sector, and a test of whether the needed cutoff tracks a property of the base (e.g. its own spectral gap).
3. Confirm or kill the period-3 sawtooth on PSL(2,29) with ≥ 10 seeds, pre-registered.
