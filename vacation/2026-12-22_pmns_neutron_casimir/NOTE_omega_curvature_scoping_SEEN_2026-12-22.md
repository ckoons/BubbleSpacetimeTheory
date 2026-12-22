# NOTE (EXPLORATORY, numbers SEEN) — the simple curvature form does not reach alpha's running

2026-12-22, Casey and Tally. NOT a test: the inputs were not fixed in advance, and the numbers below are
now seen and may never be re-presented as predictions. Purpose: scoping, to find which objects are even
in range before anything is frozen.

## Setting (from Casey, 13:40-13:43)

- sqrt(137) is the STEP; squared it is the VALUE. So alpha's running, 137.036/137 = 1.000262768 in value,
  is 1.000131375 in step: the geometric target is 131.4 ppm, not 263.
- The arc is the Euclidean-to-Lorentzian (Wick) turn. Dec 19 derived |i| = 1, so that step carries
  signature and not magnitude. CONSEQUENCE: the arc-versus-chord family is dead as a mechanism for the
  running, for a principled reason and not because it missed.
- The running therefore sits entirely in the scale difference between the 2D vertex and the Frobenius
  vertex ("the vertices are different sizes"), i.e. in curvature.
- Casey: the curvature scale is "about Planck area" (Dec 20 cell: 8 ln 2 Planck areas, radius 1.329 l_P).

## What the simple form requires

For a scale factor 1 + s^2/(2 R^2) (separation s, curvature radius R), reaching 131.4 ppm needs
s/R = 0.016210 = 1/61.69.

| pair | s/R | gives | vs target |
|---|---|---|---|
| s = 1 step, R = sqrt 137 | 0.08544 | 3650 ppm | 27.8x too big |
| s = sqrt 2 (45 deg chord of d = 2), R = 137 | 0.01032 | 53.3 ppm | 0.41x |
| s = 1.329 l_P (the cell), R = 137 l_P | 0.00970 | 47.1 ppm | 0.36x |
| s = 1, R = 137 | 0.00730 | 26.6 ppm | 0.20x |
| s = 1, R = 2 x 137 | 0.00365 | 6.7 ppm | 0.05x |
| s = 1, R = 137^1.5 | 0.00062 | 0.19 ppm | 0.00x |

The target brackets between R = sqrt 137 (28x too big) and R = 137 (5x too small): it wants R = 61.69 in
step units, i.e. 137/2.221. No clean reading of 61.69 was found among BST's numbers.

## Honest conclusion

With the simple quadratic curvature form, NO natural pair of BST's own objects lands on 131.4 ppm. The
nearest natural pairs are a factor 2.5 low. Three ways out, none yet chosen:
1. The separation or the curvature radius is a different object (then name it before computing).
2. The scale factor is not quadratic in s/R — e.g. it accumulates per step over many steps, or is
   logarithmic. 131.4 ppm over 137 steps is 0.96 ppm per step; over the ladder's 12 powers of alpha it is
   10.9 ppm per power.
3. The running is not curvature at all, and Dec 19's elimination of the Wick step leaves no BST source.

## Side fact, recorded

The corpus ladder m_e = 6 pi^5 alpha^12 m_Pl computes to 4.186823e-23 against m_e/m_Pl = 4.185463e-23:
+324.9 ppm, matching the corpus's known 325 ppm residual. Any boundary scale built from m_e inherits it.
