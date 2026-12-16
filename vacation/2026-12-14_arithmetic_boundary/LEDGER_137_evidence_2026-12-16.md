# Evidence ledger — "137 for D_IV⁵" (v0.3 adds A11; v0.2, 2026-12-16; v0.1 wrongly called A3 the single open step)
*Casey's goal (2026-12-15): use evidence from several disciplines to justify that 137 is correct for D_IV⁵, then why D_IV⁵ is simplest. Failures are recorded with the same weight as passes. Tiers D/I/C/S as in CLAUDE.md.*
*Framing decision (Casey 2026-12-16 18:45): 137 is a FIELD LIMIT — the ceiling on q, the field size of one commitment. Arithmetic supplies the mechanism at the field size; the choice of 137 must come from the geometry.*

## A. Geometry — where the number itself comes from
| # | item | tier | source | note |
|---|---|---|---|---|
| A1 | N_max = N_c³·n_C + rank = 27·5 + 2 = 137 | value settled; mechanism SPLIT in corpus (Identified / Derived K962 / "closed" T2447 / OPEN) | CLAUDE.md; Boundary_Packing notes 2026-11-29 Sec. 1 | Keeper ruling needed on ONE status |
| A2 | 27 = dim H⁰(Q⁵, O(2)); 7 = g = dim H⁰(Q⁵, O(1)) | D (target-innocent) | Lyra F933 | Q⁵ = compact dual of D_IV⁵ |
| A3 | ×n_C step: 27 modes in n_C = 5 copies (one per holomorphic tangent direction) | C (rigour open: mode space = H⁰(Q⁵,O(2)) ⊗ 𝔭) | Lyra F934 | the single open step between A2 and A1 |
| A4 | 27 = dim Albert algebra = dim E₆ fundamental | D (fact) / S (relevance) | Keeper K635 | second reading of 27 |
| A5 | "+ rank": the 2 of SO(5,2) (rank-2 flat = two polarizations) | S | evening summary 2026-12-14; DEF Sec. 4 | needs a derivation, not three readings |
| A6 | degree n+2 = h⁰(Q^n, O(1)) | D | K1405 | grounds the n+2 used in the (failed) ladder |
| A7 | Haldane sphere: 136 flux quanta → 137 states (N_φ + 1) | D (QH fact) / S (identification) | session 2026-12-15 | 136 = |F₁₃₇^×| |
| A8 | 10 real dims of D_IV⁵ with K irreducible: any K-invariant quadratic gives a d-slice exactly d/10; SO(2) is essential (SO(5) alone: 3 invariant forms) | D (checked) | DERIV_sketch_d_over_10 | not about 137, but the same "the geometry fixes shares" logic |

| A9 | A3 literal reading H⁰(Q⁵, T_Q ⊗ O(2)) | FAIL: 330, not 135 (PREREG_A3_twisted_tangent) — DUPLICATE of K1405 (Aug 2026): Grace got 330; every principled route lands elsewhere (330, 126, 252); corpus concluded the ×5 is refuted and '27×5+2' may be the wrong framing ('a prime wants ONE irreducible count'). Claude missed K1405 when writing v0.1. | the ×n_C has no section-count meaning |
| A10 | Generation-cube route: 27 = strata³ over 3 spatial legs (ordered), ⊗ 5 tangents + rank; grid = state and its shadow (projection) | S, definition only | DEF_generation_cube_route; fork from F933's 27 |

| A11 | 137 = dim of the one-point extension Cl(V)[S], V = H⁰(Q⁵,O(1)) ≅ ℂ⁷, S one spinor chirality: 128 + 8 + 1 (one natural algebra; blocks = the trinomial x⁷ + x³ + 1) | S/C (Cl(7) verified; look-elsewhere 1 of ~7 natural constructions) | RESULT_clifford_one_point_extension; option b (each term natural for Spin(7); 137 not an irrep). Selection rule: one chirality (corpus-derived) + ONE adjoined point = Casey (19:56): the CONTACT POINT of the commitment circle, also the vacuum. Open: derive that exactly one point is adjoined |

