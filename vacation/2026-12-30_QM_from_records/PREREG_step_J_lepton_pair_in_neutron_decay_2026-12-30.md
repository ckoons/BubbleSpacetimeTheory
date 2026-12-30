# PREREG step J: the pair of step I, applied to the two light particles of neutron decay
(2026-12-30 19:25, Tally. Casey 19:19: "Please continue". Frozen before computing and
before looking up the measured value.)

## The link being tested (flagged, untested, at the end of step I)
The pair = the electron and the antineutrino leaving a decay. Null word (opposite on all
three axes) = the route that writes no axis (12-29: "no-axis", 17%). Three written words =
the three axis routes (27.7% each).

## Inputs (each named)
J-a Step I3: for two unshared sites with spin directions s1, s2 the null-word weight is
    (1 - s1.s2)/4 and the written weight (3 + s1.s2)/4.
J-b One handedness (Casey; step H-3), in its measured form: the antineutrino's spin lies
    along its motion; the electron's lies against its motion with strength v/c.
    (Measured 1957-58: Frauenfelder; Goldhaber. Not derived here.)
J-c Route strengths from 12-29: null : each written axis = 1 : l^2, l the axial strength.
    l is an INPUT: measured 1.2754, or the 12-28 frozen formula (4/pi)(1 + alpha/pi) =
    1.27620. Both are run.
## Frozen statements
J1 Angle between the two particles' directions, theta. Null route: rate proportional to
   1 + (v/c) cos(theta). Written routes together: 1 - (v/c) cos(theta)/3.
   So the no-axis route sends the two out TOGETHER; back to back at v = c it cannot happen.
J2 Mixed: rate proportional to 1 + a (v/c) cos(theta), a = (1 - l^2)/(1 + 3 l^2).
J3 Compare a with the measured electron-antineutrino correlation of the free neutron
   (to be looked up after this freeze). Pass line: within 2 standard errors of the current
   world average, for each l separately. Report individual experiments as well.
## Disclosure
J1 and J2 are the textbook result; I expect step I to reproduce it, so a pass does not
separate this build from the textbook. From memory, before freezing: a is near -0.105,
with two recent experiments that do not agree well with each other (about -0.104 and
-0.108). I have not computed a for either l today. No correction will be added afterwards.
## Fail
J1 or J2 not reproduced by the pair calculation; or J3 outside the pass line (reported as
a miss, kept).
