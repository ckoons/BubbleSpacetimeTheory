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
