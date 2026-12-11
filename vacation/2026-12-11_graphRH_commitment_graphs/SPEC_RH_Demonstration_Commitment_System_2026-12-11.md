# SPEC: an RH demonstration built bottom-up from commitments
Casey & Claude, 2026-12-11. For Keeper. Status: SPECIFICATION (what the result must be). Nothing here is claimed as achieved.
Method (Casey): "Establish exactly what we want as the result and build it bottom-up — not a derivation, a demonstration."
Companion files: PREREG_Ihara_Commitment_Graph_2026-12-11.md (all runs so far), NOTE_Lie_Contact_Bridge_Substrate_to_SO52_2026-12-11.md.

## 0. Principle (Casey)
RH is not provable in 1D. Only at rank 2 is there a Frobenius; the 1D statement is its shadow. **The Frobenius lives on correlations** (pairs of commitments), not on single commitments.
Standard-mathematics counterpart: Weil proved RH for curves over F_q on the SURFACE C × C, where the graph of Frobenius is a curve and the Hodge index theorem (positivity) forces RH. The missing analogue for ℤ is the "surface Spec ℤ × Spec ℤ" (Connes, Deninger and others).

## 1. The object (established 2026-12-11; proved facts)
BST's quadric Q⁵ : x₁² + … + x₅² − x₆² − x₇² = 0 over ℤ casts every shadow:
- at ∞: D_IV⁵ ⊂ Q⁵(ℂ) (compact dual / Borel embedding);
- over ℝ: the Lie quadric, whose points are oriented spheres in S⁴, with contact ⇔ Lie orthogonality. The substrate's contact graph is its exact restriction (NOTE Sec. 1–2);
- at each odd p: #Q⁵(F_p) = 1 + p + … + p⁵. This equals the Hecke eigenvalue of BST's Γ = SO(I₅ ⊕ −I₂)(ℤ) at level 1, computed via the definite partner I₇: T₃ = 364, T₅ = 3906, T₇ = 19608.
- Arithmetic zeta: Z(Q⁵, s) = ζ(s) ζ(s−1) ζ(s−2) ζ(s−3) ζ(s−4) ζ(s−5), up to the Euler factor at 2. Riemann's ζ is the building block, so RH for Q⁵ ⇔ RH for ζ. This places ζ inside BST's object; it proves nothing.
- Missing: a Frobenius at ∞. In BST terms: the commitment step.

## 2. Requirements
R1 FINITE, BOTTOM-UP. For each size N, a finite system S_N of commitments built by a local rule of depth ≤ 2. No ℤ, no limits, no infinities in the construction.
R2 STEP OPERATOR ON CORRELATIONS. A step F acting on ordered pairs of committed neighbours (correlations), not on single commitments. Reference implementation: the non-backtracking (Hashimoto) operator on directed contacts.
R3 PRIMES FROM THE STEP. Primes = primitive closed orbits of F; zeta Z_N(u) = ∏_primes (1 − u^{len})⁻¹ = det(I − uF)⁻¹. The prime count must obey a prime-number-theorem law, π_N(L) ~ ρ^L / L.
R4 RH BY CONSTRUCTION. Every non-trivial eigenvalue of F has |λ| ≤ √ρ, at every N (not on average, not asymptotically). Tolerance: 10⁻⁹ relative. Report the largest |λ|/√ρ.
R5 SHADOW CONSISTENCY. The local structure reproduces BST's object: either local counts match #Q⁵(F_p), or contacts are the Lie-contact restriction (NOTE Sec. 2), with the offset rule h(τ) = R √(1 − e^{−2τ/ℓ}) (NOTE Sec. 4b).
R6 RANK 2 → SHADOW. RH holds for F on the 2D (correlation) level by a POSITIVITY property, and the 1D statement follows by projection (for graphs: the Ihara–Bass formula, det(I − uF) ↔ adjacency spectrum).

## 3. Acceptance tests
T1 (R1) The build is given as a local rule plus code. Two independent CIs reproduce S_N for N in {10², 10³, 10⁴}.
T2 (R2, R6-negative) The 1D system (commitments alone) carries NO step operator with R3/R4. Must FAIL. If RH is shown directly in 1D, the design contradicts Sec. 0 and is rejected.
T3 (R4) Zero violators at every N tested, across ≥ 10 seeds where the rule is random.
T4 (R3) The prime-cycle count fits ρ^L/L within stated error bars for L up to the girth-limited range.
T5 (R5) Local counts or contacts are checked against Q⁵ or the Lie restriction. Mismatch = reject.
T6 (R6) A stated positivity inequality on the 2D level (the analogue of Hodge index) is verified numerically, and RH is shown to follow from it.
T7 (no tuning) Every free parameter (ℓ, defect rule, sawtooth period) is fixed BEFORE the acceptance run. Results are reported for all of them.

## 4. Build paths
(A) SUBSTRATE PATH. Commitment-growth rules on packings (PREREG Sec. 5b–Sec. 5p).
Evidence so far: flat fails (29%); closed all-7 at scale fails mildly (~3%); only minimal surfaces pass (nearly automatic at that size); random non-closing lifts pass but violate R5. Placement rules (random, crystalline, stress release) give slopes, not thresholds.
One structured lead: a three-zone boundary with a **sawtooth period of 3** cuts violators by ~35% in all 6 settings (unconfirmed, one surface).
Next: pre-register "optimum period = 3" and confirm on PSL(2,29) (1740 commitments), periods 2–8, ≥ 10 seeds.
(B) BST-LATTICE PATH. LPS-type construction on BST's own form. Commitments = lattice classes of I₅ ⊕ −I₂ (via the definite inner form I₇) WITH level structure; step = p-neighbour (Hecke) move on correlations; the 2D object = the building quotient (not just its graph).
R1, R3 and R5 are met by construction; R4 and R6 are what is tested.
Precedent: Lubotzky–Phillips–Sarnak graphs satisfy R4 exactly, with the proof resting on Deligne's RH over finite fields.
Expected difficulty: level 1 is trivial (class number 1). Level structure is needed, and it grows quickly (≥ 7×10⁴ orbits at level 137).
Assessment (Claude): (B) is the most likely to yield a demonstration that stands, because it has the anatomy of the one construction known to work. (A) is the physical interpretation of what (B) builds.

## 5. What counts as success
All of T1–T7 pass for one construction. Then the demonstration reads:
"a finite, bottom-up commitment system whose correlation-step operator satisfies RH at every size by a 2D positivity, with shadows matching BST's Q⁵."
It would NOT by itself prove RH for ζ. Closing that gap requires showing that ζ's zeros are the N → ∞ shadow of the construction. State this limitation in any write-up.

## 6. Refinement (Casey, 2026-12-11): defects = incomplete correlations
A complete correlation is committed both ways (u→v and v→u). An INCOMPLETE correlation has one direction committed and the other pending. Such defects exist only at the correlation (rank-2) level; the 1D contact graph cannot see them. The step operator F becomes non-symmetric (mixed-graph Ihara zeta, Sato).
Criterion used: |λ| ≤ √ρ(F). This is a natural extension, NOT a standard theorem for mixed graphs; it is stated here before any run.
