# RESULT step N: a record registers on exactly two axes, as a difference between the two
(2026-12-30 21:04 by the clock, Tally. Prereg ddb02a3f frozen and pushed first. Output:
step_N_output.txt. No script change after the freeze.)

## Outcome: N1-N4 PASS
| | frozen | found |
|---|---|---|
| N1 | (pair's spin along i)^2 = (1 + J_i)/2 | true on all three axes |
| N2 | written words register on exactly two axes; null on none; all three impossible | 011, 101, 110 (count 2); 000 (count 0); all-three space has dimension 0 |
| N3 | word not registering on k: (1 + a.b - 2 a_k b_k)/4; null (1 - a.b)/4 | miss 8e-16 over 5000 pairs |
| N4 | same way along 3: null 1/2, word across the motion 1/2; opposite: null 0, two words 1/2 each | 0.5, 0, 0, 0.5 and 0, 0.5, 0.5, 0 |

## Casey's sentence (21:00) against the checks
"2 axies measure a difference": holds exactly. A record is a comparison between the two
(the joint record on an axis). The handedness ties the three comparisons together, so
the number of axes that register is 0 or 2, never 1 or 3. The third axis carries no
independent information: it is the parity (Casey 12-19/12-20: two bits and a parity bit).
"A null word saying nothing when both see in the same direction": holds with one
precision. For two particles of opposite handedness, an axis registers where their
motions are OPPOSITE along it. Moving the same way along a line, that line never
registers; what is left is all-or-nothing on the two axes across it: nothing (the null,
1/2) or both (1/2). Moving oppositely, the null is absent and the line always registers,
together with one axis across.
## Reading (T2; one reading)
A written record lives on two axes: an area. That matches a 2D commitment, and Casey
12-29 ("one bit is needed to determine if one or both area axes are shifted").
## Not shown
Known pair algebra; no new evidence from measurement.
