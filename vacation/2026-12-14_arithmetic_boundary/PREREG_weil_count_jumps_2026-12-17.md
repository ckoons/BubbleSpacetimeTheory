# PREREG — Is Weil positivity a count? The prime-vs-power jump test
**Frozen: 2026-12-17 14:30 CST, before any computation.** Casey's GO this session.
Supersedes the parked "D3 multi-precision run" (that was test (b) at p = 137; 137 is a field
limit and is NOT part of this test). This tests PAPER_B Sec. T4's count conjecture directly.

## 1. The claim being tested
T4 (count form): Weil's positivity functional is a regularised COUNT of commitments.
T5 (dictionary): Lambda(p^m) = log p for every m, so an iterate carries no NEW information —
a new power re-reads a commitment already made; a new prime is a new commitment.

Casey 2026-12-17 14:25: "Everything is internal to the boundary where Z is... on the internal
side discrete and on the boundary primes jump, so there are two sides to the point, one pure
arithmetic, the other jumps due to primes. Multiplication, where it's NOT smooth on the
boundary half."

**Prediction.** The non-smoothness of the Weil form sits in the PRIMES, not in their powers.

## 2. Object
Semi-local Weil form of weil_cap.py (validated gate: prime side vs 2000 zeros, worst relative
difference 1.6e-5 at L = log 30, PREREG/RESULT_weil_cap_137). Even test functions supported in
[-L/2, L/2], basis f_k = cos(w_k x), w_k = (2k+1)pi/L, k < K = ceil(60 L / 2pi).
Q = A - log(pi) G + Rm - P. lambda_min = smallest generalised eigenvalue of (Q, G).

Truncation: P(n) includes all von Mangoldt terms with index <= n. Terms are added ONE AT A TIME
in increasing n. Only P changes between truncations; A, G, Rm are fixed.

Jump at term n:  D(n) = lambda_min(P up to n) - lambda_min(P up to n-1).

## 3. The confound, and its control
Term n = p^m carries weight w(n) = Lambda(n) n^(-1/2) = log p * p^(-m/2). A new power has a much
smaller weight than a new prime, so raw |D| is larger for m = 1 for trivial reasons. Controls:
  (a) Normalise: J(n) = |D(n)| / w(n).
  (b) Matched pairs: compare each prime power p^m (m >= 2) with the nearest prime term in n, so
      log n (hence the position of conv_at(log n)) is comparable.
Only the normalised, matched comparison counts. Raw |D| is reported but decides nothing.

## 4. Run parameters (frozen)
L = log(150); K = ceil(60 L / 2pi); M = 4001; R = 2000.0; dr = 0.02.
Prime-power terms with m >= 2 and n <= 150: 4, 8, 9, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128.
That is 13 matched pairs, each paired to the nearest prime term by |log n| distance.
Common-mode check: rerun at dr = 0.01 and M = 6001; D(n) must agree to <= 1% or the test is void.

## 5. Decision rule (frozen)
PASS (count signature):
  (i) J(prime) > J(prime power) in >= 11 of the 13 matched pairs (binomial, p < 0.01 under a
      50/50 null), AND
  (ii) median ratio J(prime)/J(power) over the pairs > 1.5.
FAIL (null / smooth cancellation): fewer than 11 of 13, OR median ratio <= 1.5.
VOID: the dr/M common-mode check fails, or lambda_min < 0 at any truncation (bug or numerical
  floor, not a result).

No other outcome is a pass. A FAIL is recorded, not reinterpreted.

## 6. What a PASS would and would not mean
Would: the Weil form's non-smoothness is carried by first appearances, which is what a count of
distinct commitments predicts and what smooth cancellation does not. That is a real, checkable
property of the form, and it is the number PAPER_B currently lacks.
Would NOT: prove T4, prove RH, or say anything about 137. The prime side is fixed by zeta; BST
cannot alter it, only predict structure in how the form responds to it.
