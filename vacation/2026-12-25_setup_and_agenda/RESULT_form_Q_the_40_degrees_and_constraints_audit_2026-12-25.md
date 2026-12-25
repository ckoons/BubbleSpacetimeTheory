# RESULT — the quadratic form, the 40°, and a constraints audit (2026-12-25, 11:10-11:45)

Tally with Casey ("Ok try both items for today. And see if we can state the constraints
properly in older work."). Not corpus; no file in notes/, data/, play/ edited. Flags are for
Keeper / Lyra / Cal / Elie. Method: Casey's rule of 11:08 (name the theorem, write its
hypotheses, show each is met, show joint constraints on one object).

---

## Part 1 — the quadratic form Q

**What the corpus does in practice.** Paper 75 says "an integral quadratic form Q of signature
(5,2)". The toys that actually compute (1378, 1385, 1911) all use the same one:
**Q = x₁² + x₂² + x₃² + x₄² + x₅² − x₆² − x₇²**, the diagonal form. So the object is fixed de
facto; the paper's wording is what is loose. **Proposed: state this Q explicitly wherever
"Γ(137)" is defined.**

**Facts about this Q (standard; each to be re-checked in Lean in January, none computed here
beyond the two residues):**
1. It is the odd unimodular lattice of signature (5,2), and it is the only one: indefinite odd
   unimodular lattices are determined by their signature. No even unimodular lattice exists in
   this signature (5 − 2 is not a multiple of 8). So "the simplest integral form" is unambiguous.
2. It contains two independent rational null directions (x₁ = x₆, x₂ = x₇) and what is left,
   x₃² + x₄² + x₅², has none. So the quotient has cusps of **both** kinds (points and curves):
   the "multiple locations" are all present for this Q.
3. Level 3 and above gives a torsion-free subgroup (Minkowski), so the level-137 quotient is a
   manifold; primality of 137 is not needed for that.
4. Arithmetic subgroup ⇒ finite volume (Borel–Harish-Chandra); the quotient is an algebraic
   variety (Baily–Borel) with a model over ℚ (orthogonal Shimura variety). Non-compact
   (Meyer; see the note of this morning).

**A constraint the corpus does not state — the size of the quotient group.** Reducing the
integer group mod 137 does **not** reach all of SO₇(𝔽₁₃₇). An integral rotation of a
unimodular lattice has spinor norm in {±1, ±2} up to squares; 137 ≡ 1 (mod 8), so 2 and −1 are
both squares mod 137 (checked: both True). The image therefore lies in the index-2 subgroup
Ω₇(𝔽₁₃₇), and by strong approximation fills it. So
**Γ(1)/Γ(137) ≅ Ω₇(𝔽₁₃₇), of order ½·137⁹(137²−1)(137⁴−1)(137⁶−1) ≈ 3.7 × 10⁴⁴** — a finite
simple group. Toy 1911 writes the full |SO₇| "up to correction factors"; the factor is 2.
Derived from standard theory in my head; **flag: verify before use.**

**FLAG, Paper 81 Theorem 7.1(a), as written the justification does not hold:**
"|Γ(1)/Γ(137)| = |PSO(5,2,F₁₃₇)| … The count 823 = 6·137 + 1 follows from |PSO(5,2,F_p)| for
p = 137, using the Chevalley formula for … type B₂ over F_p."
- The finite group here is of type **B₃** (seven variables), not B₂. B₂ is the *restricted*
  root system of the real group; the two have been conflated.
- Its order is about 10⁴⁴. No formula for that order yields 823.
- 823 is the smallest prime that is 1 mod 137 (6·137 + 1). That is a fact about primes in a
  progression, not about a group order.
So the statement "823 primitive geodesic families" has no supporting argument in the text.
Whether the claim itself can be rescued is for Lyra/Keeper; under the rule it is currently an
assertion.

---

## Part 2 — is the 40° fixed by the geometry?

