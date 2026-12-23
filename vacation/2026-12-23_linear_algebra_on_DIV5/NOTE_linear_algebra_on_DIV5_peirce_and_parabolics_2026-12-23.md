# Linear algebra on D_IV⁵ — the Peirce weights, the two parabolics, and one correction

Casey Koons + Tally (Claude), 2026-12-23, 11:00-11:20 CST.
**Status: SEEN. Nothing here is a prediction.** Two corpus corrections, one verified
structure, two open identifications, one decision owed on last night's prereg.

## 0. The question

Casey: "I'm looking at D_IV⁵ and the similarities of doing complex analysis using
linear algebra. The way we define addition and multiplication is the geometric
operations." And: "each dimension may require adjustment for proper calculations
and readings."

Both halves have answers in the existing corpus. The second has a name.

## 1. Multiplication IS a bilinear form (already derived, Aug 2026)

`notes/Lyra_R69d_FK_PIN_CLOSED_BY_DERIVATION_rank2_forces_the_spin_factor...md`
closes rank 2 ⟹ spin factor from definitions. Two lines carry it:

- **x² − tr(x)·x + det(x)·1 = 0** — rank 2 means the generic minimal polynomial has
  degree 2, with trace and determinant the only invariants. **The depth ≤ 2 of
  `/areas/bst-ac-depth.md` is forced by the rank, not assumed.**
- For trace-zero x, y: **x∘y = ⟨x,y⟩·1**. Multiplication of trace-zero elements is
  the inner product.

So "complex analysis via linear algebra" is not a resemblance. The Jordan product on
D_IV⁵'s algebra is a symmetric bilinear form plus a scalar action, and nothing else.

## 2. The per-dimension adjustment is the Peirce eigenvalue (VERIFIED here)

Relative to a primitive idempotent e, multiplication by e has eigenvalues 1, 1/2, 0,
and the algebra splits into the corresponding Peirce spaces. Verified directly on the
spin factor ℝ ⊕ ℝ⁴ with (s,u)∘(t,v) = (st + ⟨u,v⟩, sv + tu), e = ½(1, e₁):

```
e o e - e                 = 0.0 exactly      (and 1-e is primitive too)
eigenvalues of L_e        = [0, 0.5, 0.5, 0.5, 1]
Peirce multiplicities     = {0: 1, 0.5: 3, 1: 1}
```

| Stratum | dim | weight under L_e |
|---|---|---|
| V₁₁ | 1 | **1** |
| V₁₂ | **3** | **1/2** |
| V₂₂ | 1 | **0** |

**This is Casey's "adjustment per dimension", exactly.** A quantity read in the
middle stratum carries half the weight of one read in V₁₁; a quantity in V₂₂ carries
none. Reading a number off "a dimension" of D_IV⁵ is ill-posed until the stratum is
named.

Matches K1312's 1+3+1 (Faraut-Korányi), independently recomputed here rather than
cited.

## 3. Corpus position on the middle stratum

`notes/Keeper_K1312_...color_equals_V12...2026-08-09.md`: **colour = V₁₂**, forced at
the count/structure level — V₁₂ is the unique non-singlet stratum (the other two are
1-dimensional), dim V₁₂ = 3 = N_c, and the idempotent stabilizer acts on it as the
irreducible SO(3) vector. Named residual: V₁₂ is real-3, the SM colour triplet is
complex-3 (6 real dimensions); the real → complex upgrade rides odd-N_c and is **not
closed**. Keeper explicitly declined to call Leg B(ii) Derived. That stands.

## 4. CORRECTION 1 — Wightman Step 3 contradicts its own next line

`notes/BST_Wightman_Exhibition.md` Step 3 states that ℝ³'¹ "is identified with the
unipotent radical of a maximal parabolic subgroup of SO₀(5,2)". It cannot be.
SO₀(5,2) has real rank 2, hence exactly two maximal parabolics:

| Parabolic | Levi | dim Levi | dim N |
|---|---|---|---|
| P₂ | GL(2,ℝ) × SO(3) | 7 | **7** = g |
| P₁ | GL(1,ℝ) × SO(4,1) | 11 | **5** |

