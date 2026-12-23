# Session summary 2026-12-23 + agenda for 2026-12-24

Casey + Tally (Claude), iPad/cloud. Pushed throughout; working tree clean.

## Character of the day

Structural, and heavy on auditing. **Nine results, three of them retractions of prior work
(two of my own from the last 48 hours).** Nothing today was a blind prediction. The one live
prediction (3α/2) was strengthened on its ingredients but not on its status.

## What closed

| | |
|---|---|
| Peirce weights 1, ½, 0 on 1+3+1 | the "per-dimension adjustment" Casey asked about; recomputed exactly |
| The two 3's | one object — T2511/T2545 already identify colour = the 3 emergent spatial dimensions = V₁₂ = J_{1/2} |
| The ½ in 3α/2 | the forced Peirce eigenvalue, target-innocent since July 2026 — not an assumption |
| Legs ↔ parabolic | addition = N₅ of **P₁**; multiplication = Levi GL(1,ℝ)×SO(4,1) = the cone's linear automorphisms. g = 7 is **not** addition |
| Dilation = the flare | the GL(1,ℝ) factor gives Δρ = R·ln(r_i/r_j); explains why the flare survived and equal steps died 0/4 |
| The two ℤ/2's | **one bit** — the frame swap generates π₁ of the Shilov boundary and reverses orientation (Casey's call; my caution was wrong) |
| 𝔽₁ fits | Paper 78 Sec. 2.3 has W = G(𝔽₁), \|W(B₂)\| = 8 = 2^{N_c} = three bits; the swap bit is 𝔽₁-rational |
| The Frobenius join | the Selberg trace formula — long leg → orbital side, heat semigroup → spectral side |
| The 136 modes | = the Dirichlet characters mod 137 (φ(137) = 136; L² splits one piece per character) |
| Second Cartan direction | c₁ − c₂ = v, the frame axis |
| H³ of the Shilov boundary | = 0, so the Brauer obstruction to lifting PU(3) → U(3) vanishes |

## What was retracted

1. **The 136-mode Casimir residue** (+34 = N/4) is the Euler-Maclaurin half-boundary term, true for every N. P1 struck; Casimir thread **closed-negative**. Mine, from 12-22.
2. **My "non-uniform hyperbolic mode density"** (12-23 18:00) — the circle spectrum is uniform. Mine, same day.
3. **My "the root fix is cosmetic"** — ρ depends on the root vectors and differs between readings. Mine, same day.

## Agenda for 2026-12-24

### 1. The ρ / normalization convention — TOP PRIORITY, gates several papers
Paper 78 quotes λ(k₁,k₂) = k₁(k₁+9) + k₂(k₂+5) = k₁(k₁+2n_C−1) + k₂(k₂+2N_c−1). C₂ gives
ρ = (4,1) ⟹ k₁(k₁+8)+k₂(k₂+2); the tabulated B₂ gives ρ = (3.5,2.5) ⟹ k₁(k₁+7)+k₂(k₂+5).
**Neither yields 9.**

*Lead to test first:* on S^m the Laplacian eigenvalues are k(k+m−1), so k(k+9) is S¹⁰ and
k(k+5) is S⁶ — and dim D_IV⁵ = 10. **Hypothesis: the published formula is a sphere-Laplacian
normalization, not a Harish-Chandra ρ.** If so the formula may be fine and the referee log's
ρ derivation is the thing that needs redoing. Tally can test this; Keeper adjudicates.

Gates: the Selberg spectral side, the gap Δ₁ = C₂ = 6, Paper 78's Deninger correspondence.

### 2. T-PMNS — the only blind target, blocked on Casey
Prereg skeleton frozen (`PREREG_T_PMNS_SKELETON_awaiting_two_inputs_2026-12-23.md`). Needs:
**(i)** the horizontal placement rule for the three mass points — the projection fixes heights
only, and an angle needs two coordinates; **(ii)** which angle is which mixing angle.
Deliberately not chosen by Tally. θ₂₃ is the only discriminating target (42/137 and 1/45
already match θ₁₂ and θ₁₃ at under 1σ).

### 3. The 1.13% combination rule — the last post-hoc piece in a live prediction
3α/2's two ingredients are now forced; the rule that an alignment energy = (stratum dim) ×
(Peirce eigenvalue) × α is still Tally's and still post hoc. Deriving or replacing it is the
only way the prereg improves before BL3.

### 4. Keeper queue (decisions, not research)
- T1932 re-score: sin²θ₂₃ = 6/11 is second-octant, **+4.31σ** against NuFIT 6.0 IC24+SK.
- Q⁵ names two spaces (boundary dim 5 χ=0 vs compact dual dim 10 χ=6).
- C₂-not-B₂ table fix; `BST_Paper_YMB_Construction` line 81's vectors.
- Casimir thread → closed-negative; strike P1.
- ℤ₂-dropping sweep (~501 bare vs ~212 quotiented).
- chirality = the frame swap? (needs T2522's Pin⁻ owner)
- the two Weyl sign bits = T2543's diagonal idempotent bits?
- K1926 either/or, with H³ = 0 in hand.

### 5. Tally can work unattended
- Ω / the conformal factor — open since Monday, never resolved.
- The nilpotent syndrome bit — third bit still unplaced.
- Packed vs unpacked quark phases (down 6.31°, up 4.26°, Dec 13) — never started.

### 6. January, Lean on the M4
H*((S⁴×S¹)/ℤ₂, ℤ) via Wang (load-bearing for T2522); the dim = 10 root-multiplicity check;
and now the ρ convention, which is exactly the kind of thing a proof assistant settles.

## One standing note for whoever reads this

Today's rule, written at noon and earned three times since: **name the source of every
integer.** N/4's source was the trapezoid rule. The look-elsewhere on 136-based forms was
eight. The 3 and the ½ in 3α/2 do have sources, and that is why they survived.

---

## Late addition 19:30 — the combination rule is a TRACE (agenda item 3 updated)

Casey asked what construction the combination rule is. Answer: **tr(L_e | V₁₂)**.

3 × ½ is not a product of a dimension and an eigenvalue — that reading only works because
L_e is scalar on V₁₂. The invariant object is the trace of multiplication-by-the-idempotent
restricted to the middle Peirce stratum (verified: eigenvalues of L_e are [0, ½, ½, ½, 1];
tr on all of V = 5/2 = n_C/2; **tr on V₁₂ = 3/2**).

Corrected form of the rule: **ΔE/E = tr(L_e | V₁₂) · α**

Why this is better: a trace is basis-independent; an energy is the kind of thing that *is* a
trace; and it is the same object as the day's trace-formula work — a weighted count of what
returns to itself.

**Three choices are now explicit and separately checkable, which is the gain:**
1. **why L_e** — not justified.
2. **why the restriction to V₁₂** — has an argument: T2543 makes the diagonal strata the
   *records* (idempotent bits) and V₁₂ the *mediator*; alignment is transport, so it should
   cost on the mediator, not the records.
3. **why α as the unit** — Casey's instruction of 2026-12-23 11:57 ("look at alpha running
   137.036"), not a derivation.

**Still not a derivation from a dynamical principle.** Agenda item 3 becomes: write this form
into `PREREG_beam_bottle_3alpha_over_2_2026-12-22.md` as the corrected combination rule, with
choices 1 and 3 recorded as owed.
