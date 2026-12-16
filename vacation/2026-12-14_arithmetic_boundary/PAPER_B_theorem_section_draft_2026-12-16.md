# Plan B paper — theorem section (DRAFT, 2026-12-16)
*Follows DEF_Frobenius_Functional_Definition §§1–4. Everything in §§T1–T3 is standard mathematics restated in the functional's language; the novelty claimed is the reading, not the theorems. §T4 is a conjecture whose form is NOT yet agreed (Casey).*

## Setting
E an elliptic curve over F_q, q = p^k. π ∈ End(E) the q-power Frobenius; a = q + 1 − #E(F_q) its trace. The Frobenius functional (DEF §1) places, for each commitment of size q: the interior vertex (q⁰ = 1, the F₁ count), the inner vertex q^(−s), and the outer vertex s. Write α, ᾱ for the eigenvalues of π on the ℓ-adic Tate module: α + ᾱ = a, αᾱ = q.

## T1. Positivity places the inner/outer pair on the circle (Hasse 1936, in the functional's language)
**Theorem.** The following are equivalent and true:
(i) the degree form Q(m, n) = deg(m − nπ) = m² − a·mn + q·n² on the rank-2 lattice ℤ[π] is positive definite;
(ii) |a| ≤ 2√q;
(iii) |α| = |ᾱ| = √q, i.e. the inversion partner q/α (inner ↔ outer, DEF §3) equals ᾱ: the pair meets on the circle |z| = √q;
(iv) the zeros of ζ_E(s) = Z_E(q^(−s)) lie on Re s = ½.
*Proof sketch.* deg is a positive definite quadratic form on End(E) (deg φ = #ker φ for separable φ, ≥ 0, and = 0 only for φ = 0). Restricted to ℤ[π] it is Q; positive definiteness ⇔ discriminant a² − 4q ≤ 0 ⇔ (ii). (ii) ⇔ α, ᾱ complex conjugate with product q ⇔ (iii). Z_E(T) = (1 − aT + qT²)/((1 − T)(1 − qT)), so zeros satisfy q^(−s) ∈ {1/α, 1/ᾱ}, hence |q^(−s)| = q^(−½) ⇔ Re s = ½. ∎
**Reading (S).** A count (#ker) cannot be negative; that single fact forces both partners of the inversion onto the seam. RH for E = "no evanescent mode" (DEF §4): a² > 4q would give real roots, one inside and one outside the circle, and a negative degree for some lattice point (worked case: a = 24, p = 137 gives deg(−12 + π) = −7).
**Numerical calibration.** 172,768 curves y² = x³ + Ax + B, 31 primes 5 ≤ p ≤ 137: 0 violations, worst |a|/(2√p) = 0.995 (weil_step1_2.json).

## T2. Lifts are iterations of the same functional
**Theorem.** Over F_{q^k} the Frobenius of E is π^k, with eigenvalues α^k, ᾱ^k, and
  #E(F_{q^k}) = q^k + 1 − (α^k + ᾱ^k).
Positivity at level 1 implies it at every level: |α^k| = q^(k/2).
**Reading (S).** One functional fixes all field-extension levels; nothing new is chosen at a lift. This is the "iterated Frobenius" reading of a dimensional lift (Casey 17:08: "they could be iterations; testing will determine"). It competes with "a new prime per lift", which failed its corpus test (137 ladder, RESULT 2026-12-16).
**Check.** k = 2 predicted from (α, ᾱ) vs brute force: 33/33 (weil_step1_2.json).
**Open (test needed).** A rule assigning a power k to each physical dimension, then a measured consequence.

## T3. The 136/137 tension is the Frobenius (Weil 1949)
**Proposition.** Let p ≡ 1 (mod 4), χ₄ a quartic character of F_p^×, J = J(χ₄, χ₄) = Σ_x χ₄(x)χ₄(1 − x), and E: y² = x³ − x. Then |J|² = p, and with π_J the associate of J that is ≡ 1 mod (2 + 2i),
  a_p(E) = 2·Re(π_J),   equivalently   a_p(E) = −χ₄(−1)·2·Re J.
**Check (this session, jacobi_frobenius_check2.py).** All 147 primes p ≡ 1 (mod 4), 5 ≤ p < 2000: |J|² = p in every case; the normalized relation holds in every case (68 with p ≡ 1 mod 8, 79 with p ≡ 5 mod 8). At p = 137: J = 11 + 4i, a = −22.
**Reading (S, DEF §5.5).** The multiplicative circle μ₁₃₆ (the closed winding) is silent alone: Σχ = 0 for every nontrivial channel. Contact (the additive character) gives Gauss sums of magnitude exactly √137 in every channel; in the quarter-turn channel the exchange J is the Frobenius eigenvalue (up to the stated unit). So F₁ (μ_{p−1}) and the Frobenius functional are linked by an exact identity, not an analogy.
**Honesty.** T3 holds for every p ≡ 1 mod 4. It explains the MECHANISM at the field size, not why the field size is 137.

## T4. Conjecture slot — the substrate reading of positivity (FORM NOT AGREED)
Candidates recorded (SPEC v2 §13), for Casey to choose before anything is stated as a conjecture:
- (a) **Count form:** positivity = "a commitment count cannot be negative" (T1's deg = #ker), lifted from curves to the full Weil explicit-formula functional.
- (b) **Casimir-excess form:** the regularised excess of unwritten (continuum) over written (discrete) modes is non-negative; this is the quadratic form to match against Weil's criterion.
- (c) **Ground-energy form:** the substrate's ground (written) energy, measured from true zero, is strictly positive (Casey 13:31, "LESS energy, not negative").
These may be one statement seen three ways; the conjecture must name ONE quantity and a test (e.g. the semi-local Weil matrix, plan D3, which also needs Casey's GO).
