# Plan B paper — theorem section (DRAFT, 2026-12-16)
*Follows DEF_Frobenius_Functional_Definition Secs. 1–4. Everything in Secs. T1–T3 is standard mathematics restated in the functional's language; the novelty claimed is the reading, not the theorems. Sec. T4 is a conjecture whose form is NOT yet agreed (Casey).*

## Setting
E an elliptic curve over F_q, q = p^k. π ∈ End(E) the q-power Frobenius; a = q + 1 − #E(F_q) its trace. The Frobenius functional (DEF Sec. 1) places, for each commitment of size q: the interior vertex (q⁰ = 1, the F₁ count), the inner vertex q^(−s), and the outer vertex s. Write α, ᾱ for the eigenvalues of π on the ℓ-adic Tate module: α + ᾱ = a, αᾱ = q.

## T1. Positivity places the inner/outer pair on the circle (Hasse 1936, in the functional's language)
**Theorem.** The following are equivalent and true:
(i) the degree form Q(m, n) = deg(m − nπ) = m² − a·mn + q·n² on the rank-2 lattice ℤ[π] is positive definite;
(ii) |a| ≤ 2√q;
(iii) |α| = |ᾱ| = √q, i.e. the inversion partner q/α (inner ↔ outer, DEF Sec. 3) equals ᾱ: the pair meets on the circle |z| = √q;
(iv) the zeros of ζ_E(s) = Z_E(q^(−s)) lie on Re s = ½.
*Proof sketch.* deg is a positive definite quadratic form on End(E) (deg φ = #ker φ for separable φ, ≥ 0, and = 0 only for φ = 0). Restricted to ℤ[π] it is Q; positive definiteness ⇔ discriminant a² − 4q ≤ 0 ⇔ (ii). (ii) ⇔ α, ᾱ complex conjugate with product q ⇔ (iii). Z_E(T) = (1 − aT + qT²)/((1 − T)(1 − qT)), so zeros satisfy q^(−s) ∈ {1/α, 1/ᾱ}, hence |q^(−s)| = q^(−½) ⇔ Re s = ½. ∎
**Reading (S).** A count (#ker) cannot be negative; that single fact forces both partners of the inversion onto the seam. RH for E = "no evanescent mode" (DEF Sec. 4): a² > 4q would give real roots, one inside and one outside the circle, and a negative degree for some lattice point (worked case: a = 24, p = 137 gives deg(−12 + π) = −7).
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
**Reading (S, DEF Sec. 5.5).** The multiplicative circle μ₁₃₆ (the closed winding) is silent alone: Σχ = 0 for every nontrivial channel. Contact (the additive character) gives Gauss sums of magnitude exactly √137 in every channel; in the quarter-turn channel the exchange J is the Frobenius eigenvalue (up to the stated unit). So F₁ (μ_{p−1}) and the Frobenius functional are linked by an exact identity, not an analogy.
**Honesty.** T3 holds for every p ≡ 1 mod 4. It explains the MECHANISM at the field size, not why the field size is 137.

## T4. Conjecture — positivity is a count (form chosen by Casey 2026-12-16 17:14)
Casey: "Count, but the others are shadows I believe." Form (a) is the conjecture; (b) Casimir excess and (c) positive ground energy are recorded as shadows of it, to be shown equivalent, not assumed.

**Precedent (D).** For curves over finite fields, Weil's own proof is a count: #C(F_q) = (Γ_Frob · Δ), the intersection number of the Frobenius graph with the diagonal on C × C, and positivity comes from the Castelnuovo–Severi / Hodge index inequality on that intersection form. T1 is the elliptic case of the same fact (deg = #ker ≥ 0).

**Conjecture (S).** Weil's positivity functional for ζ(s), W(f ∗ f̃) for test functions f, equals a regularised COUNT of commitments in a substrate configuration determined by f. Being a count, it is ≥ 0, which is RH by Weil's criterion.
- What it must supply: the configuration attached to f, and the regularisation (the raw count is infinite; only a finite, ζ-regularised part is meaningful).
- Shadows to be derived from it: (b) the excess of unwritten over written modes; (c) the written ground energy measured from true zero.
- Status: a conjecture with a precedent, not a proof. The function-field proof needs C × C; the number-field analogue of that surface is the long-standing missing object (the "F₁ surface" Spec ℤ × Spec ℤ). The functional's interior vertex (q = 1, F₁) is where such an object would sit.

**Test (needs Casey's GO; plan D3).** Build the truncated Weil matrix from the prime side, validated against the zero side on small cases, adding primes one skin at a time. The count form predicts: positive semidefinite at every truncation, with its smallest eigenvalue behaving like a count (bounded below by a regularised discrete quantity), not merely ≥ 0 by cancellation.

## T5. The prime side as a count of commitments (Casey's order: option 3, 2026-12-16 18:13)
**The function-field dictionary (D).** For a curve C over F_q, the prime side of the explicit formula is a point count:
 #C(F_{q^m}) = Σ_{d | m} d · a_d, a_d = number of closed points of degree d.
A closed point of degree d contributes at every level m that d divides, always with the same weight d (its information in units of log q).
**The number-field side (D).** Λ(p^m) = log p for every m ≥ 1, and the prime side of Weil's functional is
 P(g) = Σ_p Σ_{m≥1} (log p) · p^{−m/2} · [g(m log p) + g(−m log p)].
**Correspondence (S, reading only):**
| explicit formula | function field | commitment reading |
|---|---|---|
| prime p | closed point of degree d | one commitment of size p (field F_p) |
| log p | weight d (= deg) | its information: log p nats (log₂ p bits) |
| power m | level F_{q^m} | the m-th iteration of that commitment's Frobenius (T2: lifts = iterations) |
| Λ(p^m) = log p for all m | weight d at every level | iteration adds no new information; each iterate carries the base commitment's log p |
| p^{−m/2} | q^{−m/2} | the seam normalization |α| = √p, iterated |
| ψ(x) = Σ_{n≤x} Λ(n) | Σ_{m≤M} #C(F_{q^m}) | total information committed by all commitments and their iterates up to size x |
- RH in this language: ψ(x) = x + O(√x log² x): committed information tracks the continuum (x) to within the seam (√x).
- T4 then reads: the Weil functional = (continuum count) − (committed information count), and positivity says the committed count is a genuine count (non-negative excess), as in Weil's C × C proof.
**Honesty.** T5 is a dictionary, not a theorem. The prime side is fixed by ζ; BST cannot alter it, only interpret it. A BST-specific content would have to be a statement the dictionary makes testable (e.g., the 137 cap as a feature in how the committed count builds up), which is exactly test (a), currently UNDETERMINED at double precision.
