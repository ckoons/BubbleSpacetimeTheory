# RESULT v2 — Weil count form, prime-vs-power jump (2026-12-17)
Pre-registered: PREREG_weil_count_jumps_v2_2026-12-17.md (frozen 14:36 CST, committed 8280e3c4
BEFORE any v2 computation). Code: weil_count_jumps_v2.py. Data: weil_count_jumps_v2.json.
v1 and its FAIL stand separately (RESULT_weil_count_jumps_2026-12-17.md).

## Verdict: FAIL, decisively, and in the OPPOSITE direction to the prediction.

L = log 2000, K = 73, 333 von Mangoldt terms (300 primes, 30 prime powers with m >= 2) —
about ten times v1's data, with the weight confound controlled by regression instead of pairing.

Model (frozen): log J(n) = b0 + b1 log n + b2 * 1[m >= 2]. Prediction: **b2 < 0** (powers jump
less than primes once weight and position are controlled).

| regression | b2 | se | t | p (one-sided) | J_power / J_prime | outcome |
|---|---|---|---|---|---|---|
| full range (n = 330, 30 powers) | **+0.1423** | 0.349 | +0.41 | 0.658 | 1.153 | **FAIL** |
| restricted n >= 100 (296, 20 powers) | **+0.0955** | 0.425 | +0.23 | 0.589 | 1.100 | **FAIL** |

b2 is POSITIVE in both: powers jump marginally MORE than primes after control, the reverse of
the prediction, and nowhere near significance either way. The prediction required b2 < 0 at
p < 0.01. There is no effect here to argue about.

## VOID criteria (2(c) of the prereg)
| criterion | required | observed | status |
|---|---|---|---|
| lambda_min monotone in the mean, rising to 0 from below | yes | slope +2.1e-2 per term; 76.8% of steps rising; max = -1.46e-5, never > 0 | PASS |
| lambda_min lands within 1e-4 of 0 at full truncation | <= 1e-4 | **-1.689e-4** | **fired (marginal)** |
| common-mode, dr only (0.02 vs 0.01), M fixed | <= 1% | **1.86e-9** | PASS |

The landing tolerance fired. That is again my mis-specification, not a finding: the floor of this
construction scales with K, and at K = 73 it is ~2e-4 where at K = 48 it was ~9e-6. I froze a
K-independent 1e-4. It changes nothing — the primary test fails decisively whether or not the
landing flag is raised, and the common-mode and monotonicity criteria both pass cleanly.

## Where v1's apparent trend came from
v1 reported median ratio 1.80 in favour of primes. Raw class medians here: J(primes) = 0.1127,
J(powers) = 0.1026 — a ratio of 1.10, in the predicted direction but tiny. The regression shows
that even this vanishes once log n is controlled (b2 turns positive). Prime powers cluster at
small n, where lambda_min is still far from its limit and jumps are larger for reasons that have
nothing to do with primality. v1's trend was that clustering, read through pairing-with-reuse.
This is the explanation for v1, and it is not favourable.

## What this constrains
- T4's count form, operationalised through T5 ("Lambda(p^m) = log p for all m, so an iterate
  carries no new information"), predicts that first appearances carry the form's non-smoothness.
  **Tested at ten times v1's power with the confound controlled: no such effect exists.**
- So either (a) the count structure is not visible in the spectrum of the truncated Weil form at
  all, or (b) the T5 reading does not translate into the form's response to its own prime side.
  This test cannot separate (a) from (b), but it closes the cheap route to a number for T4.
- It does NOT refute T4 as a conjecture about the Weil functional. It refutes the specific
  observable signature Claude proposed and Casey sharpened this session.
- Nothing here concerns 137.

## Consequence for PAPER_B
Sec. T4 has no number, and after two pre-registered attempts the obvious observable is gone.
The paper should say exactly that: the count form was given a falsifiable signature, tested
twice, and the signature is absent. That is a stronger and more honest position than an untested
conjecture, but it is weaker than what Claude implied when recommending D3 be run before writing.
Recommendation revised: write the paper as T1-T3 (standard, correctly attributed) plus T4 as a
conjecture WITH this recorded negative, or wait for a different observable. Do not run a third
variant of this test — two frozen attempts is the honest limit before the idea changes.

## Addendum (2026-12-17 14:45) — the primes-only reframing, answered from this run
Casey 14:42: "perhaps I have it wrong... anchor our circle only in primes... only a NEW commitment
per prime, then let's look at primes." Claude first reported the prime-only flatness of J (slope
-0.086 +/- 0.090 over 300 primes, p = 2..1993, r^2 = 0.003) as CONSISTENT with equal contribution
per commitment. **That reading was wrong, and is corrected here.**

J(n) = |D(n)| / (Lambda(n) n^(-1/2)). If each prime contributed one equal unit, D would be
CONSTANT and J would RISE as about p^0.5 / log p, i.e. slope +0.5 in log J vs log p.

| per-prime model | predicted slope of log J vs log p | observed -0.0857 +/- 0.0903 |
|---|---|---|
| count: D = c, equal per prime | about +0.5 | **6.5 sigma away — excluded** |
| analytic: D proportional to Lambda(n) n^(-1/2) | 0 | 0.9 sigma — consistent |

So the per-prime increment MAGNITUDE tracks the analytic weight, and equal-per-prime is excluded
at 6.5 sigma by the v2 data. The flatness that looked supportive is the signature that refutes it.

Limit on that claim: it concerns magnitudes. Signed increments oscillate and neither one-parameter
model explains them (RSS 1.199 for D = c vs 1.246 for D = c*w over 300 primes — a wash, with the
weight model returning a negative coefficient). The scaling statement is clean; a signed model is
not available from this run.

Structural reason, worth recording for any future attempt: to first order
  D(n) = -2 * Lambda(n) n^(-1/2) * v^T conv_at(log n) v,  so  J(n) = 2 |(g*g)(log n)|,
where g is the minimising test function. J is the minimiser's AUTOCORRELATION at lag log n. There
is no primality in that quantity, which is why no prime-vs-power or per-prime-count signature can
appear in it. Any future count test must use an observable that is not a function of (g*g) alone.

**Consequence.** The primes-only reframing is closed on this observable without a further run.
Two frozen tests (v1, v2) plus this corrected reading exhaust the lambda_min-jump route to T4.