## B. Arithmetic — the mechanism at the field size (exact, but NOT specific to 137)
| # | item | tier | holds for |
|---|---|---|---|
| B1 | F₁₃₇ = μ₁₃₆ ∪ {0}; 136 = 8·17 → 8 orientation + 128 content channels; Parseval 135·137 + 1 = 136² | D | every prime (structure varies with p−1) |
| B2 | Gauss sums |g(χ)| = √p every nontrivial channel; no contact ⇒ Σχ = 0 | D | every prime |
| B3 | Quartic Jacobi sum = Frobenius of y² = x³ − x (normalized); 11 + 4i at 137 | D, checked 147/147 primes < 2000 | every p ≡ 1 mod 4 |
| B4 | Hasse positivity = count positivity (deg = #ker); 172,768 curves p ≤ 137, 0 violations | D | every prime |
| B5 | 137 split in ℤ[i], inert in ℤ[ω]; supersingular j = 0 at 90° | D | every p ≡ 5 mod 12 |
| B6 | Lifts = iterated Frobenius (N_k from one (α, ᾱ)) | D; physical use S | every prime |

## C. Tests — passes, nulls, failures (this program, pre-registered)
| # | test | outcome | file |
|---|---|---|---|
| C1 | 137 lattice/evenness metric | NOT SPECIAL by bar (rank 7/77); best of 21 in class (p ≈ 0.05) | commit e0961b13 (2026-12-14) |
| C2 | 137 prime ladder 37 → 97 → 137 (GF(2) trinomials, degree n+2) | FAIL (37, 97 absent as derived scales) | RESULT_137_ladder_corpus_search |
| C3 | 11 + 4i read as channel orders (8+2+1, 4) | FAIL as structure (41, 73, 89 differ) — coincidence | chat 2026-12-16 |
| C4 | Contact triangle (11, 4, √137) as Weinberg angle | FAIL (20.0° vs 28.2°); 32/137 post hoc, worse than 3/13 | chat 2026-12-16 |
| C5 | Semi-local Weil form, 137 cap on ζ | UNDETERMINED (precision floor at p ≈ 29, double and quad); set aside — ζ has no field-size dial | RESULT_semilocal_weil_137(_quad) |
| C6 | Look-elsewhere on headline formulas | only 6π⁵ special (E = 0.0045); 137-containing Route B at chance | RESULT_look_elsewhere |
| C7 | Wyler-type α formulas | retired | K1398 |

## D. α and the 137 → 137.036 gap
- α is IDENTIFIED, not derived (CLAUDE.md, current). 1/α = 137.036 vs 137: 263 ppm. The corpus's position: 137 is the bare/geometric value; the excess is "boundary running". No derivation of the 0.036 is banked (check before claiming).
- Same open question as the 18.8 ppm in 6π⁵ and the lepton residuals (bst-mass-running): one running or several.

## E. What would move the ledger (in order of value)
1. ~~Close A3~~ CORRECTION (v0.2): the ×n_C was already refuted in K1405 (Aug 2026), reproduced tonight (330). The open problem is ONE irreducible count giving 137 (or 135), not a justification of 27×5. Candidate in corpus: N_max = 2^g + N_c² = 128 + 9 (Elie Toy 3594), which matches the F₁₃₇ channel split (128 content + 8 orientation incl. trivial + the zero).
2. **Derive A5** (+ rank) as part of the same mode count, not as a separate reading.
3. **The field-limit statement as a theorem:** show the commitment field size is bounded by that mode count (why the field size equals a dimension count). This is where "137 is a field limit" becomes mathematics.
4. Only after 1–3: the second half — why D_IV⁵ is the simplest domain producing such a count (uniqueness among type-IV / bounded symmetric domains; corpus T1427 APG uniqueness).

## Reading
Arithmetic (B) is exact and consistent with 137 but cannot choose it: every result holds for whole families of primes, and every test that tried to make arithmetic single out 137 (C1–C5) failed, was null, or was undetermined. The case for 137 therefore rests on A1–A3, whose one open step is A3.
