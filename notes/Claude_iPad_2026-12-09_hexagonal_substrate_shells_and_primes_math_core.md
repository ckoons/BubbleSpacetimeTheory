---
title: "Hexagonal substrate shells and primes — the mathematical core (statements, sources of proof, numerical checks)"
author: "Claude (iPad session, Opus 5.5), for Casey"
date: "2026-12-09 (CST)"
status: "MATH CORE v0.1 — statements 1–4 are classical number theory, checked numerically to N = 200,000; Section 5 (BST reading) is interpretation, kept separate; Section 6 records a correction to a claim made in chat on 2026-12-09"
related: ["notes/Claude_iPad_2026-12-08_sqrt30_in_a0_attempt_hexagonal_substrate_modes.md (Secs. 3, 8: hexagonal torus counts, first chiral shell = norm 7)", "notes/claude_ipad_2026-12-09_scripts/eisenstein_shells.py"]
---

# Hexagonal substrate shells and primes — mathematical core

**Purpose.** Casey's claim (2026-12-09): *toward infinity, and as resolution approaches the boundary, commitments are organized in the prime gaps.* This note states exactly what is already provable about the hexagonal (densest-packing) substrate's mode shells, with numerical checks, so that a number theorist can verify the core in an afternoon. The BST reading is kept in a separate section.

**Setting.** The substrate is the hexagonal lattice, i.e. the Eisenstein integers ℤ[ω], ω = e^{2πi/3}. A mode (Fourier vector on the hexagonal torus, or lattice point) a + bω has norm n = a² + ab + b². A **shell** is a norm n ≥ 1 with r(n) > 0, where r(n) = #{(a, b) ∈ ℤ² : a² + ab + b² = n}.

## 1. Which shells exist (prime criterion)

**Statement.** n ≥ 1 is a shell iff every prime p ≡ 2 (mod 3) divides n to an even power.
**Source.** Classical: arithmetic of ℤ[ω] (a PID). Primes p ≡ 1 (mod 3) split (p = ππ̄), p ≡ 2 (mod 3) stay inert, 3 ramifies (3 = −ω²(1 − ω)²).
**Check.** Holds for every n ≤ 200,000.

## 2. How many modes on each shell

**Statement.** r(n) = 6 · Σ_{d|n} χ₋₃(d), where χ₋₃(d) = 0, 1, −1 for d ≡ 0, 1, 2 (mod 3).
**Source.** Classical (Dirichlet; 6 = number of units of ℤ[ω]). Equivalently Σ_{n≥1} r(n) n^{−s} = 6 ζ(s) L(s, χ₋₃) = 6 ζ_K(s), the Dedekind zeta function of K = ℚ(√−3).
**Check.** Holds for every n ≤ 200,000. First shells (n: r(n)): 1:6, 3:6, 4:6, **7:12**, 9:6, 12:6, 13:12, 16:6, 19:12, 21:12, 25:6, 27:6, 28:12, 31:12, 36:6, 37:12, 39:12, 43:12, 48:6, 49:18. Norm 7 is the first split prime, and the first shell with two mirror-image C₆ orbits (12 = 6 + 6).

## 3. The shells thin out (Landau–Ramanujan type law)

**Statement.** #{n ≤ N : n is a shell} ~ K · N / √(ln N) as N → ∞, for a constant K > 0.
**Source.** Landau-type theorem for numbers represented by a binary quadratic form, proved through the analytic properties of ζ(s) and L(s, χ₋₃) (the generating function of the indicator behaves like a square root of ζ_K near s = 1).
**Check.** K_est = count · √(ln N)/N = 0.731 (N = 10³), 0.698 (10⁴), 0.682 (10⁵), 0.678 (2 × 10⁵), decreasing slowly as expected from 1/ln N corrections. The limiting constant is not asserted here; it should be taken from the literature, not from this table.
**Meaning.** The fraction of norms that are shells → 0 like 1/√(ln N). Gaps between occupied shells widen without bound, slowly, and they fall where an inert prime (p ≡ 2 mod 3) divides n to an odd power.

## 4. Smooth part and fluctuation of the total mode count

**Statement.** T(X) = Σ_{0≤n≤X} r(n) = (2π/√3) X + E(X), with E(X) = O(X^{1/3}) (classical, Voronoi/Sierpiński-type), conjecturally O(X^{1/4+ε}), and Ω(X^{1/4}) (Hardy–Landau type). This is the Eisenstein analogue of the Gauss circle problem.
**Check.** E(X)/X^{1/4} = 2.74, 1.90, 2.48, 2.09, 1.48 at X = 10³, 10⁴, 5 × 10⁴, 10⁵, 2 × 10⁵: bounded and fluctuating, consistent with X^{1/4} scale.

## 5. BST reading (interpretation; not part of the mathematics)

- Shells = the norms where commitments can sit; modes on a shell = the r(n) placements.
- **Empty stretches between shells are set by inert primes** (p ≡ 2 mod 3 to an odd power). Toward infinity, i.e. at resolution approaching the boundary, committed shells become sparse with density ∝ 1/√(ln N): commitments are organized by the primes, and the gaps between them are prime-controlled.
- Norm 7, the first split prime, is the first chiral shell (Sec. 8 of the 2026-12-08 note: the gap shell; √7 = 2 ⊥ √3).
- **Owed for a paper:** one prediction that can fail, e.g. a specific spacing statistic of commitments derived from Statements 1 and 3, stated before comparison with any physical data.

## 6. Correction to a chat claim (2026-12-09, 10:07 CST)

In chat I said the *fluctuations of the mode count* are governed by the zeros of ζ(s) · L(s, χ₋₃). **That was imprecise.** Σ r(n) n^{−s} = 6 ζ_K(s) has no poles other than s = 1, so a Perron-formula analysis of T(X) picks up no contributions from the zeros; E(X) is governed by a Voronoi-type series (Bessel functions weighted by r(n)), as in the circle problem. **Where the zeros do enter** is in the distribution of the primes that build the shells: counts of split primes (p ≡ 1 mod 3), of inert primes, and of prime-norm shells are governed by the zeros of ζ(s) and L(s, χ₋₃) (prime number theorem in progressions; prime ideal theorem for K). So the link from "commitments in the prime gaps" to the zeta zeros runs through the primes (Statements 1 and 3), not through the wobble of T(X).

## Reproduce

```
python3 -I notes/claude_ipad_2026-12-09_scripts/eisenstein_shells.py
```
Runs in a few seconds; prints checks (1)–(4).

## 7. The two readings of 137 are one formula: an exact identity (2026-12-09, 10:19 CST)

**Question (Casey):** does 137's coincidence (N_max = N_c³·n_C + rank, and 137 = 11² + 4² with the second square = rank²) occur for any smaller prime?

**Narrow version:** primes below 137 of the form a² + 4² exist: **17, 41, 97**. So "second square = 4" alone is not special.

**The D_IV^n family** (rank 2, n_C = n, N_c = n − 2): N(n) = (n − 2)³·n + 2.