**Data, now verified by lookup (PDG listing):** average −1.2754 ± 0.0013 with a scale factor of
2.7 (the experiments disagree); PERKEO III −1.27641(45)(33). Required angle for
(5/3)·cos θ: 40.02° ± 0.03° (PERKEO III) or 40.07° ± 0.07° (average).

**Search, bounded and declared.** The angles the structure actually contains:
| source | angle |
|---|---|
| light cone; B₂ roots (short to long) | 45° |
| B₂ roots (short to short) | 90° |
| hexagonal packing | 30°, 60° |
| tetrahedron: edge to face / "magic" angles | 35.26°, 54.74°, 70.53° |
| direction of ρ = (5/2, 3/2) from the first axis | 30.96° (14.04° from the long root) |
| Peirce weights 1 : ½ as a slope | 26.57° |
| Koide phase in the corpus (2/9 **radian**) | 12.73° |
None is 40°. The nearest are 35.26° and 45°, each off by about 5°, i.e. more than a hundred
error bars.

**The only exact form is 2π/9: one ninth of a turn.** That needs a nine-fold structure. The
picture has threes (colour; three interfaces; three windings collected in 3D) and so 9 = 3 × 3
is not absurd, but **I can find no nine-fold symmetry stated anywhere in the corpus or in
Casey's statements**, and the corpus's own "2/9" is in radians, a different number. Inventing
one now would be fitting.

**Verdict:** not fixed by anything on the table. Status: **coincidence until a nine-fold
structure is independently motivated.** Not frozen as a prediction. If Casey's picture has a
reason for ninths, that reverses this.

---

## Part 3 — constraints audit of the tools used 12-21 to 12-25

| # | Where used | Theorem / fact | Hypothesis that matters | Shown? | Action |
|---|---|---|---|---|---|
| 1 | Papers 78, 81 | Selberg trace formula (simple form) | compact quotient | No: quotient is non-compact for every Q | restrict to discrete part or carry cusp/continuous terms (flagged this morning) |
| 2 | Paper 75 | Γ = SO(Q, ℤ) | Q specified | No ("an" form) | state the diagonal Q (Part 1) |
| 3 | Paper 81 Thm 7.1(a), toy 1911 | order of the mod-137 group | reduction map onto; correct Lie type | No: type B₃ not B₂; image has index 2; 823 unsupported | Part 1 flags |
| 4 | Thread Sec. 28 (mine) | branching SO(n) ↓ SO(n−1) is multiplicity-free | — | **Overstated by me:** I wrote "exactly one whole-number label per level". Multiplicity-free is true; but a state of SO(5) carries 2 + 2 + 1 + 1 = 6 labels down the chain (two each at the 5 and 4 levels). | **Corrected here.** "One rotation per dimension" (Casey) is about generators added, not labels. |
| 5 | Thread Sec. 16 | Paley–Wiener for tube domains | square-integrable boundary values (Hardy space); self-dual cone | implicit | add the class: "for finite-energy (L²) boundary functions" |
| 6 | Thread Sec. 16 | N of P₂ is a Heisenberg group | commutator pairing non-degenerate | yes (ℝ² ⊗ ℝ³ with centre Λ²ℝ²) | none |
| 7 | Thread Sec. 15.7; March note | Vol(D_IV⁵) = π⁵/1920 | Hua's normalisation of Euclidean volume on the bounded model | not stated in the thread | "in Hua's normalisation"; the 1920-cell count on S⁴ is normalisation-free |
| 8 | 12-23 dossier | H* of (S⁴×S¹)/ℤ₂ via Wang | antipodal map on S⁴ has degree −1 | yes | Lean in January |
| 9 | 12-19, 12-21 | twelve five-fold defects | closed sphere; only 5- and 6-fold sites | stated in the 12-19 note | none |
| 10 | 12-19; this morning | product formula "one number at two places" | the *same* non-zero rational at every place | asserted for BST, not shown | the lemma BST owes (note of this morning) |
| 11 | Thread Sec. 47 | two sheets in Lorentzian signature | dimension ≥ 2; time-like unit vectors | yes | none |
| 12 | Thread Secs. 45-48 | √(8/3) for four bodies | centre of mass at the origin; equal radii for n and p | assumed (isospin symmetry) | stated as assumption |
| 13 | 12-24 G prereg | "six" windings | — | four readings of one integer; not a theorem | already cautioned (Sec. 29) |
| 14 | 12-20 | "ATG floor" 1.5 | their general lower bound | not machine-checked | marked this morning |

