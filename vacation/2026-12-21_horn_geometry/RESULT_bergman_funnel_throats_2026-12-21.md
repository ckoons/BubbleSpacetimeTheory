# RESULT — Bergman funnel throats: FAIL (CLOSED_NEGATIVE for this model)

Prereg: `PREREG_bergman_funnel_throats_2026-12-21.md` (commit 55e04539, pushed before the run).
Script: `bergman_funnel_throats.py`; output: `bergman_funnel_throats_output.txt`.

## Outcome

PRIMARY (R = l_P, d = commitment diameter, f = 1): 0 of 4 hits. Threshold was 3. FAIL.

| target | ln(ratio) | steps n | distance from whole |
|---|---|---|---|
| m_Pl/m_e | 51.528 | 19.392 | 0.392 |
| m_Pl/m_p | 44.012 | 16.564 | 0.436 |
| m_Pl/M_W | 39.562 | 14.889 | 0.111 |
| 137 (Koons tick) | 4.920 | 1.852 | 0.148 |

All 12 variants: at most 1 of 4 hits (chance expectation 0.8). The three circle-fit factors change n by
at most 0.7% and never matter. No variant comes near the threshold.

Disclosure: the prereg printed d = 2.6573; the script computes 2.6571 from the same formula. The
difference moves no score.

## What failed and what did not

- Failed: "throats sit a whole number of commitment steps apart" with the corpus Bergman radius and
  yesterday's commitment diameter. Dead in all 12 frozen variants.
- Not tested: the funnel shape itself. An exponential funnel places any mass somewhere, so the shape
  alone predicts nothing. A prediction needs a rule from D_IV^5 for WHERE throats sit.
- Candidate next rule (not run, needs its own prereg): throat depths set by the discrete-series /
  K-type weights of SO(5,2) (the corpus's Pochhammer ladder), not by equal steps.