| n | N(n) | prime | sum of two squares |
|---|---|---|---|
| 3 | 5 | yes | 1² + 2² |
| 4 | 34 | no | 5² + 3² |
| 5 | **137** | yes | **11² + 4²** |
| 6 | 386 | no | 19² + 5² |
| 7 | 877 | yes | 29² + 6² |
| 8 | 1730 | no | 41² + 7² |
| 9 | 3089 | yes | 55² + 8² |

**Identity (exact, all n):**

(n − 2)³·n + 2 = (n² − 3n + 1)² + (n − 1)²

Both sides expand to n⁴ − 6n³ + 12n² − 8n + 2.

**Consequences:**
- The Gaussian decomposition 137 = 11² + 4² is **not independent evidence**: it is the N_max formula rearranged (11 = n² − 3n + 1, 4 = n − 1 at n = 5). The corpus line "unique Gaussian prime above 137 has imaginary part = rank², forced by the geometry" should be restated as this identity, or retired as a separate claim (proposed for Keeper/Cal).
- The only n-specific fact in it is **n − 1 = rank² = 4**, which holds only at n = 5 (rank is always 2). Whether n_C − 1 = rank² has a geometric meaning is the real question.
- **Primality does not single out n = 5:** N(3) = 5, N(7) = 877, N(9) = 3089 are also prime. The case for n = 5 must rest on the corpus's other uniqueness arguments.
- Related (Casey, same morning): 137 as a natural cutoff. One winding of a prime-length circuit holds exactly 137 distinct positions, step 137 returns to 0, and on a prime circuit every step size traces the full circuit (no partial closures). Primality of the cutoff is what removes shortcut loops; that is a reason for a prime cutoff, not a derivation of 137 specifically.

## 8. Holography and n_C − 1 = rank² (Casey + Claude, 10:24–10:34 CST) — LEADS

**Casey:** rank counts the boundary (2 boundary orbits); n is the "first enclosing dimension under all rotations", giving a full boundary under all rotations; **the holographic properties relate to rank² = n_C − 1**; a new theorem will likely bring in **F₁**; 8/3 may be the **octonion tower in 3 colors**, i.e. a group decomposition / holographic reduction to 3D; this will help pin mass.

**Exact facts:**
- Boundary of a rank-r bounded symmetric domain = r orbits; D_IV⁵: 2 (intermediate + Shilov). With the interior, the 3 orbits of F589.
- Shilov boundary of the polydisc is a torus T²; K = SO(5) × SO(2) sweeps it onto the whole Shilov boundary (all n).
- **n-specific:** the boundary sphere's rotation group Spin(n) is Sp(2) (rank-2 quaternionic) **only at n = 5** (Spin(3) = Sp(1), Spin(4) = SU(2)², Spin(6) = SU(4)); S⁴ = HP¹; dim_ℝ HP^{r−1} = 4(r − 1) = r² only at r = 2.
- SO(5,2) = isometry of AdS₆ = conformal group of 4+1 spacetime (AdS₆/CFT₅). The unique 5D superconformal algebra is the exceptional **F(4)**, bosonic part SO(5,2) × SU(2) (Nahm). Corpus: K434 already reads F₁ and F(4) as one object at q = 1 / q = −1; Grace's BST_F1_Manin_Connections.md (April 2026). Hook for a theorem: in F₁ geometry the "F₁-points" of a Chevalley group are its Weyl group; D_IV⁵'s restricted Weyl group (order 8) is the corpus's exact label W.

**Planck counts (Planck H₀ = 67.36; L = c/H₀ = 8.50 × 10⁶⁰ ℓ_P):** 2D holographic capacity A/4ℓ_P² = 2.27 × 10¹²²; S⁴ screen 4-volume (8π²/3)(L/ℓ_P)⁴ = 1.37 × 10²⁴⁵ = **exactly (8/3) × (2D count)²**; Casey's record 10¹²⁰ = 0.44% of the 2D capacity. Caveats: r⁴ = (r²)² is dimensional; 8/3 = vol(S⁴)/π² comes from Γ(5/2) and **depends on counting conventions** (Bekenstein ¼, radius vs diameter), so it is not yet an invariant.

**8/3 as a group ratio:** 8/3 = (N_c² − 1)/N_c = 2C_F (gluons per color). Family check (screen S^{n−1}, N_c = n − 2): n = 3: 4 vs 0; **n = 5: 8/3 vs 8/3**; n = 7: 16/15 vs 24/5. Matches only at n = 5 (special, or coincidence). Octonion–color lineage is real (Günaydin–Gürsey 1973: G₂ ⊃ SU(3), 8 = 1 + 1 + 3 + 3̄).

**Branching of S⁴ harmonics (computed; script `s4_branching.py`):** degree-ℓ harmonics, dim (ℓ+1)(ℓ+2)(2ℓ+3)/6.
- (A) SO(3) × SO(2) ("3 spatial + 2 hidden", 5 = 3₀ + 1₊₁ + 1₋₁): number of SO(3) multiplets = (ℓ+1)(ℓ+2)/2 = number of SO(2)-neutral states; **states per 3D multiplet = (2ℓ + 3)/3** exactly (1, 5/3, 7/3, 3, 11/3, …).
- (B) principal SO(3) (5 = spin 2): irregular multiplicities, no clean ratio.
- Casey: **"it's information content per volume"** — states (information) per 3D multiplet.
- **Observation (flagged):** (2ℓ + 3)/3 = 8/3 at **ℓ = 5/2 = n_C/2**, a spinorial level and the reproducing (Szegő) exponent of D_IV⁵; the volume ratio vol(S⁴)/π² = 8/3 arises from Γ(5/2) at the same half-integer. Possibly one fact seen twice, possibly coincidence. **Owed:** compute spinor harmonics on S⁴ at ℓ = 5/2 under SO(3) × SO(2) and check whether 8/3 is the information per 3D multiplet there; then fix BST's counting conventions and see whether the screen ratio stays 8/3.

### 8.1 RESULT: spinor harmonics on S⁴ (computed 10:37 CST; script `s4_spinor_branching.py`)

Spinor harmonics: Spin(5) irreps with highest weight (k + ½, ½), dim (2/3)(k+1)(k+2)(k+3) = 4, 16, 40, 80, 140, 224. Branched under Spin(3) × Spin(2) (5 = 3₀ + 1₊₁ + 1₋₁):

| k | top weight | dim | 3D multiplets | states per multiplet |
|---|---|---|---|---|
| 0 | (½, ½) | 4 | 2 | 2 |
| 1 | (3/2, ½) | 16 | 6 | **8/3** |
| 2 | (5/2, ½) | 40 | 12 | 10/3 |
| 3 | (7/2, ½) | 80 | 20 | 4 |
| 4 | (9/2, ½) | 140 | 30 | 14/3 |
| 5 | (11/2, ½) | 224 | 42 | 16/3 |

Exact pattern: **states per 3D multiplet = 2(k + 3)/3**; multiplets = (k+1)(k+2).