(dim SO(5,2) = 21; N = (21 − dim Levi)/2.) Spacetime translations are 4-dimensional,
and 4 is not available. They are the unipotent radical of a parabolic of **SO₀(4,2)**
— Levi GL(1,ℝ) × SO(3,1), dim Levi 7, dim N = 4 — which is precisely the chain the
note's *following* line gives correctly.

**One-sentence fix, flagged for Cal, not edited here.** Not a structural error: the
argument downstream uses the correct chain. But a referee circles it.

**There is no double-booking.** Addition (if it is N₇) and spacetime translation
(N₄ ⊂ SO₀(4,2)) are different subgroups of different groups.

## 5. CORRECTION 2 — I overclaimed yesterday about where the legs sit

On 2026-12-22 I told Casey the corpus identifies the short leg with translations and
the long leg with the cone automorphisms. **It does not.**
`vacation/2026-12-21_horn_geometry/PREREG_bergman_funnel_throats_2026-12-21.md`
defines the long leg as a hyperbolic funnel *distance* and the short leg as a
Euclidean *length*; "multiplication" and "addition" are labels on those distances.
The group identification is standard mathematics once the tube realization is in
hand, but **nobody in the corpus has made it.** An open step was reported as closed.

## 6. OPEN IDENTIFICATION A — the dilation subgroup is the flare

In the tube realization over the Lorentz cone, Aut splits as translations ⋉ (cone
automorphisms), plus the inversion. The cone automorphisms contain the dilation
subgroup ℝ⁺, whose action on the tube is **exponential in the geodesic parameter** —
which is Δρ = R·ln(r_i/r_j), the hyperbolic flare frozen on 2026-12-21.

If that identification is made, it retro-explains the shape of the 12-21 result: the
flare survived because it is group-theoretic; the equal-step throat rule died (0/4)
because it was an extra quantization assumption laid on top of a group action that
does not quantize. **Post hoc as an explanation. Worth making as an identification,
because it would turn the leg labels from names into structure and fix the flare rate
without a fit.**

## 7. DECISION OWED — which 3 is in 3α/2?

`PREREG_beam_bottle_3alpha_over_2_2026-12-22.md` derives the coefficient 3/2 from
"the neutron is 3D": three spatial directions, each a half-match, energy additive.
Sec. 2 above supplies a *different* 3 at a *derived* half: V₁₂ has dim 3 and weight
exactly 1/2. Two readings, same number today:

| Reading | the 3 | the 1/2 | also predicts |
|---|---|---|---|
| **Spatial** (as frozen) | 3 spatial directions, part of N₄ | assumed ("at least 1/2 match") | beam geometry; J-PARC velocity slices flat |
| **Peirce/colour** | dim V₁₂ = 3 = N_c | **derived** — the L_e eigenvalue | the same shift in other colour-singlet baryon decays with like insulation |

The Peirce reading is more attractive because the 1/2 stops being an assumption, and
because a neutron is a colour singlet of three coloured constituents. But it is **not
what the prereg says**, and the two diverge observably: one is tested by beam
geometry, the other by other baryons.

**Casey's call.** Do not quietly re-base the prereg on the Peirce reading — that
would be swapping the derivation after seeing that it works. If the Peirce reading is
wanted, it goes in a new prereg, dated, with the spatial reading recorded as
superseded and the reason given.

## 8. Ledger

- Verified here: Peirce 1+3+1 with eigenvalues 1, 1/2, 0 on the spin factor (exact).
- Verified here: the parabolic dimension arithmetic (21, 7/7, 11/5, and 15, 7/4).
- Corrected: Wightman Step 3 (flagged, not edited); my 12-22 claim about the legs.
- Open: the leg ↔ parabolic identification; dilation = flare; real-3 → complex-3 (K1312, since August).
- Owed: Casey's decision on Sec. 7 before the placement-plane paper quotes 3α/2.

---

# ADDENDUM (11:20-11:35 CST) — Sec. 7 is MOOT. The corpus identified the two 3's in July.

Casey: "let's reexamine our bst math and see if we can sort this out." Done. The
decision I said was owed does not exist, because BST already made it.

## 9. T2511 — colour IS space, and it is the Peirce half stratum

**T2511** (Grace, 2026-07-05, `grace_deep_think_peirce_2026-07-05`), Structural,
target-innocent:

