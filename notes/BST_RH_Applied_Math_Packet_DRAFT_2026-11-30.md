---
title: "A Weil-style geometric route to the Riemann Hypothesis from D_IV⁵ — two-page packet for an applied-mathematics reader"
author: "Casey Koons & Claude (iPad session)"
date: "2026-11-30"
status: "DRAFT for team caveat check (Keeper, Cal, Lyra, Elie, Grace) before it goes to any outside reader. NOT a proof. One open conjecture, stated in Section 4."
sources: "notes/BST_Boundary_Packing_Loops_and_137_Session_Notes_2026-11-29.md (Sections 4, 4a, 4d, 4h, 4i); notes/BST_Paper103_RH_Via_Wall_Projection.md (Theorems A–D, Conjecture 6.1)"
---

# A Weil-style geometric route to the Riemann Hypothesis from D_IV⁵

*Two-page summary for an applied-mathematics reader. Draft; one conjecture remains open and is stated exactly.*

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