**Count:** 14 tools examined; 6 fine as used; 3 needed a qualifier added (5, 7, 12); 1 was my
own overstatement, corrected (4); 4 are real gaps in corpus papers or toys (1, 2, 3, 10).

---

## Part 2, continued (11:16-11:35) — Casey: 40° was an eyeball; look at the math; probably 45°

Casey 11:16 (verbatim): *"40 was an 'eyeball approximation'. We should look at the math. I'd
probably look at 45 degrees."*

**So the 40° is withdrawn as a source** (by its author). (5/3)·cos 40° is closed as a
coincidence.

**What the math in the corpus is (read: notes/BST_AxialCoupling_gA.md, March 2026).** The
corpus value 4/π is derived as the projection of circular motion on the S¹ fibre onto the
straight decay axis: twice the average of |cos θ| round the circle. The factor of two is
argued two ways in that note (both helicities; a "Landé factor"), i.e. loosely.

**45° is already what the corpus has.** 4/π is exactly one over 45° measured in radians
(π/4). So "look at 45°" and "the corpus value" are the same number. And (5/3)·cos 45° is the
1.1785 that failed in yesterday's frozen family.

```
corpus 4/pi = 1.27324 = 1/(pi/4): one over the 45-degree angle in radians
(5/3) cos 45 = 1.1785  (in yesterday's frozen family as 5/3 / sqrt2: FAIL, 7.7% low)
best single (PERKEO III)  : angle with g_A = 1/angle: 44.888 +/- 0.020 deg ; (g_A / (4/pi) - 1) = +0.00249 = (0.341 +/- 0.060) alpha
PDG average               : angle with g_A = 1/angle: 44.924 +/- 0.046 deg ; (g_A / (4/pi) - 1) = +0.00170 = (0.233 +/- 0.140) alpha
POST HOC candidate (4/pi)(1 + alpha/(2 sqrt2)) = 1.27652 : +0.20 sigma best, +0.87 sigma average
simple coefficients inside the +/-1 sigma window of the best value: 1/pi=0.318, 1/3=0.333, 1/(2 sqrt2)=0.354, 3/8=0.375, 2/5=0.400
```

**Where that leaves g_A:** the 45° value is 0.25% low (5.7σ against the best measurement;
1.7σ against the average, whose error is inflated because the experiments disagree). Put as an
angle: the data want 44.89° ± 0.02°, not 45°. Put as a correction: (0.34 ± 0.06) × α, first
order.

**POST HOC observation, not adopted:** BST's first echo coefficient (12-21: one half times the
45° projection, 1/(2√2) = 0.354) lies inside that window; (4/π)(1 + α/(2√2)) = 1.27653 is
+0.2σ from the best value. But so do 1/π, 1/3, 3/8 and 2/5: the window is wide. And on 12-21
the echo entered at α², here it would have to be α¹; no reason on record. **This is a size
match, not a test.** The next experiments aim at a few parts in 10⁴ on g_A, which would
narrow the window to about ±0.015 and separate these.

**Under Casey's rule (constraints):** the March derivation samples the whole circle with equal
weight on S⁴ × S¹; the boundary is (S⁴ × S¹)/ℤ₂ (the ℤ₂-dropping flag of 12-23), and the
factor of two is exactly the kind of step that the quotient decides. That is the place to look
at the math: redo the projection on the quotiented boundary, state where the two comes from,
and only then ask what correction is left.
