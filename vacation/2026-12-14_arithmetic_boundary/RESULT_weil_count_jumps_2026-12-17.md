# RESULT — Weil count form, prime-vs-power jump test (2026-12-17)
Pre-registered: PREREG_weil_count_jumps_2026-12-17.md (frozen 14:30 CST, committed 799c36a7
BEFORE any computation). Code: weil_count_jumps.py. Data: weil_count_jumps.json,
weil_count_jumps_commonmode.json. Run by Claude (claude-opus-5) on Casey's GO; Casey away from
the team until 2026-01-08, so no toy number was claimed (play/.next_toy absent in this clone;
Casey directed the files here rather than into play/).

## Verdict: the frozen primary criterion FAILS. The run is also VOID on two technical grounds,
## both of which are errors in MY prereg, not properties of the form.

| frozen criterion | required | observed | outcome |
|---|---|---|---|
| (i) prime J > power J in matched pairs | >= 11 of 13 | **9 of 13** (binomial p = 0.133) | **FAIL** |
| (ii) median ratio J(prime)/J(power) | > 1.5 | 1.798 | pass |
| VOID: lambda_min < 0 at any truncation | none | lambda_min < 0 at every partial sum | **fired** |
| VOID: dr/M common-mode agreement | <= 1% | 69.8% as written; **3.3e-10** corrected | **fired as written** |

(i) was the primary. It fails, and it fails identically at dr = 0.02 and dr = 0.01, so the
failure is not a numerical artifact. 9/13 is what chance produces about one time in eight.

## The two VOID conditions were my errors, and are recorded as such
1. **"lambda_min < 0 voids the run" is unsatisfiable by construction.** With the prime sum
   truncated, the form is not positive; positivity is only approached when the sum is complete
   to n <= e^L. Observed trajectory: lambda_min climbs from -2.297 (n=2) to -8.8e-6 (n=149),
   i.e. to zero within the known ~1e-5 floor of this construction (RESULT_weil_cap_137). That is
   the expected behaviour of a partial sum. I froze a criterion the mathematics guarantees will
   fire. Correct criterion for a rerun: lambda_min must be monotone-approaching 0 from below and
   land within the floor at full truncation — which it does.
2. **The common-mode check varied M as well as dr.** M sets the trapezoid grid inside
   conv_at(log n), which IS the prime-side term being measured, so changing it changes the
   measurand. Varying only dr (the archimedean quadrature), with M fixed at 4001: worst relative
   difference in D(n) = 3.3e-10. So the common-mode argument that made this test cheap is
   CONFIRMED: the quadrature error that set the 1e-5 floor sits in A, G, Rm, which are identical
   across truncations, and cancels exactly in the differences. No multiprecision is needed for
   jump tests on this form. That is a reusable result.

## A real defect in the test design (not an excuse for the FAIL)
Pairing was "nearest prime term by |log n|", with reuse allowed: n = 121, 125 and 128 all paired
to the single prime 127, so one prime's J decides three of thirteen pairs. Three of the four
failures (9, 16, 32) are powers of 2 and 3, where successive powers accumulate and where
lambda_min is still far from its limit. A rerun should pair without reuse and should probably
exclude the earliest terms, but those choices must be frozen BEFORE seeing their effect; they
were not frozen here, so the 9/13 above stands as the result of this test.

## What this does and does not say
- It does NOT support T4's count form. The prediction that non-smoothness is carried by first
  appearances was tested and did not reach its bar.
- It does NOT refute T4. 9/13 with median ratio 1.8 is a weak positive trend that this test was
  not powerful enough to resolve: 13 pairs, four of them sharing a mate.
- It establishes, usefully, that this class of test is cheap in double precision (point 2 above),
  which retires the parked "D3 multiprecision" framing for jump measurements.
- Nothing here concerns 137. At n = 137 the trajectory shows D = +0.064, unremarkable among its
  neighbours (131: +0.117; 139: +0.008).

## Recommended next step (needs Casey's GO; nothing run)
A properly powered rerun: L = log(2000) (about 300 prime terms, 25 prime powers with m >= 2),
pairing without reuse, both VOID criteria rewritten as above, and the matched-pair test replaced
by a regression of log J on log n with an m >= 2 indicator, so the weight confound is controlled
continuously rather than by pairing. Freeze before computing. Until then PAPER_B Sec. T4 has no
number, and should say so.