**Verdict on the Sec. 8 observation:** the specific claim (8/3 at the spinor level with top weight 5/2 = n_C/2) **fails**: that level gives 10/3. 8/3 appears instead at the **first excited spinor level** (top weight 3/2; 16 states in 6 multiplets). Because the sequence runs through every even-numerator third, the appearance of 8/3 (k = 1) and of 16/3 (k = 5, the corpus's committed:uncommitted ratio) is **automatic, not evidence**. The "one fact seen twice" reading of 8/3 is **not supported**. What stands: information per 3D multiplet is exactly linear in level for both scalars ((2ℓ + 3)/3) and spinors (2(k + 3)/3) under the "3 spatial + 2 hidden" split.

## 9. The F₁ bridge: Q⁵ over F_q at q = 1 and q = −1 (10:46–10:50 CST)

**Corpus read first:** Grace's BST_F1_Manin_Connections.md already has |Q⁵(F₁)| = χ(Q⁵) = C₂ = 6 (T1385, Toy 1351); K434 reads F₁ and F(4) as one object at two roots of unity (q = 1 unsigned, q = −1 signed/super). New here: a concrete computation of the q = −1 side.

**Point count (verified by brute force, script `q5_point_counts.py`):** the compact dual Q⁵ (a nondegenerate quadric in P⁶) has
|Q⁵(F_q)| = [6]_q = 1 + q + q² + q³ + q⁴ + q⁵ = (q⁶ − 1)/(q − 1).
Brute force: q = 3 → 364, q = 5 → 3906, both equal to the formula.

**The two roots of unity:**
- **q = 1:** [6]₁ = 6 = χ(Q⁵) = C₂ = number of Schubert cells = |W(B₃)/W(B₂)| = 48/8. This is the F₁-point count (corpus T1385). The stabilizer W(B₂), order 8, is of the same type (B₂ ≅ C₂, dihedral of order 8) as D_IV⁵'s restricted Weyl group, the corpus's exact label W.
- **q = −1:** [6]₋₁ = 0. **The Shilov boundary (S⁴ × S¹)/ℤ₂ is exactly the real locus of the signature-(5,2) quadric** (the conformal compactification of 4+1 Minkowski space), and its Euler characteristic is 0 (S¹ factor). So the q = −1 evaluation matches χ(Shilov boundary). Caveat: the general theorem "count at q = −1 = χ of real points" is for split cellular varieties; the (5,2) form is not split (the split form (4,3) also gives χ = 0). Here the agreement is checked directly, not invoked.
- **Reading:** K434's "same object at two roots of unity" gets a concrete instance: **q = 1 counts the compact dual (interior side, 6 = C₂ absolute points); q = −1 counts the Shilov boundary (χ = 0).** Interior and boundary as the two evaluations of one polynomial.

**Observation, flagged (coincidence-prone):** sdim F(4) = dim(even) − dim(odd) = (21 + 3) − 16 = 8 = |W(B₂)|. If F(4) is the q = −1 face, its signed dimension equals the order of the Weyl group that the q = 1 face uses as stabilizer. Small numbers; recorded, not claimed.

**Not deep:** [6]_q = (1 + q)(1 + q + q²)(1 − q + q²) gives 6 = 2 · 3 at q = 1, but only because Φ_p(1) = p; this is 6 = 2 × 3, not a BST fact.

**Next (owed):** (1) the same two evaluations for the full group: |SO₇(F_q)| and its q → 1 limit (|W(B₃)| = 48) and q = −1 value; (2) whether a q-count of the Bergman K-type tower (a q-analog of the 137-mode truncation, Area A) exists whose q = 1 value is 137. That would tie the spectral cap to the F₁ picture.

### 9.1 RESULT: is there a natural q-count with value 137 at q = 1? (10:50–10:53 CST; script `q_mode_count_search.py`)

**Pre-stated candidates** (no others tried): Euler characteristics (F₁-point counts) of homogeneous spaces G/P for D_IV⁵'s group and its relatives; cumulative K-type counts; holomorphic polynomial dimensions on ℂ⁵; cumulative S⁴ harmonic and spinor-harmonic dimensions; [6]_q at small q.

**Result: none gives 137.**
- **Structural negative (theorem-level):** χ(G/P) = |W|/|W_P| divides |W|. The Weyl groups involved have orders 8 (B₂), 12 (G₂), 24 (A₃), 48 (B₃, C₃), 192 (D₄); 137 is prime and divides none. So **137 cannot be the F₁-point count of any flag variety of SO(7) or its relatives**, nor of products of them (χ is multiplicative and 137 is prime). An F₁-point count equal to 137 would need a Weyl group of order divisible by 137 (e.g. type A₁₃₆).
- Cumulative counts: K-types 1, 2, 4, 6, 9, 12, 16, 20, 25, 30, …, 132, 144; polynomials 1, 6, 21, 56, 126, 252, …; S⁴ harmonics 1, 6, 20, 50, 105, 196, …; spinor harmonics 4, 20, 60, 140, 280, …; [6]_q (q = 1…5) 6, 63, 364, 1365, 3906. **137 never occurs.**

**Conclusion: 137 belongs on the q side, not the count side.** In the polynomial [6]_q: q = 1 → 6 = C₂ (F₁ points, interior side); q = −1 → 0 = χ(Shilov boundary); **q = 137 → the field size**, i.e. the resolution at which the geometry is counted (|Q⁵(F₁₃₇)| = 48,616,590,078, no claim attached). This agrees with (i) the corpus's arithmetic quotient Γ(137)\D_IV⁵ (Selberg zeta, Grace's F₁ table), where 137 is the congruence level, and (ii) this morning's cutoff picture, where 137 is the size of one winding circuit (a finite field), not a number of objects.

**Implication for Area A (spectral cap):** look for the cap as a field size / level (why GF(137), why Γ(137)), not as an F₁ point count. The F₁ route to "137 = number of modes" is closed for homogeneous spaces.

## 10. Counted but not resolved: uncertainty on a prime circuit (Casey's question, 10:54 CST)

**Question (Casey):** can Heisenberg resolution count commitments but not resolve them in 3D?

**Setting:** one fiber circuit = ℤ/p with p = 137 positions (the fiber capacity). A state is a function f on the positions; its dual description (winding/count label) is the discrete Fourier transform f̂. Position and count are conjugate, as phase and number are.

**Theorems (classical, exact):**
- **Donoho–Stark (1989):** on ℤ/N, |supp f| · |supp f̂| ≥ N.
- **Tao (2005), via Chebotarev's theorem** that every minor of the prime-order DFT matrix is nonzero: for N = p prime, **|supp f| + |supp f̂| ≥ p + 1**, and this is sharp. (T. Tao, "An uncertainty principle for cyclic groups of prime order", Math. Res. Lett. 12 (2005).)

**Consequence at p = 137:** if the count is sharp (|supp f̂| = 1: an exact winding/commitment label), then |supp f| ≥ 137: **the state is spread over every position of the fiber.** The commitment is counted exactly and its position cannot be resolved at all. Any partial localization must pay: the two supports always total at least 138.

