# RESULT: gap density versus distance from a mass (per PREREG_gap_density_vs_r_2026-12-20)
Run 2026-12-20 ~10:40 CST after Casey's sign-off. Code: gap_density_vs_r.py (model unchanged from atg_growth.py; only an import guard added). Output: gap_density_vs_r_output.txt. 8 radii x 8 seeds, plus 8 seeds at T_inf.

| r | T | excess gap fraction |
|---|---|---|
| 0.333 | 3.00 | 0.1803 +/- 0.0061 |
| 0.460 | 1.72 | 0.0775 +/- 0.0059 |
| 0.634 | 1.05 | 0.0251 +/- 0.0026 |
| 0.874 | 0.69 | 0.0052 +/- 0.0024 |
| 1.206 | 0.51 | 0.0018 +/- 0.0023 (consistent with 0) |
| 1.663 | 0.41 | 0.0007 +/- 0.0024 (consistent with 0) |
| 2.293 | 0.36 | 0.0017 +/- 0.0014 (consistent with 0) |
| 3.162 | 0.33 | -0.0021 +/- 0.0024 (consistent with 0; excluded from the log fit) |

Fit over 7 radii: exponent -2.89 +/- 0.42; 2 points beyond 2 SE of the line.
VERDICT: FAIL (target -1.0 +/- 0.1). Not rescued; nothing else tried.

## What we see
The gap fraction does not respond smoothly to temperature. It is essentially zero below T ~ 0.6 and rises steeply above it (over the four inner radii the local slope is about -3.7), like a melting threshold rather than a power law. With an inverse-square arrival rate, the extra gaps are therefore confined close to the mass, inside the radius where T crosses the threshold, and vanish beyond it: short-range, not 1/r.

## Reading (S)
Same lesson as the blocked-commit test (2026-12-19, contact-only null): in these local lattice models the substrate's response is short-range. A long-range 1/r field does not come from local packing defects driven by an inverse-square rate. Either the 1/r lives elsewhere (the search-limited clock of 2026-12-19, the boundary's global mode, the horn), or the arrival rate is not inverse-square near matter. The threshold itself is a finding: a completed layer stays crystalline until the local rate passes a melting point, then loosens quickly.