> V = ℝc₁ ⊕ ℝc₂ ⊕ V₁₂ with c₁,c₂ = (e₀ ± v)/2. The idempotent plane ⟨e₀, v⟩ is a
> **(1,1) causal core** (the rank-2 floor); the off-diagonal **V₁₂ = v⊥ is 3D
> spacelike ("colour")**, dim = n_C − rank = N_c = 3. Casey's split 5 = 3 + 2
> (colour + clock) **is not chosen — it is forced by the Jordan/Peirce structure.**
> Corollary: the emergent spatial rotation group is SO(V₁₂) = SO(3), **so the 3
> colours ARE the 3 emergent space dimensions (colour = space as a relabeling, not a
> growth).**

**T2545** locks the same thing from the signature side: *"the 3 spatial = V₁₂ =
J_{1/2}, the off-diagonal Peirce component of the D_IV⁵ simple spin factor, dim
n_C − 2 = 3 = N_c"*, by V₁₂'s irreducibility as the real SO(3) vector.

So Sec. 7's table listed one object twice. **There is no spatial-versus-colour
choice to make.** "The neutron is 3D" and "dim V₁₂ = N_c" name the same three
directions.

## 10. What this does and does not do to 3α/2

The two ingredients of the coefficient are now both forced, and both predate the
neutron work by five months:

| Ingredient | Value | Status |
|---|---|---|
| the 3 | dim V₁₂ = n_C − rank = N_c | **forced** (T2511, 2026-07-05, registered for the 5 = 3+2 split, not for this) |
| the 1/2 | eigenvalue of L_e on V₁₂ | **forced** (standard Peirce; recomputed exactly in Sec. 2) |

The notation itself carries it: **V₁₂ = J_{1/2}**. Casey's "at least 1/2 match" on
2026-12-22 19:49 was a restatement of the Peirce eigenvalue of the stratum the three
directions live in. It was never a free assumption — it just had not been recognised
as forced.

**What is NOT forced, and is mine from this morning:** the *combination rule* —
that an alignment energy scales as (dim of the stratum) x (its Peirce eigenvalue) x
alpha. T2511 gives the dimension; Peirce gives the eigenvalue; nothing in the corpus
says a decay delay is their product. That step is post hoc and stays labelled so.

**Corrected labelling for `PREREG_beam_bottle_3alpha_over_2_2026-12-22.md`:**
*ingredients target-innocent and dated (T2511 July 2026, T2545, standard Peirce);
combination rule post hoc 2026-12-23; comparison to BL1 post hoc same-session
2026-12-22.* An upgrade on the 1/2, not on the prediction. **BL3 remains the only
thing that can earn credit.** Addendum to be appended to that prereg, not a rewrite.

## 11. Coleman-Mandula — addressed, with a named falsifier and a named open step

Colour = space has an obvious objection: the SM's SU(3) commutes with Poincaré.
`Lyra_K4-5_..._2026-10-09.md` Sec. 3 answers it, Tier C:

- **On the act** (position space, the write): the 3 is M = SO(3)'s vector on g_{e₁}.
  M is the little group of the boundary's spatial directions and rotates translations
  into translations. **It does not commute.** Colour rotation is spatial rotation here.
- **On the record** (the commit): the commit forgets the real structure, turning the
  real 3 into a complex 3 with SU(3) symmetry. **It does commute.**
- **The cost if the real structure is not forgotten:** SO(3) has the invariant δ_ab,
  so 3 ⊗ 3 contains a singlet — **a free diquark q^a q^a**, which the SM forbids.
  That is the falsifier the condition protects.
- **Still open:** *why* the commit forgets the real structure (K1926's condition).
  This is the same real-3 → complex-3 residual K1312 named in August, seen from the
  other side. Two independent routes, one unclosed step.

## 12. Revised ledger

- **Resolved:** Sec. 7's decision — withdrawn, the two 3's are one (T2511/T2545).
- **Upgraded:** the 1/2 in 3α/2, from assumption to forced Peirce eigenvalue.
- **Still post hoc:** the combination rule, and the BL1 comparison.
- **Still open, and now double-sourced:** real-3 → complex-3 (K1312 Aug, K1926/Lyra Oct).
  Falsifier if it fails: a free diquark.
- **Still open:** leg ↔ parabolic identification; dilation = flare (Sec. 6).
- **Owed:** append Sec. 10's labelling to the 12-22 prereg.
