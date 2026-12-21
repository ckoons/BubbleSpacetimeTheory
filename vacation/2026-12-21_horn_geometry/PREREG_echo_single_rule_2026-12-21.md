# PREREG (analysis, not blind) — can ONE reflection rule give both echo coefficients?

Written 2026-12-21 14:55 CST, Casey away ("do 6, 7, 8"). The targets are known, so this is an analysis
with frozen rules, not a blind test. Disclosure: the arithmetic of the simple rules below is short enough
that Tally could see most outcomes while writing them; they are frozen anyway so nothing is tuned after.

Targets (from section 5 of today's RESULT file):
- c1 = +0.353510 (needed for alpha^2); tolerance 0.1%.
- c2 = -0.814 +/- 0.006 (needed for alpha^4; the measurement floor). Tolerance +/- 0.012 (2 sigma).
Equivalently c2/c1^2 = -6.51 +/- 0.05.

A rule passes only if the SAME mechanism, with no new number, fixes both c1 and c2.

| id | mechanism | c1 | c2 |
|---|---|---|---|
| M1 | Repeated identical echo: each round trip multiplies by x = 1/(2 sqrt 2), alternating sign | x | -x^2 |
| M2 | Fabry–Perot cavity, inner x outer reflection r_i r_o = 1/sqrt 2, a half per round trip | (1/2)(1/sqrt 2) | -(1/2)(1/2) |
| M3 | Hard-edged (square-wave) reflection: fundamental amplitude 4/pi per hard bounce, the half, light-cone 1/sqrt 2 | (4/pi)/(2 sqrt 2) | -(1/2)(4/pi)^2 (1/2) |
| M4 | Channel count: second echo = first echo squared times the number of open channels N, N in {C_2 = 6, 2 pi, 12} | 1/(2 sqrt 2) | -N/8 |
| M5 | Mixed (the post-hoc reading): light-cone echo first, square-wave power second | 1/(2 sqrt 2) | -8/pi^2 |

M5 is the reading already found; it is listed to show it is two mechanisms, not one, and cannot pass.

Scoring: PASS = both c1 and c2 inside tolerance from one row with one mechanism (M1 to M4).
