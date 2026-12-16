# PREREG — Does the semi-local Weil form "know" the 137 cap? (2026-12-16 17:35, before computing)
Casey 17:25–17:26: option 2 first ("A is what we want, but check b and c too"), then 3, then 1 if necessary.
Background: Connes–Consani (arXiv:2106.01715) and CCM (2310.18423, 2511.22755): the Weil form restricted to test functions of bounded support has very small eigenvalues whose eigenvectors encode the low zeros. So "bounded below like a count" is already known false (not tested). Standard expectation: NOTHING special at 137.

## Machinery (frozen)
- Even test functions f on [−L/2, L/2], basis f_k(x) = cos(ω_k x), ω_k = (2k+1)π/L, k = 0..K−1, K = ceil(60·L/(2π)) (frequency cap 60).
- Weil form Q(f) = W(f∗f̃) via the explicit formula (prime side):
  W(g) = 2∫g(x)cosh(x/2)dx − g(0) log π + (1/2π)∫ĝ(r) Re ψ(1/4 + ir/2) dr − 2 Σ_{n ≤ e^L} Λ(n) n^(−1/2) g(log n).
- Spectrum: generalized eigenproblem Q v = λ G v, G = Gram matrix (L² norm).
- Zero recovery: zeros of F(r) = Σ v_k f̂_k(r) for the minimal eigenvector v, matched to true γ_1..γ_10 (nearest).
- Step at prime p: L_p = (log p + log p⁺)/2, p⁺ = next prime (includes p, excludes p⁺). Primes p from 50 to 250.
- GO/NO-GO validation first: at L = log 30, Q(f) for 3 random f from the prime side must equal the zero side 2Σ_{γ>0}|f̂(γ)|² (first 2000 zeros + tail check) to relative 1e−3. If not, fix code (not the test) and re-validate.

## (a) PRIMARY — saturation at the cap
E(p) = mean relative error of recovered γ_1..γ_10 at step p. Gain Δ(p) = ln E(p⁻) − ln E(p).
S(q) = mean Δ over the 5 primes after q ÷ mean Δ over the 5 primes up to and including q.
Prediction (a): S(137) is the SMALLEST among all q in [50, 250] with 5 neighbours each side. PASS if rank 1; MARGINAL if rank 2–3; FAIL otherwise. Chance of rank 1 ≈ 1/(number of q).
## (b) Secondary — eigenvalue feature at the cap
λ_min(p); feature F(q) = |ln λ(q⁺) − 2 ln λ(q) + ln λ(q⁻)|. Prediction: F(137) is the LARGEST in the same range (rank 1 PASS, 2–3 MARGINAL).
Numerical guard: if λ_min < 1e−12·‖Q‖ the eigenvalue is at noise level; (b) reported as UNRESOLVED there.
## (c) Secondary — completeness at the cap (N and precision chosen by Claude, not Casey, before computing)
At p = 137: all of γ_1..γ_10 recovered within 1% relative. Also report the count within 1% at every p (is 137 where it first reaches 10?).
## Honesty
Standard theory predicts (a) and (b) FAIL (137 not special among neighbours). A pass would be a genuine anomaly; a fail does not refute the 137 cap elsewhere, only this signature of it.
