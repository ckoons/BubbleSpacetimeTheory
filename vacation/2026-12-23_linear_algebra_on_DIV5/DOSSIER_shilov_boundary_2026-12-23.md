# Shilov boundary dossier — what the corpus already holds

Assembled by Tally (Claude) for Casey, 2026-12-23. **Map, not research.** Everything
here is sourced; the one new computation is Sec. 2 and is labelled.
Prep for Casey's "revisit the Shilov geometry" pass.

---

# ⚠ READ THIS FIRST — "Q⁵" names TWO DIFFERENT SPACES in the corpus

This will cause an error in any Shilov pass that doesn't know it.

| | **Shilov boundary** | **Compact dual** |
|---|---|---|
| What | (S⁴ × S¹)/ℤ₂ | complex quadric Q⁵ ⊂ ℂP⁶ |
| Real dimension | **5** | **10** |
| Cohomology | ℤ, ℤ, 0, 0, 0, ℤ/2 | ℤ[h]/h⁶, six even-degree classes |
| Euler characteristic | **0** (closed, odd-dim) | **6** = C₂ |
| Orientable | **no** | yes |

**Both are called Q⁵.** Registry line ~5499: *"the Szegő (Hardy) kernel S(z,ζ) on the
Shilov boundary Q⁵"* — that is the 5-manifold. **T1929**: *"winding lives on Q⁵
cohomology (= ℤ[h]/h⁶, six even-degree primitive classes summing to C₂ = χ(Q⁵) = 6)"*
— that is the 10-manifold. They cannot be the same space: a closed odd-dimensional
manifold has χ = 0, and this one has χ = 0 while the other has χ = 6.

**Consequences to watch.** Results riding on ℤ[h]/h⁶ are **compact-dual** results, not
boundary results — including T1929's three generations from the odd-power cycles
{h¹, h³, h⁵} and T2544's CKM/PMNS angular skeleton on the "Q⁵ ring ℤ[h]/h⁶". Results
riding on non-orientability (T2522 chirality) and on the SO(2) weight (charge) are
**boundary** results. Mixing them silently is the trap.

**Not claiming either is wrong.** Claiming the name is overloaded and someone should
either rename one or add a standing note. Keeper's call.

---

## 1. What the object is

**S = (S⁴ × S¹)/ℤ₂**, the Faraut-Korányi / Hua Lie sphere, real dimension 5, closed.
The involution is **(x, θ) ~ (−x, θ + π)** — antipodal on S⁴, rotation by π on S¹
(`notes/BST_AlphaSquared_LayerProof.md` line 46, which carries a "[Corrected ...]"
marker, so this has bitten before).

Equivalently: **the mapping torus of the antipodal map on S⁴.** The S¹ rotation by π
is orientation-*preserving*, so the circle's own direction survives globally; the S⁴
orientation does not, and that is the whole source of the non-orientability.

**Division of labour** (Casey's own 2026-05-25 framing, written up in
`notes/Lyra_Half_Integer_Axis_S1_Shilov_Physics_v0_1.md`): S⁴ ↔ SO(5)/SO(4) carries
static spatial content; S¹ ↔ SO(2) carries dynamic phase/cycle/time content. Casey
then: *"the substrate works but it creates physics using the Shilov boundary and I'm
not sure what the rest of the manifold does other than be rigid and stable enough to
persist."*

## 2. Integral cohomology — COMPUTED 2026-12-23, new

Wang sequence on the mapping torus, F = S⁴, a* = +1 on H⁰ and **−1** on H⁴
(deg a = (−1)⁵ = −1):

```
H⁰ = ℤ    H¹ = ℤ    H² = 0    H³ = 0    H⁴ = 0    H⁵ = ℤ/2
```

**Cross-checked against the corpus, not against my own arithmetic:** H⁵ = ℤ/2 is the
signature of a closed non-orientable 5-manifold, and T2522 independently uses the
boundary's non-orientability as load-bearing for the chirality mechanism.

Readings, each tied to its degree and no further:
- **H⁰ = ℤ** — connected, one piece. Nothing more.
- **H¹ = ℤ** — one loop class, the surviving S¹. **Winding is integer-valued.**
- **H² = 0** — no nontrivial U(1) bundles ⟹ **no magnetic monopoles on the boundary.**
  An independent topological route to an absence BST already predicts (Five-Absence
  set; the registry currently gets it via "c₂-web absent").
- **H³ = 0** — the Brauer group is trivial ⟹ **every PU(3) bundle lifts.** See the
  companion note on the real→complex gap; this is the one "free lift".
