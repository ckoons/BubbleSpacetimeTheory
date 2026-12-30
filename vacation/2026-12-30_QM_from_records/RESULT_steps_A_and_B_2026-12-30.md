# RESULT: QM from records, steps A and B (2026-12-30, Tally)

Frozen first: PREREG_steps_A_and_B_2026-12-30.md (commit c6fec6f6), then computed.
Script steps_A_B.py, output steps_A_B_output.txt. Two script bugs were fixed after the
freeze (a matrix-size error; a renamed library call) and one check was added (whether a
trial correlation stays within -1 and +1). No frozen statement was changed. No corpus
number enters.

## STEP A — PASS (A1 to A5 all true)
From Casey's principles P2 to P5 (a record repeats; two-valued per axis; order matters
because handedness is fixed; three axes):
 A1  the three operations generate exactly 8 independent elements: 1, three single axes,
     three pairs, one triple.
 A2  the triple V (all three axes in order) commutes with everything and V V = -1.
 A3  each pair is V times the remaining axis: the area element is V times the normal.
 A4  each axis gives a repeatable, exclusive, two-valued record.
 A5  for every state the three squared averages add to exactly 1: no two axes are sharp
     together.
Reading: V is a square root of minus one that every record commutes with. It is the
ordered product of the three axes, i.e. the oriented volume, i.e. Casey's constant
handedness (12-27). The imaginary unit of quantum mechanics is the fixed handedness.
"Both area axes shifted" (12-29 14:06) is V times the lost axis: the lost direction comes
back as the imaginary partner (the ledger, 12-28). A5 is the uncertainty rule for records.
Controls:
 C1  if order does not matter, the triple squares to +1: no imaginary unit. P4 is needed.
 C2  number of axes for which the product of all axes is central AND squares to -1:
     n = 3 and n = 7 only, among 2 to 7 (n = 5 is central but squares to +1).
     Three is the smallest; seven the next. (N_c = 3, g = 7. Index entry; not claimed.)
Assumptions, unchanged: (A-i) an axis done twice is the identity; (A-ii) all three pairs
anticommute. Borrowed mathematics: Clifford 1878 (the algebra); Hestenes 1966 (the unit
volume as the imaginary unit of spin). What is ours: reading P4 and P5 as its axioms.
Fit with the decision of today (three states, the sign carries no information): the
handedness fixes the sign, so what a write records is WHICH axis: log2 3.

## STEP B — the arithmetic is as the textbook says; the reading is the open part
 B1  local sign records: correlation is the triangle 1 - 2t/pi (simulated and exact);
     largest S = 2.0000.
 B2  one harmonic with perfect agreement at t = 0: E = cos t; largest S = 2.82843 =
     2 sqrt 2, at 45 degree spacing between the two sites' axes.
 B3  E = (1 - b) cos t + b cos 3t:  b = +0.05: 2.55;  b = +0.10: 2.36;  b = 0: 2.83;
     b = -0.05: 3.11;  b = -0.10: 3.39;  b = -1/8 (the last admissible): 3.54.
     Any admixture of the third harmonic moves S off 2 sqrt 2, down if positive, up if
     negative. Measured: 2.82759 +- 0.00051 (Poh et al. 2015, cited in Spine Lecture 3).
     So nature has ONE harmonic, to about three parts in ten thousand.
 B4  the triangle's harmonics are 8/pi^2, 8/(9 pi^2), ...: all positive. The quantum
     correlation is the triangle's FIRST harmonic alone, rescaled to 1.
Reading: Casey's P6 (error detection: same axis, same answer) fixes E(0) = 1; P7 (one
wavelength per commitment area) is read as "one harmonic". With both, the correlation is
cos t and the bound is 2 sqrt 2, reached at the 45 degrees that is already in the index.
OPEN (B-i, B-ii): that P7 means "one harmonic" is asserted, not derived. Step D below
would remove it. Borrowed: Bell 1964; CHSH 1969; Tsirelson 1980; information causality
(Pawlowski et al. 2009) derives the same bound from a limit on recorded information.
Consistent with the corpus: the fired ceiling (2.806) is not revived; Lecture 3 keeps
2 sqrt 2.

## Labels
Step A: tier 1 in form (frozen, then computed), but it is a theorem of known mathematics;
its content is the choice of axioms. Step B: demonstration; assumption B-ii open.

## Next steps (Tally's order, to be frozen one at a time)
 C  odds are squares: from A plus additivity. Known trap: the standard theorem (Gleason)
    does not hold for a single two-valued system; it needs three or more outcomes, or the
    generalized form (Busch 2003). To be faced, not skipped.
 D  derive E = cos t from step A's algebra for two sites that share one record (removes
    B-ii).
 E  which outcome and when: the three conditions of 12-29.
 F  the equation of motion as the many-tick limit.
 G  compare row by row with Spine Lecture 3.
