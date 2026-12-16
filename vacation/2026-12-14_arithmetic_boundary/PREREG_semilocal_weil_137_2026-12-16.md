# PREREG — Semi-local Weil form and the 137 cap (plan D3, option 2), 2026-12-16 18:05, before computing
Casey 17:56: "A is what we want, but check b and c too."

## Object
Weil quadratic form QW on test functions φ supported in [−a, a] (additive variable u = log x), so g = φ ∗ φ̃ is supported in [−2a, 2a] and exactly the primes (prime powers) n ≤ e^{2a} enter. Skins: 2a = log p + 10⁻⁹ for successive primes p.
Explicit formula used (validated in V1 before use):
 Σ_γ h(γ) = h(i/2) + h(−i/2) − Σ_n Λ(n) n^{−1/2} [g(log n) + g(−log n)] + (1/2π)∫ h(r) Re ψ(1/4 + ir/2) dr − g(0) log π.
Basis: φ_k(u) = e^{iπku/a}/√(2a) on [−a, a], |πk/a| ≤ Ω = 60 (so 2N+1 ≈ 2·⌊60a/π⌋+1). Archimedean integral on a grid to R with analytic tail correction.

## Validation (must pass before any result is read)
V1: explicit formula with a Gaussian g against the first 2,000 zeros: |LHS − RHS| < 1e-6 relative.
V2: assembled matrix vs zero side Σ_γ |φ̂(γ)|² for a smooth combination (cos² bump) at 2a = log 11: agreement < 1e-3 relative.
V3: smallest eigenvector's transform F(r) = Σ c_k φ̂_k(r) has real zeros near the first zeta zeros (Connes–Consani behaviour) at 2a = log 11.
Precision floor: report the smallest eigenvalue relative to the largest; if below 1e-12 relative it is "below double-precision floor" and (b) is UNDETERMINED in this run (would need high precision), not pass/fail.

## Measures, over all primes 11 ≤ p ≤ 293
E(p) = mean |r_i − γ_i| over the first K = 5 zeta zeros, r_i the nearest real zero of F for the smallest-eigenvalue eigenvector.
G(p) = log E(previous prime) − log E(p) (gain from adding p).
R(q) = mean G over the 6 primes after q / mean G over the 6 primes up to and including q.

## Criteria (frozen)
(a) SATURATION — PASS iff R(137) < 0.5 AND R(137) is the minimum of R(q) over all primes 101 ≤ q ≤ 251. Otherwise FAIL. (Null: smooth improvement, no feature at 137.)
(b) EIGENVALUE FEATURE — PASS iff λ_min(p) has its largest |Δ log λ_min| step at p = 137 among primes 101 ≤ p ≤ 251, or a local extremum at 137 not shared by 131 or 139. UNDETERMINED if below the precision floor.
(c) COMPLETENESS AT THE CAP — no N or precision was named in advance, so (c) is DESCRIPTIVE ONLY: report E and per-zero errors for primes ≤ 131, ≤ 137, ≤ 139, ≤ 149. No pass/fail.
