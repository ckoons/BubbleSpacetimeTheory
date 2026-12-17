# PREREG v2 — Weil count form: prime-vs-power jump, properly powered
**Frozen 2026-12-17 14:36 CST, before any v2 computation.** Casey GO ("want to try again").
Supersedes PREREG_weil_count_jumps_2026-12-17 (v1), whose primary criterion FAILED 9/13 and
whose two VOID criteria were mis-specified by Claude. v1 and its FAIL stand on the record
(RESULT_weil_count_jumps_2026-12-17.md); v2 does not replace or reinterpret that result.

## 1. Unchanged from v1
The claim (PAPER_B Sec. T4 count form, Sec. T5 dictionary): the Weil form's non-smoothness is
carried by FIRST APPEARANCES of primes, not by their powers, because Lambda(p^m) = log p for all
m — an iterate re-reads a commitment already made; a new prime is a new commitment.
Object, basis and form: exactly as weil_cap.py (validated gate, RESULT_weil_cap_137).
Jump at term n: D(n) = lambda_min(terms <= n) - lambda_min(terms < n), terms added in
increasing n. Normalised jump: J(n) = |D(n)| / (Lambda(n) n^(-1/2)).

## 2. What changes in v2
(a) **Power.** L = log(2000) instead of log(150): ~303 prime terms and ~29 prime-power terms
    (m >= 2), against 13 pairs in v1. K = ceil(60 L / 2pi) = 73. M = 4001, R = 2000, dr = 0.02.
(b) **No pairing.** v1 paired each power to its nearest prime and allowed reuse (127 decided
    three of thirteen pairs). v2 drops pairing entirely for a regression over ALL terms:
        log J(n) = b0 + b1 * log n + b2 * 1[m >= 2] + e
    b1 absorbs any residual n-dependence; b2 is the power effect after that control.
    Casey's prediction is b2 < 0 (powers jump less, once weight and position are controlled).
(c) **VOID criteria rewritten** (v1's were mis-specified; see RESULT v1 Secs. 1-2):
    - lambda_min must rise monotonically in the mean toward 0 from below and land within 1e-4 of
      0 at full truncation. (Partial prime sums are NECESSARILY non-positive; v1 wrongly voided
      on this.)
    - Common-mode: rerun varying ONLY dr (0.02 vs 0.01), M FIXED at 4001. Worst relative
      difference in D(n) must be <= 1%. (v1 wrongly varied M, which is inside the measurand;
      the corrected v1 check gave 3.3e-10, so this is expected to pass.)

## 3. Decision rule (frozen)
PASS: b2 < 0 with one-sided t-test p < 0.01 in the full-range regression, AND b2 < 0 in the
      pre-specified restriction to n >= 100 (where lambda_min is nearer its limit).
FAIL: any other outcome, including b2 < 0 at p >= 0.01, or b2 >= 0.
VOID: either criterion in 2(c) fails.
Effect size to report either way: exp(b2) = ratio of J for powers vs primes.
Both regressions are specified here; neither is chosen after seeing results. No third variant
will be run. A FAIL is recorded, not reinterpreted.

## 4. Scope
A PASS would be a real, checkable structural property of the Weil form and the number PAPER_B
Sec. T4 currently lacks. It would NOT prove T4, prove RH, or bear on 137. The prime side is
fixed by zeta; BST can only predict structure in how the form responds to it.