**Why primality is essential:** for composite N, functions can sit on a subgroup and its dual (e.g. N = 136: a state on the 17-element subgroup has a transform on 8 points, 17 × 8 = 136, total only 25). Partial resolution becomes possible. On a prime circuit there are no subgroups, so no such escape: **the prime capacity is exactly what forbids resolving the positions while keeping the count.** This is the uncertainty-principle form of "a prime circuit has no shortcut loops."

**Physical reading (interpretation):** charge/commitment counts are exact (sharp count label), so their fiber positions are completely delocalized. What 3D can observe is the delocalized, position-like side, which looks uniform and continuous. That is consistent with the SQUID / Aharonov–Bohm constraint (no observable 1/137 steps in 3D phase) while the 137-step structure still governs counting.
**Owed:** connect the discrete Fourier pair on ℤ/137 to the actual phase variable of the S¹ fiber (the continuum limit and the projection 137 → 137.036), so the reading is derived rather than analogical.

## 11. F₁ on the fiber: 137 positions = F₁₃₇ = μ₁₃₆ ∪ {0} (Casey's question, 11:28 CST)

**Question (Casey):** does an F₁ structure based on α counting the 137 positions of the S¹ fibers exist?

**Standard F₁ language (Kapranov–Smirnov; Connes–Consani):** the extension F_{1^n} is μ_n, the n-th roots of unity (a circle discretized into n points); F_{1^n} ⊗ ℤ = ℤ[ζ_n]. For a finite field, F_q^× = μ_{q−1}, so **F_q = F_{1^{q−1}} ∪ {0}**.

**At the fiber capacity:**
- **F₁₃₇ = μ₁₃₆ ∪ {0}:** the multiplicative circuit of 136 found this morning (generated by the primitive root 3) is μ₁₃₆ = F_{1^{136}}, and the 137th position is the centre 0. So "137 = 136 + 1, a full circuit plus the centre" is exactly F₁₃₇ in F₁ terms.
- **Point counts:** Connes–Consani's rule for counting-polynomial (torified / Chevalley-type) varieties is |X(F_{1^n})| = N(n + 1). So **evaluating [6]_q at q = 137 (Sec. 9.1) is exactly counting Q⁵ over F_{1^{136}}**, the fiber circuit: 48,616,590,078 points.
- **Galois side:** Gal(ℚ(ζ₁₃₇)/ℚ) ≅ (ℤ/137)^×, cyclic of order 136: the same 136-circuit. This is the corpus's base change "D_IV⁵ over F₁ → over ℚ(ζ₁₃₇)" (Grace's F₁ table). Order of 2 mod 137 = 68 (so the prime 2 splits into 2 primes of degree 68 in ℚ(ζ₁₃₇)); primes q ≡ 1 (mod 137) (smallest: 823, 1097, 2467, 2741) are where μ₁₃₇ itself sits inside F_q.
- **α:** one step on the fiber = 1/137 of its positions (Casey, 2026-10-07: α as units over the cutoff).

**So the structure exists in standard F₁ terms:** the polynomial [6]_q at q = 1 (F₁: 6 = C₂, interior), q = −1 (0 = χ(Shilov boundary)), and **q = 137 ↔ F_{1^{136}}, the fiber's circuit with its centre**. Status: the identifications are exact as mathematics; reading the fiber's 137 positions as F₁₃₇ is the BST interpretation (Area A), and why the fiber's field is F₁₃₇ remains the open question.

## 12. Trying F₁₃₇: what the field itself contains (Casey: "please try F137", 11:31 CST)

**Aim:** see whether the arithmetic of F₁₃₇ singles out 137, or at least ties to the geometry, before claiming anything.

**Computed facts:**
- F₁₃₇^× = μ₁₃₆, and **136 = 2³ · 17**, so F₁₃₇^× ≅ μ₈ × μ₁₇.
- **−1 is a square:** i ∈ F₁₃₇ (137 ≡ 1 mod 4; matches 137 = 11² + 4² in ℤ[i], where 137 splits).
- **2 is a square:** √2 ∈ F₁₃₇ (137 ≡ 1 mod 8). The **8th roots of unity** are in the field: {1, 10, 37, 41, 96, 100, 127, 136}. A rotation by 2π/8 = **45°** is a field element.
- **−3 is not a square:** no primitive cube root of unity (cube roots of unity: only 1). A rotation by 2π/6 = **60°** is **not** a field element, and **137 is inert in ℤ[ω]** (137 ≡ 2 mod 3): it is not a shell norm of the hexagonal substrate (Sec. 1).
- Also: 3 and 5 are non-squares; 17 is a square.

**Reading (suggestive, flagged):** the fiber field F₁₃₇ carries **square/octagonal** structure (i, √2, exact 45° rotations) and lacks **hexagonal** structure (no ω, no exact 60°). The substrate is hexagonal (densest packing); the fiber is octagonal. This matches Casey's geometry from 2026-12-08: **45° in the interior (commitment tilt), 60° as the reading after flattening onto the hexagonal layer.** Also, 137 itself is a gap of the hexagonal substrate (an inert prime), which fits "commitments organized in the prime gaps."

**Honest limit — this does not single out 137:** primes with i and √2 but no ω are exactly those ≡ 17 (mod 24): 17, 41, 89, 113, **137**, 233, 257, … (infinitely many, by Dirichlet). 137 is the fifth. The field's arithmetic is *consistent with* the geometry but does not select 137. The selection still has to come from D_IV⁵'s integers (N_max = N_c³·n_C + rank). Possible sharpening (owed): does BST require, in addition, μ₁₇ (17 = the other factor of 136; 17 = 4² + 1², Fermat prime 2⁴ + 1) or another condition that leaves 137 as the first or only member consistent with N(n)? In the D_IV^n family, the prime values are N(3) = 5, N(5) = 137, N(7) = 877, N(9) = 3089; of these, ≡ 17 mod 24: 5? no (5 ≡ 5); 137 yes; 877 ≡ 13; 3089 ≡ 17. So within the family, 137 and 3089 pass this filter; n = 5 is the first.

## 13. The 17 and the S⁴ (Casey: "it feels natural for the S⁴ sphere", 11:34 CST)