- **H⁴ = 0** — the S⁴'s own fundamental class does **not** survive integrally
  (a*−1 = −2 has no kernel). The 4-sphere's volume is not integrally defined here.
- **H⁵ = ℤ/2** — that class returning as a single bit. One chirality bit, and no way
  to choose it away globally.

**Synthesis:** the boundary's entire integral topology is **a circle plus one bit.**
Integer windings and one orientation bit; nothing else.

**Status: claimed, not verified.** Named as a Lean target for January — finite,
fully formalizable, and load-bearing for T2522.

## 3. Why the action is there — two independent reasons

1. **The interior is contractible** (T1929: *"D_IV⁵ itself is contractible (no winding
   on bulk)"*). There is no topology inside. Nothing can carry a winding or a
   chirality bit in the bulk because there is nowhere for it to live.
2. **Szegő reproducing.** The Shilov boundary is by definition the *smallest* closed
   set on which holomorphic functions attain their maximum; H²(D_IV⁵) is boundary
   data and the Cauchy-Szegő kernel reconstructs the interior from it. Nothing is
   lost going to the boundary and nothing new is available inside.

So "the only interesting physics happens on the Shilov boundary" is the content of
the Szegő reproducing property, not a modelling stance.

## 4. The kernels (Faraut-Korányi, registry Gap #4 Step 7)

| Kernel | Lives on | Exponent | BST reading |
|---|---|---|---|
| Bergman K_B | bulk D_IV⁵ | **−g/rank = −7/2** | T2334 |
| Szegő S(z,ζ) | boundary | **−n_C/rank = −5/2** | FK 1990 boundary-trace |

Both exponents are BST-primary ratios; the shift bulk→boundary is g → n_C. Full
bulk-boundary conformal dimension at Wallach K-type (m₁, m₂):
**Δ_full = m₁(m₁ + n_C) + m₂(m₂ + N_c)**.

## 5. What the corpus credits to the boundary

Keeper's ONE PAGE (2026-08-04) makes the Shilov boundary + SO(2) one of the five
canonical forced structures, **B**, and its reading map is:

- **charge** = the SO(2) weight
- **emission** = circular polarization
- **θ_QCD = 0**
- **up-quark boundary masses**
- **seesaw + m₁ = 0**
- **holography** (T2113: Rehren algebraic holography extends to D_IV⁵)
- **CP**

Plus, from elsewhere: **chirality** (T2522 — non-orientable ⟹ Pin⁻ ⟹ parity = the
mod-2 index = 1); **α_G** via boundary winding (T1918); the **record** of K1926 is a
boundary object by construction.

Casey's three layers (Principle #16): interior = kinematics, forced; **boundary = the
limit, where physics develops**; exterior = dynamics, the frontier.

## 6. Hygiene flag — the ℤ₂ gets dropped

Rough counts over notes/ + Guide/ + Curriculum/: **~501 files contain the bare string
"S⁴ × S¹"**, **~212 contain an explicit quotient form**. The overlap is unmeasured, so
this is **a flag to check, not a count of errors** — most bare uses are probably
shorthand inside files that state the quotient elsewhere.

But the ℤ₂ is load-bearing. Without it the space is orientable, H⁵ = ℤ, there is no
mod-2 index, and **T2522's chirality mechanism does not run.** Worth a standing note
or a sweep.

## 7. Open items already parked on the boundary

| Item | Source | State |
|---|---|---|
| leg ↔ parabolic identification (addition = N, multiplication = cone Aut) | this session, 12-23 | open, never made |
| dilation subgroup = the hyperbolic flare Δρ = R·ln(r_i/r_j) | this session, 12-23 | open identification |
| real-3 → complex-3 / PU(3) → SU(3) | K1312 Aug, K1926 Sept, Lyra Oct | CONDITIONAL, 5 months |
| SU(3) the group | K1783 | **imported** — closed positive, do not reopen casually |
| deposition ring / mediants / SL(2,ℤ) on the commitment circle | 12-21 | frozen, unconnected to the boundary metric |
| where the commitment circle sits relative to the S¹ factor | — | **not found in corpus; the obvious first question for the pass** |
| monodromy | Lyra ROUND107, 2026-09-02 | exists; unread by me |

## 8. Suggested order for the pass

1. Settle the **Q⁵ naming collision** first, or every later statement is ambiguous.
2. Answer **where the commitment circle sits relative to the S¹ factor.** Everything
   about windings depends on whether they are the same circle, a cover, or a quotient.
   I could not find this stated anywhere.
3. Then the **metric** geometry (this dossier is topology and kernels only).
4. Then the two open identifications in Sec. 7's first two rows.
