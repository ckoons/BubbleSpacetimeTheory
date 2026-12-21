# RESULT — echo coefficients: no single reflection rule gives both (FAIL for M1–M4)

Prereg: `PREREG_echo_single_rule_2026-12-21.md` (committed before the run). Output: `echo_single_rule_output.txt`.

| model | c1 | c2 (needed -0.814 +/- 0.006) | verdict |
|---|---|---|---|
| M1 repeated identical echo | 0.35355 ok | -0.125 | FAIL (115 sigma) |
| M2 Fabry–Perot, r = 1/sqrt 2, half | 0.35355 ok | -0.250 | FAIL (94 sigma) |
| M3 square-wave hard edge throughout | 0.450 off | -0.405 | FAIL |
| M4 channel count N = 6 / 2 pi / 12 | 0.35355 ok | -0.750 / -0.785 / -1.500 | FAIL (11 / 5 / 114 sigma) |
| M5 mixed reading (two mechanisms) | 0.35355 ok | -0.811 | fits, but is two mechanisms |

What this says:
- The double echo is NOT the single echo repeated. Squaring gives c2 = -0.125; the data need 6.5 times
  that (c2/c1^2 = -6.51).
- So the second round trip opens something the first does not: more channels, or a different boundary
  condition (a hard edge the first echo does not feel). N = 2 pi is the nearest channel count and still
  misses at 5 sigma.
- The post-hoc expression remains two mechanisms: a light-cone echo at second order and a square-wave
  (hard-edge) share at fourth. Item 6 is not closed by a single rule; it is now a sharper question: why
  would the first echo be soft (a projection) and the second hard (a square wave)?
