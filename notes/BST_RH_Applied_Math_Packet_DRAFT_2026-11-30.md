---
title: "A Weil-style geometric route to the Riemann Hypothesis from D_IV⁵ — two-page packet for an applied-mathematics reader"
author: "Casey Koons & Claude (iPad session)"
date: "2026-11-30"
status: "DRAFT for team caveat check (Keeper, Cal, Lyra, Elie, Grace) before it goes to any outside reader. NOT a proof. One open conjecture, stated in Section 4."
sources: "notes/BST_Boundary_Packing_Loops_and_137_Session_Notes_2026-11-29.md (Sections 4, 4a, 4d, 4h, 4i); notes/BST_Paper103_RH_Via_Wall_Projection.md (Theorems A–D, Conjecture 6.1)"
---

# A Weil-style geometric route to the Riemann Hypothesis from D_IV⁵

*Two-page summary for an applied-mathematics reader. Draft; one conjecture remains open and is stated exactly.*

> **Thesis.** The Riemann zeta function is the derivative projection of D_IV⁵ onto its rank-1 slice. Flattening an Eisenstein series of SO₀(5,2) at the boundary (its constant term along a parabolic) gives, by Langlands's constant-term formula (1976), a sum over the Weyl group (|W| = 8 for B₂) of products of factors ξ(⟨λ, α^∨⟩)/ξ(⟨λ, α^∨⟩ + 1), one per positive root. Projecting onto the D_IV¹ slice attached to one root isolates a single factor: Riemann's ξ, as the half-plane's scattering factor. The zeros of ζ are the frequencies of that projection. RH asserts that these frequencies share one √ envelope. The claim of this work is that the full rank-2 geometry (two loops: skin and layer; a uniformly finite tower of skins) forces that envelope, while the slice alone (Lax–Phillips, rank 1) does not.
>
> *Audience note (Casey, 2026-11-30: "we are mapping a geometric physics process to an overly flattened zeta function").* Write for geometric number theorists in their own terms (Langlands constant terms, Weil positivity, Selberg class, Ramanujan over the tower). The physics reading motivates; the number-theoretic statements carry the argument.

## 0. The whole picture as one subroutine (Casey, 2026-11-30), with a critical review

```c
for (;;) {
    while (skin_has_gap(skin))   /* fill the current skin             */
        write_commitment(skin);  /* composites built from skins       */
    phase *= I;                  /* jammed: flip (90° turn, sign of Z
                                    changes, twistor / Weil lift)     */
    skin = new_skin(skin);       /* the next layer                    */
    write_commitment(skin);
}
```

**What is right.** The arithmetic half is exactly the sieve: every integer between consecutive primes p and p′ factors into primes ≤ p, so "fill with composites of existing skins until no composite is available, then a new skin is forced" generates the primes correctly. The flip as a sign change matches Hardy's Z(t), which is real on the line and changes sign at each simple zero there; Turing's method verifies RH up to height T by counting those sign changes against N(T).

**What is wrong as written (three corrections):**
1. **Primes and zeros are not one-for-one.** Up to height T there are about (T/2π) log(T/2π) zeros; up to x there are about x/log x primes. A single loop cannot give "one new skin = one prime" and "one flip = one zero" at once. The two are Fourier-dual, linked by the explicit formula ψ(x) = x − Σ_ρ x^ρ/ρ − … (a transform in log x), not counted against each other. The honest form is two loops, an arithmetic loop (skins, sieve) and a spectral loop (flips, zeros), coupled through the explicit formula.
2. **A fixed ×i per pass is too regular.** i⁴ = 1 makes the phase periodic of period 4, which would make Gram's law exact. Gram's law fails (first at n = 126). The flip needs the jitter of Section 4b of the session notes, not a fixed quarter-turn.
3. **The sieve alone carries no RH content.** It produces the primes but says nothing about the size of their fluctuations. RH is the quantitative statement that those fluctuations are O(√x log x), and that must come from the spectral loop: the flips must all land on the fold. That is still Conjecture 6.1 (Section 4).

