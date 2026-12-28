# RESULT: sits or travels, the proton's magnetic moment — FAIL

Prereg: PREREG_sits_or_travels_marking_list_2026-12-26.md (frozen 12-26, list and scoring
rule; power statement: at most this one row can discriminate). Mark: Casey 12-28 20:10,
"Let's say sit", committed (7f2b6f5c) before evaluation. Tier 1. Output:
sits_or_travels_score_output.txt.

  SIT    (137)          2.792843836   relative -1.26e-6
  TRAVEL (137.035999)   2.792845716   relative -0.58e-6
  measured (CODATA 2022) 2.79284734463(82)

Rule: the marked choice passes if it is the closer of the two AND within 1e-6.
SIT is not the closer, and it is 1.26e-6 away. FAIL on both conditions.

What it does and does not show:
- The one blind test of the sits-or-travels rule so far went against the mark. Score 0 of 1.
- The data prefer the measured alpha in this row by a factor of two in the residual, but
  neither version is exact: both are thousands of standard errors from the measurement,
  which is good to three parts in ten billion. The row is an identification good to about
  one part in a million, not a derivation to measurement accuracy.
- Consistent with what was already known for the echoes (12-26): where alpha enters a row,
  the measured value does better than 137. Not a new confirmation of that; one more case.
- No after-the-fact reason is offered for why this quantity "travels". The mark was the test.

## The three dressings as a set (looked at after scoring; reading of corpus rows)
Multiple of alpha/pi that the data need, against what is on file:
  neutron moment   0.71760  (row: 5/7 = 0.71429; the row is 2.4e-6 high in magnitude... see output)
  proton moment    1.09975  (row: 11/10)
  axial strength   0.73 +- 0.44 (average), 1.07 +- 0.19 (best single)  (frozen today: 1)
The two moments pin their multiples to four digits and neither is exactly the simple
fraction on file. The axial strength cannot yet tell 5/7 from 1 from 11/10.
