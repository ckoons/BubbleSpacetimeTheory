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