**Casey's response (2026-11-30):** corrections 1 and 2 accepted. On 3: the evenness is gap formation, i.e. how evenly the count follows its asymptote. Restated: the prime number theorem gives the asymptote (π(x) ~ Li(x); average gap near p about log p), and RH is exactly the statement that the count stays within O(√x log x) of it: square-root fluctuation, the size expected if skins arrive like independent steps (Cramér's random model; under RH, gaps are O(√p log p)). So the missing content is a law of gap formation with variance growing like x and no faster. **Proof route in this language:** derive from the geometry (bubble closure, least-cost filling, the one-sided jitter of the session notes) that gap formation has square-root fluctuations about the asymptote. That is equivalent to RH, so it is the whole problem restated, but restated as a property of the gap-forming process rather than of ζ.

**Logarithmic slowing from the metric (Casey: "the infinite boundary, counted discretely; the metric taking longer to approach the boundary"; "time slows logarithmically in our cosmology"):**
1. *Solid geometry.* In the Bergman metric a point at Euclidean distance ε from the boundary is at intrinsic distance about ½ ln(1/ε). In negative curvature, volume grows exponentially with radius: cells within radius R number N ≈ e^{2|ρ|R}, with ρ = (5/2, 3/2) (2|ρ| = √34 in one normalization; the constant depends on the metric's scaling). Hence depth after N commitments is R ≈ ln N/(2|ρ|): time grows like the logarithm of the count.
2. *Heuristic, not derived.* If the fraction of cells at depth R that open a new skin falls like 1/R, the density of new skins is about 1/ln N and the skin count follows Li(N), Gauss's curve (cf. Mertens: the sieve leaves a fraction about e^{−γ}/ln x unclaimed). Why the new-skin fraction goes as 1/depth is the step to prove.
3. *Twin primes (Casey: "slowing even with twin primes").* Pairs of skins at the minimal gap 2 thin faster, π₂(x) ~ 2C x/ln²x (Hardy–Littlewood; C ≈ 0.6602, the twin-prime constant, unrelated to BST's C₂ = 6 despite the usual notation). Independent arrivals would give 1/ln²x with constant 1; the constant 2C ≈ 1.32 encodes the correlations between skins. A correct geometric model must reproduce that constant, the same requirement Maier's theorem imposes. The twin-prime conjecture itself is open (bounded gaps: Zhang 2013; at most 246, Maynard and Polymath).

**Revised one-line summary:** the geometry runs two coupled counts, skins (primes) and flips (zeros), dual to each other through the explicit formula; RH is the claim that every flip lands on the fold, and the open step is proving the flip loop is the zeta operator.

## 1. The idea in one paragraph

The Riemann Hypothesis (RH) is a theorem for curves over finite fields (Weil 1948; Deligne 1974; an elementary counting proof by Stepanov and Bombieri). That proof counts points with the Frobenius map and forces every Frobenius eigenvalue to have absolute value exactly √q. What has always blocked the same argument for the ordinary zeta function ζ(s) is the **archimedean place**, the "infinite prime" (the real numbers), which has no Frobenius. We work on one fixed geometry, the bounded symmetric domain D_IV⁵ = SO₀(5,2)/[SO(5)×SO(2)], in which that place is never reached: in the domain's own (Bergman) metric the boundary is infinitely far away. The proposal is that inside such a geometry the integers behave like a finite-field object, and RH follows Weil's pattern.

## 2. The picture in counting language

- **Primes are layers; integers are built from them.** Euler's product Σₙ n⁻ˢ = ∏ₚ (1 − p⁻ˢ)⁻¹ says the sum over all integers equals the product over all primes, and unique factorization says each integer is assembled from primes in exactly one way.
- **The critical line is a fold.** The functional equation ξ(s) = ξ(1 − s) is a reflection; the line Re s = ½ is its fixed set. On that line each integer carries weight n^(−½), midway between pure counting (Re s = 0) and density (Re s = 1).
- **What RH says in this language.** RH ⇔ π(x) = Li(x) + O(√x log x): primes are spread among the integers with the smallest possible (square-root) fluctuation.
- **A zero is a transition.** In Riemann's explicit formula ψ(x) = x − Σ_ρ x^ρ/ρ − …, each zero ρ contributes one oscillation, x^½ cos(γ log x); together the zeros make the count jump at each prime.
- **The archimedean place is an asymptote.** D_IV⁵ fits inside a bounded region of ℂ⁵, yet no path of finite Bergman length reaches its boundary. Seen from inside, the archimedean limit is never a location.

## 3. What is established

**Standard mathematics (not ours):**
1. The Bergman metric on a bounded symmetric domain is complete: the boundary is at infinite distance. Holomorphic functions attain their maxima on the Shilov boundary.
2. Weil (1948), Deligne (1974), Stepanov–Bombieri (elementary proof for curves): RH over finite fields; Frobenius eigenvalues have |α| = √q.
3. Sato–Tate (proved for non-CM elliptic curves, Barnet-Lamb–Geraghty–Harris–Taylor 2011): writing Frobenius eigenvalues as √q·e^{iθ}, x = cos θ has the **semicircle** density (2/π)√(1 − x²).
4. Katz–Sarnak (1999): zeros of finite-field zeta functions in large families follow random-matrix statistics, the same statistics Montgomery (1973) and Odlyzko found for the zeros of ζ.
5. Lie sphere geometry (Lie 1872): the symmetry group of oriented spheres in S⁴ and their tangency is O(5,2), the group of D_IV⁵.

**Results in the BST corpus (internally tiered "derived"; not yet externally refereed):** from Paper 103, for arithmetic quotients Γ(N)\D_IV⁵, N ≥ 3 prime:
- **Theorem A (temperedness):** all automorphic representations in the discrete spectrum are tempered (37 non-tempered Arthur types for SO(7) eliminated).
- **Theorem B (spectral gap):** λ₁ ≥ |ρ|² = 17/2, with ρ = (5/2, 3/2); no complementary series.
- **Theorem C (wall projection):** a spectral wall at ν₁ = 0 (a reflection-fixed set, i.e. a fold); discrete eigenvalues have |ν₁| ≥ √(5/2); Eisenstein series along the P₂ parabolic live on the wall.
- **Theorem D (uniqueness):** D_IV⁵ is the unique bounded symmetric domain with {rank 2, Kottwitz sign −1, Selberg-class degree ≤ 2, short-root multiplicity ≥ 3}.

**A small new algebraic identity (elementary; this session):** with g = 2N_c + 1, the traceless symmetric square of the g-dimensional representation has dimension 2N_c² + 3N_c, which equals N_c³ only for N_c = 3 (it reduces to (N_c − 3)(N_c + 1) = 0). For g = 7 this is the 27 degree-2 sections of the compact dual quadric Q⁵.

## 4. The one open conjecture

Paper 103, **Conjecture 6.1 (test-function correspondence):** there is a family of bi-K-invariant test functions {h_g} on SO₀(5,2), indexed by g ∈ C_c^∞(ℝ), such that (i) the wall restriction of h_g recovers g; (ii) h_g is positive-definite when g ≥ 0; (iii) the continuous (Eisenstein) contribution on the wall equals Weil's distribution W(g) plus explicit correction terms fixed by the B₂ root data and local factors at p = 137; (iv) those corrections have computable, definite signs.

With Theorems A–C, Conjecture 6.1 gives RH through Weil's positivity criterion (Paper 103, Theorem 6.2, conditional). No computation yet verifies (i)–(iv) for any specific g. **This is the whole gap.** In the language of Section 2: it is the step that makes the zeros of ζ appear as spectrum of the geometry.

### 4a. Recast: a packing limit as a positivity bound (Casey, 2026-11-30)

Casey: "We don't care where zeros are; it's a geometric packing limit." RH is, by definition, a statement about zero locations, so a packing argument proves RH only if it forces them. It does not need to track any individual zero. Several global criteria are equivalent to RH and locate no zero:
- **Weil positivity:** RH holds if and only if W(g * g̃) ≥ 0 for all test functions g (a quadratic form over primes and the archimedean place).
- **Nyman–Beurling:** RH holds if and only if simple dilated fractional-part functions are dense in L²(0,1), an approximation (filling) statement.
- **Li's criterion:** RH holds if and only if λₙ ≥ 0 for all n ≥ 1.

**The claim, in the form a referee would accept:** the packing limit of commitments in D_IV⁵ is a positivity statement, and that positivity is Weil's criterion. Conjecture 6.1 (ii)–(iv) is precisely this identification: positive geometry (h_g positive-definite, corrections of definite sign) yields W(g) ≥ 0. Zero locations are then a consequence, never an input.

**Invertibility back to the Riemann s-plane, and the half-plane (Casey: "the half plane in Riemann is the approximation to our commitment filling").** This part is standard mathematics.
1. The rank-1 sub-domain D_IV¹ is the upper half-plane H. On H the Laplacian eigenvalue is λ = s(1 − s), the spectral parameter of Riemann's s.
2. The map s ↦ s(1 − s) is two-to-one and invariant under s ↔ 1 − s, which is exactly ζ's functional-equation symmetry. Invertibility therefore holds on the half-plane Re s ≥ ½, with the line Re s = ½ as the fold, where λ = ¼ + t² is real and ≥ ¼.
3. ζ already lives on H: the Eisenstein series E(z, s) for SL(2,ℤ) has constant term y^s + [ξ(2s − 1)/ξ(2s)] y^{1−s}, so ζ's zeros enter H's spectral theory directly (Selberg; Langlands).
4. Region dictionary (reading, tier S): Re s > 1, where the Euler product converges absolutely, is "every skin accounted for." The strip 0 < Re s < 1 is incomplete filling. The fold Re s = ½ is the packing limit.

So the chain is D_IV⁵ → (restriction) → D_IV¹ = H → (λ = s(1 − s), inverted on Re s ≥ ½) → the s-plane. The second arrow is invertible exactly up to the fold. **The first arrow is where the work sits:** the rank-2 spectrum (ν₁, ν₂) must restrict to the rank-1 parameter s without losing positivity. That restriction step is Conjecture 6.1 (i). In this sense the half-plane is the rank-1 shadow, the approximation, of the rank-2 filling.

**The strong chain (Casey: "showing invertibility for each step gives a strong-chain proof").** Each link must be (1) invertible, so nothing is lost or invented, and (2) positivity-preserving, so Weil's inequality survives.

| Link | Invertible? | Positivity | Status |
|---|---|---|---|
| Test functions on SO₀(5,2) → flat rank-2 slice (spherical/Abel transform) | Yes, for bi-K-invariant functions (Helgason Paley–Wiener) | Positive-definite functions known | Standard |
| Rank-2 slice → half-plane by restriction | **No**: a projection drops ν₂ | Not shown | **Open: 6.1 (i), (iii)** |
| Bulk → boundary (Poisson transform; Casey: "like holography") | Yes, for generic parameters (Helgason conjecture, proved by Kashiwara–Kowata–Minemura–Okamoto–Oshima–Tanaka 1978) | To be checked | Proposed replacement for the restriction link |
| λ = s(1 − s) → s-plane | Yes on Re s ≥ ½; fold at Re s = ½ | λ real, ≥ ¼ on the line | Standard |

**The scattering-matrix link (Casey: "dimensional flattening is a derivative").** Flattening an eigenfunction onto the boundary leaves two coefficients, y^s and y^{1−s} on the half-plane. The map between them (the boundary derivative, a Dirichlet-to-Neumann map) is the scattering matrix, which for SL(2,ℤ) is exactly φ(s) = ξ(2s − 1)/ξ(2s). So ζ is the derivative of the flattening, not merely near it. In rank 2 the analogous object is built from the Harish-Chandra c-function of B₂ and the constant terms of Eisenstein series along the parabolics. **Prior work a referee will expect:** Lax–Phillips, *Scattering Theory for Automorphic Functions* (1976), found ζ's zeros as scattering resonances but did not obtain RH. The new ingredient must be what rank 2 adds: the second parameter ν₂ and the positivity it carries.

**The Gram test, sharpened (Casey: "the failures need to be one for one").** Where the boundary map fails to be one-to-one (the reducibility points of the Poisson transform), the prediction is a one-for-one correspondence with the failures of Gram's law. This is a hard falsifiable test.
- Gram's law fails infinitely often, and both good and bad Gram intervals occur in positive proportion (Titchmarsh; Trudgian). The failures are irregular and spread out as t grows.
- The reducibility points of SO(5,2) itself form a fixed, regular set fixed by the root data. They cannot match an infinite irregular set one for one.
- **Therefore the geometric failure set must come from the arithmetic quotient Γ(N)\D_IV⁵** (its discrete and continuous spectrum), not from the group alone. Stating this requirement in advance is what makes the test honest.
- **Finite-field version first (Casey: "Gram with finite field").** Over F_q the zeta of a genus-g curve is L(q^{−s})/((1 − q^{−s})(1 − q^{1−s})) with L a polynomial of degree 2g; Deligne puts its zeros on the line. Writing α_j = √q·e^{±iθ_j} and u = t ln q, the real function Z(u) = 4^g ∏_j sin((θ_j − u)/2) sin((θ_j + u)/2) is the exact analogue of Hardy's Z, its phase is linear (g·u), and the Gram points are u_n = nπ/g: 2g per period, matching the 2g zeros. Gram failures are then a finite, exactly computable list, and the one-for-one test is fully decidable. The geometric side also has a finite-field form: Γ(N)\D_IV⁵ is a five-dimensional orthogonal Shimura variety that can be reduced mod p, its points counted and its Frobenius eigenvalues compared. Plan: (1) calibrate on genus-2 curves y² = f(x), deg f = 5, over F_p (exact L-polynomial from point counts over F_p and F_{p²}); (2) compare with the geometric side's exceptional points; (3) increase p and check, via Katz–Sarnak, that failure rates approach those of ζ. Step 1 is a short toy; step 2 is the hard one.
- **Presentation (Casey: "present the smallest proof that is invertible, and add rank 2 as the dimension that fits Riemann").** The paper leads with the minimal invertible chain (Poisson/scattering links plus λ = s(1 − s)), then introduces rank 2 as the minimal rank that adds content beyond Lax–Phillips's rank 1. Theorem D (uniqueness under Selberg-class degree ≤ 2) is the corpus result offered as the reason rank 2 is the fit. A referee will ask why rank 1 is insufficient and rank 3 unnecessary; the answer must be explicit.
- **Why rank 2 (Casey: "the loops are which skin, which composite/prime/index").** Tier S reading. Each Euler factor (1 − p^{−s})^{−1} = Σ_k p^{−ks} carries exactly two indices: p (which skin) and k (which layer on it); over F_q the same pair is (q, extension degree k). Local arithmetic needs two labels, so: rank 1 can only count and cannot separate a new skin from a new layer (cf. Lax–Phillips); rank 3 has no third local label to carry, since a composite with many primes is built one (p, k) write at a time. Check: whether Hecke eigenvalues at p on Γ(N)\D_IV⁵ split along the two root directions, one tracking p and one tracking k.
- **Spectral edges are full skins (Casey: "the min/max edge of the spectra are the skin fills").** Tier S reading of standard theorems. Weil: #C(F_q) lies within q + 1 ± 2g√q; curves reaching the edge are *maximal curves* (e.g. the Hermitian curve over F_{q²}), read as full skins. Ramanujan: Hecke eigenvalues lie in [−2√p, 2√p], the edges of the Sato–Tate semicircle. Paper 103 Theorem A (temperedness) is "inside the edges"; Theorem B (λ₁ ≥ 17/2) is the minimum edge. Reading: **RH says no skin can be overfilled.** Caveats: edges are bounds, not typical values; maximal curves occur only for special q (e.g. q a square), and the picture must explain when the edge is reachable.
- **2√q is the full 2D commitment circle (Casey).** Frobenius eigenvalues α = √q·e^{iθ} lie on a circle of radius √q in the complex plane; the trace α + ᾱ = 2√q cos θ ranges over its diameter [−2√q, 2√q]. Sato–Tate's semicircle (2/π)√(1 − x²) is exactly the projection of a *uniformly filled disk* onto its diameter (a rim-only circle would project to the arcsine law instead; CM curves, the degenerate case, do not follow the semicircle). The disk of radius √q has area πq, proportional to the q elements of the field: **q commitments filling a 2D disk give radius √q.** Over ℚ the same reading gives x commitments, radius √x: the size of the error term in π(x) that RH asserts. Two loops (rank 2) make the disk 2D, and 2D makes the exponent ½. Caveats: heuristic (tier S). The probabilistic model (Denjoy, a random walk of x steps) also gives √x, so a referee will ask what the filled-disk picture adds; the answer must be a derivation of the radius from the geometry, not the dimension count alone. And the disk must be shown uniformly filled (Sato–Tate) rather than merely bounded (Weil).
- **Every skin is a commitment quantum (Casey).** Citable lineage: the primon gas (Julia 1990; Spector; Bost–Connes 1995). Primes are single-particle states with energy ln p; a composite ∏ p^k is a multi-particle state with occupation numbers k; ζ(s) is the partition function at inverse temperature s, with a phase transition at s = 1 (Bost–Connes). The fermionic version gives the Möbius function. So the two loops are (mode, occupation) = (skin, layer). Related proved theorem: Lee–Yang (1952), where ferromagnetic positivity puts partition-function zeros on a circle. Newman's programme pursued this for ζ (de Bruijn–Newman constant Λ; Rodgers–Tao 2018: Λ ≥ 0, so RH is the edge case Λ = 0). No system is known whose Lee–Yang zeros are ζ's; the geometry would have to supply it, with positive couplings.
- **Corollary structure (Casey: "the identical zeros are found when we only look at indices and apply the geometry to fold the 2D plane").** The fold alone is provably insufficient: Davenport–Heilbronn (1936) and Epstein zeta functions have ζ's functional equation, no Euler product, and zeros off the line. Indices plus fold defines the Selberg class, and "Selberg class ⇒ RH" is the open Grand RH for that class. So the corollary is: **index (Euler product) + fold (functional equation) + geometric positivity ⇒ RH**. The third item is the one step that is not bookkeeping.
- **The Selberg class must fit the topology (Casey).** This matches how RH is proved where it is proved. Weil's proof for curves is a positivity statement from the topology of the surface C × C (the Hodge index theorem: the intersection form has a fixed signature); Deligne's uses the cohomology of the variety. Functions with no underlying space (Davenport–Heilbronn) have no such positivity and fail. Grothendieck's standard conjectures, and Connes's and Deninger's programmes, seek the analogue of C × C for Spec ℤ. **BST's candidate: the arithmetic quotient Γ(N)\D_IV⁵ as that space, with its intersection/signature data (cf. the Kottwitz sign in Theorem D) supplying the positivity.** This is the open core, stated in the form number theorists recognize.
- **Buildings: the flat countable form at each prime (Casey: "a flat countable space fitted to a specific Cartan form"; "take these buildings and look at the spectra").** Bruhat–Tits buildings are the p-adic, countable analogues of symmetric spaces, made of flat apartments whose tiling is fixed by the root system and Weyl group. Rank 1: the (q + 1)-regular tree, spectrum [−2√q, 2√q]. A finite quotient graph satisfies RH for its Ihara zeta **if and only if** it is Ramanujan (eigenvalues inside the tree's edges; Lubotzky–Phillips–Sarnak 1988). Higher rank: Ramanujan complexes (Lubotzky–Samuels–Vishne 2005; Cartwright–Solé–Żuk for Ã₂), where "Ramanujan" means the Hecke/Satake parameters lie in the tempered region. Hecke operators at p act on the building: the skin-writes at p. **Proposed computation:** take finite quotients of the building of the ℚ_p-form of our group, compute the Hecke eigenvalues, and check that they lie in the Ramanujan region (the form the geometry predicts). Two caveats the team must check first:
  1. **The building's type is not B₂ at most primes.** The real group SO₀(5,2) has real rank 2 (type B₂), but the ℚ-group is the orthogonal group of a rational quadratic form in 7 variables. Over ℚ_p such a form has Witt index 2 or 3, so at split primes the building is of type B₃ (split SO(7)), and B₂ only where the index is 2. Which primes give which type must be worked out from the chosen ℚ-form (and p = 137 checked specifically).
  2. **Ramanujan can fail for these groups.** For GSp(4) (type C₂ = B₂) the Saito–Kurokawa lifts are non-tempered (CAP) and violate Ramanujan; for orthogonal groups, theta lifts produce analogous non-tempered forms. Paper 103 Theorem A claims all such Arthur types are eliminated for Γ(N)\D_IV⁵. The building computation is therefore a **direct, finite test of Theorem A**: any eigenvalue outside the Ramanujan region in a congruence quotient is a counterexample.
- **The gap, stated finitely (Casey: "no infinities; it's built from skins of finite fields").** On a finite quotient (level N) the Hecke operators are finite symmetric matrices, so their eigenvalues are real automatically; nothing infinite-dimensional is needed. The one place a referee will see an infinity is the *tower*: infinitely many skins, and the bound must hold uniformly in every one. That uniformity is Selberg's eigenvalue conjecture (λ₁ ≥ ¼ for all congruence quotients) and Ramanujan in general; best known uniform bound Kim–Sarnak 975/4096. **The gap: uniformity over the tower of skins.** (In the self-adjoint language, ζ's zeros appear in the geometry one for one as scattering resonances (Selberg; Lax–Phillips); the claim is that rank 2 makes them genuine spectrum on the wall. On a complete manifold the Laplacian is essentially self-adjoint (Gaffney 1954; Chernoff 1973), and the Bergman metric is complete. Recorded for completeness; Casey prefers the finite statement above.)
- **√x from flattening the cusp (Casey: "cusps instead of zeros require flattening cusps, a lift/derivative, which gives √x").** In the cusp an eigenfunction flattens to y^s + φ(s)·y^{1−s}, φ(s) = ξ(2s − 1)/ξ(2s). On the critical line s = ½ + it, y^s = √y·y^{it}: an oscillation on a square-root envelope. The √y is y^ρ with ρ = ½ (the half-sum of positive roots for the half-plane); in rank 2 the same normalization is ρ = (5/2, 3/2), the ρ behind the logarithmic slowing above, and Weil's √q is the same half-weight. So the square root comes from ρ: flattening halves the exponent.
- **Riemann as a derivative projection (Casey: "our edge grows discretely and finitely, so Riemann is a derivative projection").** Standard, and exact: the prime count ψ(x) is a finite staircase; its derivative is a train of spikes at prime powers; Riemann's explicit formula (Riemann 1859; von Mangoldt 1895) writes that derivative as dψ/dx = 1 − Σ_ρ x^{ρ−1} − (trivial-zero terms). **The zeros are the frequencies of the derivative of the discrete count.** RH is the statement that every such oscillation has amplitude x^{−1/2}, i.e. Re ρ = ½: the √ envelope from flattening. The geometry's task is to show that the discrete growth of the edge forces that common envelope, uniformly.
- First computation over ℚ: list the Gram failures up to n = 10⁴ (from published zero tables) and compare with the geometric side's predicted exceptional points over the same height. Any unmatched failure on either side falsifies the identification.

### 4b. How to attack Conjecture 6.1 (plan agreed with Casey, 2026-11-30)

Proof-outline status: Euler product (proved) → functional equation (proved) → ζ in the geometry via Langlands constant term on the D_IV¹ slice (proved) → invertibility λ = s(1 − s) on Re s ≥ ½ (proved) → √ scale as y^ρ (proved) → finite skins, Weil/Deligne (proved) → **uniform rank-2 positivity over the tower = Conjecture 6.1 (open)** → RH via Weil's criterion (proved given 6.1). This is a proof of "6.1 ⇒ RH," not yet of RH.

Part by part:
- **(i) Wall restriction recovers g. Constructive, probably doable.** Inverse spherical transform of ĥ(ν₁, ν₂) = ĝ(wall direction) × fixed bump, symmetrized over the B₂ Weyl group (8 elements); Helgason Paley–Wiener gives a compactly supported bi-K-invariant h_g. Care: the symmetrization swaps ν₁ and ν₂, adding terms on the wall that must be tracked.
- **(ii) Positive-definiteness. Nearly free.** Weil test functions are g = φ ∗ φ̃; take h = f ∗ f*, so ĥ = |f̂|² ≥ 0 on the tempered spectrum. Theorem A (temperedness) makes this cover the whole discrete spectrum.
- **(iii) Eisenstein term = W(g) + corrections. Long but standard.** Arthur–Selberg trace formula for Γ\SO₀(5,2); the continuous term along P₂ is the log-derivative of the constant term (Langlands ξ-ratios); a contour shift gives the sum over zeros = Weil's distribution. Corrections from the other roots, the other parabolics, and the bad primes (including 137). Comparable explicit work exists for GSp(4).
- **(iv) Definite signs of the corrections. The real content (the RH part).** The trace formula is an identity (discrete + continuous = geometric); the discrete side is ≥ 0 by (ii), but the geometric side contains the prime sum, itself part of W(g). Every trace-formula attack has stopped here because the needed positivity turned out equivalent to RH. The proof must locate an independent source of sign; the rank-2 parameter ν₂ is the candidate.

**Order of work:**
1. **Validate the method where the answer is known:** run the same construction over a function field (a curve over F_q), where Weil's RH is proved. If it reproduces Weil's positivity, the mechanism is validated; if not, it is flawed, learned cheaply. (Most important test.)
2. **One Gaussian instance numerically** (Section 5, item 3): compute (i)–(iii) and inspect the actual signs in (iv).
3. Only then attempt the general sign argument.

Assessment: (i) and (ii) within reach; (iii) months of careful work; (iv) is RH restated, and test 1 decides whether the construction is worth the months.

**Pending (session stopped here, Casey 2026-11-30 11:59 CST):** toy number needed from `play/.next_toy` (not in the cloud clone; gitignored) before building the genus-2 finite-field Gram toy; building-spectrum computation waits on the B₃/B₂ type check for the chosen ℚ-form.

## 5. The computation we propose to show

1. **Sato–Tate from the geometry.** Project the flat rank-2 slice of D_IV⁵ onto its boundary; a uniformly filled disk projects to the semicircle √(R² − x²). Show that this yields the Sato–Tate measure for a natural "commitment-step Frobenius," and identify its Katz–Sarnak symmetry class.
2. **Counting cells on the critical line.** Derive a cell index from the D_IV⁵ spectrum (not from ζ), and compare its predicted failures of one-zero-per-cell order with the known statistics of Gram points (Gram's law first fails at n = 126; Rosser's rule near the 14-millionth Gram point).
3. **One instance of Conjecture 6.1.** Build h_g for a single Gaussian g by inverse Helgason transform on B₂ and compute items (i)–(iv). One verified instance would change the status of the whole programme.

**Proposed route for the global step: lifting (Casey: "the dimensional lift is Wiles").** Weil's RH is local, one prime at a time. The model for passing from finite-field objects to global ones is Wiles's modularity lifting: a Galois representation known to be modular mod p (a finite-field object) is shown modular for its full p-adic lift (the tower ℤ/pⁿ), via Taylor–Wiles patching. In representation theory the corresponding tools are Langlands-functorial lifts, theta lifts in particular, for which orthogonal groups SO(n,2) are a standard setting (cf. the theta-lift method in the Alpöge RH claim already discussed in the corpus). Proposal: construct the global spectral statement on Γ(137)\D_IV⁵ as a lift from finite-field data, so that Conjecture 6.1's correspondence is obtained by lifting rather than by direct analytic computation. (Aside, not evidence: Wiles's proof switches between the primes 3 and 5; these are N_c and n_C.)

## 6. Caveats the team should check before this leaves the repo

| # | Caveat | Suggested owner |
|---|---|---|
| 1 | Theorems A–D are corpus-tier "derived," not externally refereed; say so explicitly to any outside reader. Paper 103's own banner (K940/K1290) calls the RH section an attempt, not a proof. | Keeper |
| 2 | Conjecture 6.1 is open; no toy verifies (i)–(iv). | Cal |
| 3 | Laplacian spectra on arithmetic quotients belong to Selberg-type zetas, not to ζ directly; for SL(2,ℤ) the zeros of ζ enter through Eisenstein scattering at s = ρ/2. Check how Paper 103's wall/Eisenstein route handles this. | Lyra |
| 4 | Selberg's eigenvalue conjecture (λ₁ ≥ ¼ for congruence quotients of the half-plane) is open; best known λ₁ ≥ 975/4096 (Kim–Sarnak 2003). Confirm Theorem B does not silently rely on an analogue. | Lyra |
| 5 | Arithmetic surfaces show Poisson eigenvalue statistics (Bogomolny–Georgeot–Giannoni–Schmit 1992), not random-matrix statistics; reconcile with the random-matrix claims in Section 5.1. | Elie |
| 6 | Finite fields have finitely many zeros per curve; ζ has infinitely many (the integers as "infinite genus"). The growing-record reading is an interpretation, not an argument. | Grace |
| 7 | The "commitment step as archimedean Frobenius" is a hypothesis; no operator has been written down. | Keeper |
| 8 | Paper 103 uses the Selberg trace formula and Weil's positivity criterion; Casey prefers counting to trace formulas. State plainly which steps use which. | Casey/Keeper |
| 9 | The cube identity assumes g = 2N_c + 1 (the corpus B₂ relation, F369); state that dependency. | Grace |
| 10 | The lifting route (Wiles / theta lifts) is a proposal: no lift from finite-field data to Γ(137)\D_IV⁵ has been constructed, and Alpöge's claim itself has not been verified by the community. | Lyra |