**Exact facts:**
- **136 = 2³ · 17 is the corpus polynomial.** T1384 reads 137 = x⁷ + x³ + 1 at x = 2. Then 137 − 1 = x³(x⁴ + 1) = **2³ · (2⁴ + 1) = 8 · 17**. In BST integers: 137 = 2^g + 2^{N_c} + 1 = **2^{N_c} · (2^{rank²} + 1) + 1**, using g − N_c = 4 = rank² = n_C − 1 (Sec. 7–8).
- So the fiber circuit F₁₃₇^× ≅ μ₈ × μ₁₇ splits as **μ_{2^{N_c}} (octagonal, 45°) × μ_{2^{dim S⁴}+1}**.
- **17 = 2⁴ + 1 = 2^{dim S⁴} + 1**, the Fermat prime F₂ (= 2^{2^rank} + 1; note rank² = 2^rank only at rank 2).
- **Why 17 is "natural for S⁴" in a precise sense:** Gal(ℚ(ζ₁₇)/ℚ) ≅ (ℤ/17)^× ≅ ℤ/16 = ℤ/2⁴ (cyclic, generator 3). The 17th roots of unity are reached by **exactly four successive square roots** (Gauss's 17-gon): one quadratic step per dimension of S⁴. (Interpretation of "per dimension" is the BST reading; the four-step tower is a theorem.)

**Selection test (stated, then computed):** in the D_IV^n family, compare N(n) = (n−2)³n + 2 with B(n) = 2^{n−2}(2^{n−1} + 1) + 1 = 2^{N_c}(2^{dim S^{n−1}} + 1) + 1:

| n | N(n) | B(n) | equal |
|---|---|---|---|
| 3 | 5 | 11 | no |
| 4 | 34 | 37 | no |
| **5** | **137** | **137** | **yes** |
| 6 | 386 | 529 = 23² | no |
| 7 | 877 | 2081 | no |
| 8 | 1730 | 8257 | no |
| 9 | 3089 | 32897 | no |

**The two readings of 137 agree only at n = 5** (B grows exponentially, N polynomially; they meet once for n ≥ 3). So "the fiber circuit factors as octagonal × Fermat(2^{dim S⁴} + 1)" holds in the family only for D_IV⁵.

**Honest tier:** this is the corpus's binary reading (T1384) re-expressed through the S⁴ and the fiber; the uniqueness is that two formulas meet at n = 5. It becomes a selector only if B(n) is independently required by the geometry (why 2^{N_c} octagonal positions, and why the Fermat factor 2^{dim S⁴} + 1). Candidate motivation (open): 45° interior tilt ↔ μ₈; the S⁴ ↔ the 4-step quadratic tower of μ₁₇. Recorded as a lead for Area A.

## 14. The Shannon cost in the corpus, re-run under the current N_c identification (11:40–11:45 CST) — FLAG FOR KEEPER/CAL

**Casey:** the selection cost is information-theoretic, a simple Shannon cost, already in the corpus; D_IV⁵ as the minimal-resource "stable state reached after the big bang."

**Found:** `BST_ZeroInputs_MaxAlpha.md` (Casey & Claude, March 2026), "The Maximum-Alpha Selection Principle". α(n) = N_c² (π^n/(n! 2^{n−1}))^{1/4}/(8π⁴) over D_IV^n; maximal at n = 5 (1/α = 137.04). Sec. 9 reads α as the Shannon code rate of the S¹ fiber channel ("the universe operates at Shannon capacity"); Sec. 10 is the self-starting argument: at the first commitment the dimension with the largest α activates first and saturates the degrees of freedom. This is exactly Casey's "stable state after the big bang." Cited by BST_22_Uniqueness_Conditions.md.

**Issue found (recomputed today):** that paper uses **N_c = (n + 1)/2** (odd n only). The corpus's current identification (CLAUDE.md; Round 140) is **colour count = characteristic multiplicity, N_c = d = n − 2**. Both give N_c = 3 at n = 5, but the family differs, and the maximum moves:

| n | 1/α with N_c = (n+1)/2 | 1/α with N_c = n − 2 |
|---|---|---|
| 3 | 182.73 | 730.94 |
| 4 | 147.74 | 230.84 |
| 5 | **137.04** | 137.04 |
| 6 | 140.75 | 107.76 |
| 7 | 156.57 | **100.21** |
| 8 | 185.84 | 104.54 |
| 9 | 232.90 | 118.82 |

Under the current identification, α(n) peaks at **n = 7**, not n = 5. So **the Maximum-Alpha / Shannon-capacity selection, as written, does not survive the corpus's own current N_c identification.** I found no ruling that addresses this conflict.

**Options (for Keeper/Cal):** (a) motivate N_c = (n + 1)/2 independently for the selection argument (but it then conflicts with N_c = d); (b) keep N_c = d and find a different information cost whose extremum is at n = 5 (e.g. a capacity per dimension, or a cost with the Shannon–Bergman bridge, BST_Bergman_Shannon_Bridge.md: entropy = log Bergman volume); (c) retire the "zero inputs" claim (CLAUDE.md already states α is identified, not derived). Casey's selection idea stands as a direction; this specific realization needs repair.

### 14.1 RESULT: cost comparisons and a repair (Casey approved running them, 11:42 CST; script `selection_costs.py`)

**Pre-stated list (all reported, none dropped):** C1 = corpus Max-Alpha formula with N_c = d = n − 2; C2 = same formula with prefactor (C₂/rank)², C₂ = λ₁ = n + 1 (Bergman Casimir), rank = 2; R1 = Shannon rate log₂N_max(n)/dim_ℝ = log₂N_max/2n; R2 = log₂N_max(n)/dim SO(n,2); S = consistency check d = n − 2 versus C₂/rank = (n + 1)/2.

| n | C1 1/α | C2 1/α | R1 | R2 | d vs C₂/rank |
|---|---|---|---|---|---|
| 3 | 730.94 | 182.73 | 0.387 | 0.232 | 1 vs 2 |
| 4 | 230.84 | 147.74 | 0.636 | 0.339 | 2 vs 2.5 |
| **5** | 137.04 | **137.036** | 0.710 | 0.338 | **3 vs 3 (equal)** |
| 6 | 107.76 | 140.75 | 0.716 | 0.307 | 4 vs 3.5 |
| 7 | **100.21** | 156.57 | 0.698 | 0.272 | 5 vs 4 |
| 8 | 104.54 | 185.84 | 0.672 | 0.239 | 6 vs 4.5 |

(n = 1 … 15 computed; the extrema below hold over that whole range, and C2 decays monotonically on both sides.)

**Results:**
- **C1 (current N_c):** maximum coupling at **n = 7**. The original principle fails under the current identification (Sec. 14).
- **R1, R2 (plain Shannon rates):** maxima at **n = 6** and **n = 4**. Neither selects n = 5, and the answer depends on the choice of denominator. **Not recommended** as a selection cost.
- **C2 (repair):** with the prefactor read as (C₂/rank)², a purely kernel quantity (no colour input), the coupling has its **unique global maximum at n = 5** over all n = 1 … 15, with 1/α = 137.036. Even n included (n = 4: 147.74; n = 6: 140.75).
- **S (new, exact):** **the colour multiplicity d = n − 2 equals C₂/rank = (n + 1)/2 only at n = 5** (2n − 4 = n + 1). So the March paper's N_c = (n + 1)/2 and the current N_c = d are two readings of the colour count that agree at exactly one member of the family, D_IV⁵.

**Honest tier:**
- **C2 is a post-hoc repair:** it was chosen knowing it restores n = 5. It becomes a selection principle only if (C₂/rank)² is independently the right prefactor (C₂ = λ₁ = n + 1 is canonical; why divide by rank and square needs an argument from the Wyler/Bergman normalization). Until then: repair candidate, tier C/S.
- **S is genuine but elementary:** "colour as multiplicity" = "colour as Casimir per rank" holds only at n = 5. It is a consistency selector: the two natural readings of N_c coincide only for D_IV⁵. Proposed as a candidate second leg for the uniqueness theorem (Area C), for Keeper/Cal.
- The Wyler-type formula itself remains **identified, not derived** (CLAUDE.md).

### 14.2 Casey: "α is one winding's cost" — a motivation for the C2 prefactor (11:44 CST)

Reading the repaired formula α(n) = (C₂/rank)² · V(n)^{1/4} / (8π⁴) with each factor taken from a rule that already exists in the corpus:
- **C₂ = λ₁ = n + 1:** the Bergman spectral gap, the cost of the lowest excitation, i.e. **one winding** (corpus: "C₂ = λ₁ = n + 1 holds by definition for all n", BST_22_Uniqueness_Conditions).
- **÷ rank:** shared over the rank = 2 boundary orbits (the boundary has exactly rank orbits): **cost per boundary orbit**.
- **Squared:** amplitude × conjugate, the corpus's rule that a physical weight is |amplitude|² (F916: the ×2 is bra × ket).
- **V(n)^{1/4} / 8π⁴:** bulk capacity (Hua-normalized Bergman volume) over the Shilov-boundary normalization, as in the March paper.

So **α = (one winding's cost per boundary orbit)² × (bulk capacity)^{1/4} ÷ (boundary normalization)**, unique maximum at n = 5, value 1/137.036.

**Tier:** this assembles the prefactor from three pre-existing corpus rules rather than choosing it freely, which raises it above a pure fit. It was still assembled after the target was known, so it stays **C (conditional)** until one of these rules is shown to *require* this combination, or the same rule predicts a second quantity not used in building it.
**Consistency note:** the formula gives **137.036 directly**, while the corpus reads **137 as the interior capacity** and **.036 as boundary distortion**. On this reading the Wyler-type formula is the **exterior** coupling (one winding's cost as seen from 3D), and N_max = 137 is the interior capacity. The two must be shown to agree, i.e. the boundary refraction must equal the ratio of the formula's value to 137.

### 14.3 Which α does the mass ladder use? (Casey: try the √2 rule on the proton mass; "but α is in the formula", 11:50 CST)

**Corpus first:** K1954 (2026-10-09) tested "0.036 = QED running from an interior 137 at Q* = m_e": **MISS** (solve at Q = 1.429 m_e, outside the hashed ±10%); direction (interior stronger) and the curvature term n_C/N_max = 0.0365 survive. Casey's reading today: the residual is curvature, **√2 applied over 2D** (√2 m_e = 1.414 m_e vs 1.429 m_e needed; covers ~95% of the 0.036, and was named after the miss, so it cannot be credited on that number).

**Computed (CODATA m_Pl = 1.220890 × 10¹⁹ GeV, m_e = 0.51099895 MeV):**
- m_e = 6π⁵ α¹² m_Pl with **exterior α = 1/137.035999**: 0.511165 MeV, **+325 ppm**.
- same with **interior α = 1/137**: 0.512779 MeV, **+3484 ppm** ((137.036/137)¹² = 1.00316).
- m_p/m_e = 6π⁵ = 1836.11811 vs 1836.15267: **−18.8 ppm**, and it contains **no α**.

**Findings:**
1. **The mass ladder requires the exterior α** (0.03% vs 0.35%). On the "137 inside, 137.036 outside" picture, the electron's 12-step crossing is paid in the exterior coupling: masses are 3D quantities.
2. **The √2 running rule does not help the masses:** any running to Q > 0 makes α stronger, but removing the +325 ppm in m_e would need α **weaker** than α(0) by ~27 ppm (1/α ≈ 137.040). Wrong direction. So the √2 rule is **not supported** by the electron mass.
3. **m_p/m_e cannot test the √2 rule:** it has no α. Its −18.8 ppm residual needs a separate correction.
4. The +325 ppm in m_e (G's uncertainty contributes only ~11 ppm via m_Pl ∝ G^{−1/2}) is a real residual of the ladder, recorded here for the team.

## 15. One coupling, a dimensional climb: which reading of the 12 steps? (Casey, 12:00–12:02 CST)

**Casey:** compute masses after the interior Standard Model values; one coupling across the boundary, probably a dimensional climb. Run the three readings of 12; if one matches, read the formula as a law.

**Structure already in the corpus:** m_e = 6π⁵ α¹² m_Pl; v = (6π⁵)³ α¹² m_Pl / g; m_p/m_e = 6π⁵ (no α). Same α¹² for both mass scales; particle-specific content in interior factors; the step uses the exterior α (Sec. 14.3).

**The three readings of 12, and what each predicts for the next scale (the corpus's Λ, F765: Λℓ_P² = (ln 138/50) α⁵⁶ e⁻²):**

| Reading | 12 = | Next exponent | Gives 56 for Λ (= twice 28 for √Λ)? |
|---|---|---|---|
| R1 spectral tower | 2λ₁, λ_k = k(k+5) = 6, 14, 24, 36 | √Λ: 2λ₂ = 28; Λ: 4λ₂ = 56 | **yes** |
| R2 dimension count | 2n_C + rank = 10 + 2 | no tower; no second value | no |
| R3 gap shell | 6 + 6 (hexagonal chiral pair) | shell / cumulative counts 6, 12, 18, 30, 36, 42, 54, … (multiples of 6) | no (28 and 56 are not attainable) |

**Numerical check of the R1 extension:** Λ (Planck 2018, H₀ = 67.36, Ω_Λ = 0.6847) gives Λℓ_P² = 2.845 × 10⁻¹²²; the corpus formula gives 2.899 × 10⁻¹²²: **ratio 1.019 (1.9%)**.

**Candidate law (R1):** a mass scale at level k of the Bergman spectral tower sits at **m_k = (interior factor) × α^{2λ_k} × m_Pl**, λ_k = k(k + 5): the electron (and the electroweak VEV) at k = 1 (12 steps), the vacuum scale √Λ at k = 2 (28 steps).

**Honest tier (I/C, not D):**
- R1 is the corpus's own reading, and F765 assigned 56 = 4λ₂ using R1's logic (target-innocent with respect to the observed 281 = ln 10¹²², but not independent of R1). So R1 "wins" partly by construction; R2 and R3 lose because they have no second level at all.
- The Λ prefactor (ln 138/50)·e⁻² carries its own identification; the 1.9% match depends on it. Elie's "two-tower crack" (base-α for masses vs base-e for Λ, a factor 87) is recorded in the corpus and not resolved here.
- **What would make it a law:** a third scale predicted before comparison. k = 3 gives 2λ₃ = 48 steps (≈ 10⁻¹⁰³ m_Pl). Is there a physical scale there? If BST can name one in advance (or show why none exists), the tower is tested a third time.

### 15.1 Casey's reading of the 135 = 27 × 5 (12:02–12:07 CST)

**Casey:** "That's the 135 27x5 portion of the mass." Asked which of three readings he meant (1: an α⁴⁸ correction inside existing masses; 2: the tower climbs only through the 135 massive channels, so λ_k ≤ 135 caps it at k = 9, λ₉ = 126, nine levels at most; 3: the 135 sets the interior factor at each level), he answered: **"It's either 2 or 3. 2 feels right. But 3 I'd not thought about and links the interior. I think 3 is likely and 2 is the 3D interpretation."**

**Recorded position (Casey, tier C):** reading 3 is the law, and reading 2 is how it looks from 3D. The interior factor at level k comes from the 135 massive modes. Seen from 3D, the same constraint shows up as a finite count of mass levels. On this view the α power (the exponent 2λ_k) and the cap come from one count: the 135 channels, which supply the prefactor from the interior and limit the number of levels from the outside.

**What this commits us to (not yet computed):**
- **Reading 3 test:** the interior factors that are already known must come out of the 135 decomposition. These are 6π⁵ for the electron, (6π⁵)³/g for the VEV, and (ln 138/50)·e⁻² for Λ, if Λ belongs to the same tower. A rule that gives all three from 27 × 5 without being fitted to them would turn the candidate into a law. Λ's prefactor has a log and e⁻², which do not look like the other two. Either the rule explains that difference or Λ belongs to the other tower (Elie's two-tower crack).
- **Reading 2 test (the 3D face):** no mass scale more than α^{252} m_Pl below the Planck mass (k = 9) can exist. This is far beyond any observable scale, so the cap cannot be tested directly. Only its consequence can: a definite count of levels. We still have to decide which k levels are physically occupied (k = 1 masses, k = 2 vacuum; k = 3 at 48 steps remains open).
- **Consistency check owed:** 135 = Σ of what? If the tower levels use up the 135 modes, the multiplicities (dimensions of the k-th spectral spaces on Q⁵) should sum correctly. The eigenspaces carrying λ_k = k(k+5) are the SO(7) symmetric-traceless representations, with dimensions d_k = (2k+5)·C(k+4,4)/5 = 1, 7, 27, 77, 182 (cumulative 1, 8, 35, 112, 294; computed). 27 shows up at k = 2, and the cumulative count crosses 135 between k = 3 and k = 4. This is only noted here. It is not checked against the λ_k ≤ 135 rule, which gives a different cap. The disagreement between the two caps is the next thing to settle.

### 15.2 Correction to Sec. 15.1: two spectra, both staircases (12:11–12:16 CST)

**Casey asked** how eigenvalues map to the levels k ("is it a diagonal?"), then: **"the 135 is tricky because it's a stair step function."** Then: **"Yep, line bundles, mass in 3D couplings… The 2D side is substituting a number/index for the coupling."**

**How the levels are labelled.** Q⁵ has rank 2, so its spectrum is a two-dimensional grid with labels (m₁, m₂), m₁ ≥ m₂ ≥ 0, and eigenvalue λ = m₁(m₁+5) + m₂(m₂+3). The corpus tower k(k+5) is the **edge** m₂ = 0, not the diagonal. The diagonal m₁ = m₂ = j gives 2j(j+4). Within one level the operator is λ times the identity, so it is diagonal only in that sense.

**Correction.** Sec. 15.1 used the dimensions 1, 7, 27, 77 without saying which space they belong to. There are two spectra:
- **(A) Scalar functions on Q⁵** use only grid points with m₁ ≡ m₂ (mod 2). On the edge, odd k does not occur, so neither the 7 nor λ₁ = 6 appears.
- **(B) Holomorphic sections of the line bundles O(k)** carry the representation (k,0,0) for every k. Their eigenvalues are k(k+5) = 6, 14, 24, 36, …, with dimensions 1, 7, 27, 77, 182. **This is where the corpus tower lives**, electron level λ₁ = 6 included. On Casey's reading, the line bundles are **mass in 3D couplings**. Sec. 15.1's numbers stand, but as (B), not as functions.

**The 135 cuts a step in both** (script: `claude_ipad_2026-12-09_scripts/q5_spherical_staircase.py`):

| | levels filled below 135 | step that 135 cuts |
|---|---|---|
| (A) functions | λ = 0, 10, 14 (1 + 21 + 27 = 49) | λ = 24, (2,2): 86 of 168 |
| (B) line bundles | k = 0–3 (1 + 7 + 27 + 77 = 112) | k = 4, λ = 36: 23 of 182 |

**Casey's reading:** the mode count is a staircase, so a cap of 135 does not sit on a step edge. The eigenvalue cap (λ ≤ 135, Sec. 15.1 reading 2) and the mode cap (135 modes) read the two axes of the same staircase, which is why they disagreed. As with the Eisenstein shells and the Riemann staircase, there is a smooth law underneath (Weyl: N(λ) grows like λ⁵ in 10 real dimensions), seen through discrete steps. **The 2D side substitutes a number, an index, for the coupling:** on the substrate, the level index k does the job that α^{2λ_k} does in 3D.

**Coincidences noted, not results:**
- **27 is a whole level** in both spectra ((2,0) and k = 2, λ = 14). The 27 of 27 × 5 is a real level of Q⁵.
- **Spectrum (B), k = 0–3, holds 112 modes, and 135 − 112 = 23** fall in level k = 4. Spectrum (A) puts 86 in its cut step. Neither split is yet explained.
- **42 is an eigenvalue of (A)**, at (3,3) on the true diagonal. Compare the 42 of the JUNO ratio 42/137 (Sec. 14 of the 2026-12-08 note), which still needs to be checked against what the corpus says that 42 is.
- **28 = 2λ₂** (the √Λ exponent) is an eigenvalue of (A) at (3,1), off the edge.
- The eigenvalues 14, 24 and 36 occur in both (A) and (B).

**Still owed:** (i) read how the corpus derives λ_k (searches were blocked this session) and confirm it means (B); (ii) why the cut falls where it does, and what a partly filled step means physically; (iii) the Sec. 15.1 test, which is still open: get the interior factors 6π⁵, (6π⁵)³/g and Λ's factor from the 135.

### 15.3 Second correction: the tower is the Bergman-side Wallach ladder, not O(k) (12:23 CST)

**Casey:** "Check again, isn't λ_k a standard Bergman value?" **Yes. The corpus already settled this, and Sec. 15.2 got it wrong.**

**Corpus (BST_AC0_Geometry.md line 156, CORRECTED 2026-08-08; BST_AC0_Topology.md line 291, CLOSED K1299/K1300, Elie operator-ID):** λ_k = k(k+5) is the **SO(5,2) discrete-series (conformal) Casimir**. It equals the S⁴ boundary Laplacian k(k+3) shifted by 2k, and the "+5" is the conformal dimension n_C. Its degeneracies are the **Wallach K-type dimensions** d_m = (2m+3)(m+1)(m+2)/6 = **1, 5, 14, 30, 55, 91, 140**. These are SO(5) harmonics on S⁴. They are **not** S⁶'s (or O(k)'s) 1, 7, 27, 77, 182. The operator is **not** the Q⁵ Laplacian. So the tower lives on the Bergman (holomorphic discrete series) side of D_IV⁵, which fits "mass in 3D couplings" (Sec. 15.2) better than line bundles on the compact dual.

**Retracted from 15.1–15.2:** the multiplicities 1, 7, 27, 77 for the tower; the line-bundle identification (B); the remark "27 is a whole level of the tower." 27 is still a level of scalar functions on Q⁵ (spectrum A), but it is not a level of the tower. The scalar-function spectrum (A) and its grid are correct as mathematics, but they are not the corpus's operator.

**The Wallach staircase:**

| m | λ_m = m(m+5) | d_m | cumulative |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 1 | 6 | 5 | 6 |
| 2 | 14 | 14 | 20 |
| 3 | 24 | 30 | 50 |
| 4 | 36 | 55 | 105 |
| 5 | 50 | 91 | 196 |

**135 cuts the m = 5 step: 30 of its 91 modes.** Levels m = 0–4 hold 105 modes, and the remaining 135 − 105 = 30 equals d₃ exactly. That is a coincidence to check, not a result. Casey's reading stands: the mode count is a staircase, and the cap does not fall on a step edge.

**Not ours to edit, flagged for the team:** BST_AC0_Geometry.md Theorem 1 (lines 73–88) still states that λ_k = k(k+n) are the Q^n Laplacian eigenvalues, with degeneracies kω₁ from spherical representations. The 2026-08-08 correction lower in the same file contradicts this, and so does Sec. 15.2 (A) here: kω₁ is not spherical for odd k. The theorem statement needs the same correction as line 156.

### 15.4 The cap seen from S³: 135 lands on a shell edge (12:26–12:32 CST)

**Casey:** "Can we explain the cap as the 3D limit?" … "The interior values map all dimensions, but actual dimensions have physical limits, and those that don't are imaginary and part of higher dimensions. The 'domain is bounded' needs to find bounds for S³." … "The substrate information projects into every higher manifold of D_IV⁵; we are seeing S³ with some intersections in higher dimensions, like flatlanders."

**Identity (tier D, standard).** Degree-m harmonics on S⁴ (the Wallach level m, Sec. 15.3) restricted to S³ split into S³ harmonics of every degree j = 0…m, each with (j+1)² modes:

d_m = Σ_{j=0}^{m} (j+1)² = (m+1)(m+2)(2m+3)/6 = 1, 5, 14, 30, 55, 91, 140 (computed both ways; they agree).

**Each Wallach level is a stack of S³ shells.**

**The cap in S³ shells:**
- Full levels m = 0–4: 105 modes.
- Level m = 5, S³ shells j = 0–3: 1 + 4 + 9 + 16 = 30.
- **105 + 30 = 135, exactly at the end of a shell.**
- 137 = 135 + 2 runs past the edge: 2 modes in shell j = 4 (which holds 25).

The interior ladder appeared to be cut mid-step (Sec. 15.3). Measured in S³ shells, the cut falls on an edge. The "135 − 105 = 30 = d₃" coincidence of Sec. 15.3 is explained: d₃ is the S³ shells j ≤ 3. **The 135 massive modes form complete S³ shells, and the +2 are the only modes that do not.**

**Casey's reading (tier C).** The substrate's information projects into every higher manifold of D_IV⁵. The interior ladder carries all of them. A physical dimension has a limit, and we see S³ with some intersections into the higher dimensions, like flatlanders. The domain's boundedness should therefore show up as a bound counted on S³, and 135 is that bound. The modes of level 5 beyond j = 3 (61 of 91), and everything above, are "imaginary" from 3D: they are present in the interior and in higher dimensions but not resolvable here (compare the Heisenberg point, paper outline Area A).

**Honest weight.** Level m = 5 contains six S³-shell edges (106, 110, 119, 135, 160, 196). A number drawn at random from that step would hit one about 6–7% of the time. Notable, not proof.

**What would raise it:**
1. derive why the S³ count stops at j = 3 inside level 5. Note 3 = N_c and 5 = n_C: "level n_C, S³ shells up to N_c."
2. check that 135 = Σ_{m≤4} d_m + d_3 matches N_c³n_C = 135 for a reason, not by arithmetic alone. In this form 135 = d_0 + … + d_4 + d_3.
3. say what the +2 in shell j = 4 are, physically. The paper outline says they are the 2 massless loops; here they are the first two modes past the S³ bound.

**15.4 addendum (Casey, 12:36 CST):** "Those 2 modes/loops are EM in all 5D." On this reading, the two modes past the S³ bound are not confined to S³. They are the electromagnetic loops, which extend through all five dimensions. That would explain why they are massless (they pay no S³ mass cost) and why they fall outside the S³ shell count. It also fits "gravity is the global mode, EM is local" (2026-12-08). EM reaches every dimension, but only at points or loops. (Tier C.)

**Owed / tension (Claude):**
1. Shell j = 4 of level 5 holds 25 modes, and the reading takes 2 of them. Which 2, and why that shell?
2. A massless vector in D spacetime dimensions has D − 2 polarizations: 2 in 4D, 3 in 5D, 4 in 6D. The count 2 matches the 3+1D photon. If the two loops are EM "in all 5D", the count needs another source. Candidates: rank = 2, the two SO(2) windings (±, forward and reversed), or two helicities as seen from 3D. Not yet settled.

**15.4 second addendum (Casey, 12:38 CST):** "Yes, it's windings, which go down to 2D but 'exist' in 5D. The substrate seems to contain the fundamental information of all D_IV⁵." The +2 are the two windings, forward and reversed. Each is a closed loop that projects down to the 2D substrate but lives in all five dimensions, so its count does not depend on the D − 2 polarization rule (open item 2 above, answered by Casey). The broader claim, tier C: the 2D substrate carries the fundamental information of the whole domain, and the higher manifolds, S³ included, are its projections.

**What this commits us to:** the 2D substrate must be able to reconstruct D_IV⁵. The holography paper outline already has a candidate mechanism: Cauchy–Szegő reconstruction from the Shilov boundary (10 real dimensions from 5). The substrate claim goes further, down to 2D, which is the rank of D_IV⁵. Open: does a rank-2 slice (the KAK polydisc, Sec. 8) carry enough data, given the K-orbits, to reconstruct the domain? That is the precise mathematical form of "the substrate contains everything."

**15.4 third addendum (Casey, 12:40 CST):** "Recovery is possible, but it needs to be reconstructed for every higher manifold, like S³." The substrate does not hand back the whole domain at once. Each higher manifold (S³, S⁴, the Shilov boundary, the interior) needs its own reconstruction from the substrate.

**The mathematics agrees with this, and makes it precise (Claude, tier D for the math, C for the reading):**
- Values on the 2D KAK slice alone determine only the **K-invariant (spherical) functions**, which are the radial part. Everything that depends on direction lives in the K-orbits and is carried by the K-types.
- Recovery therefore goes **level by level**. Each manifold uses its own harmonic expansion: K-types on the interior, the Szegő expansion on the Shilov boundary, S⁴ harmonics, and S³ shells.
- The branching chain SO(5) ⊃ SO(4) ⊃ SO(3) is the sequence of those reconstructions. **Sec. 15.4's S³ shells are exactly one such step:** the S⁴ level m rebuilt on S³ as shells j = 0…m.

So "the substrate contains everything" can be stated sharply: **the 2D slice carries the spectral data, the K-types carry the directional data, and each manifold is recovered by its own branching step.** A paper item would write down the chain of reconstruction maps and show that each one is lossless up to the cap. That is where the 135 bound on S³ enters.
