# RESULT step L: the reordering rule (S2) from the geometry
(2026-12-30 20:50, Tally. Prereg d37bd1ac frozen first. Output: step_L_output.txt. No
script change after the freeze.)

## Outcome: L1-L6 PASS
| | frozen | found |
|---|---|---|
| L1 | the spin-factor product is the cone's | squares in the cone; every cone point a square (miss 2e-15); Jordan identity (3e-14) |
| L2 | frame idempotents; eigenvalues 1, 0, 1/2 x 3; the 1/2-space is e1, e2, e3 | as frozen; dimension 3 |
| L3 | e_i o e_j = 1 or 0 | identity table |
| L4 | four cannot live on 2 components; on 4: V commutes with the axes, squares to -1, anticommutes with e4; +i and -i halves; e4 exchanges them | nothing on 2 components (dimension 0); all true on 4 |
| L5 | (p.e + m e4)^2 = (p.p + m^2) | miss 4e-15; energies +-sqrt(p.p + m^2), two of each |
| L6 | axes in the 1/2-space = k - 1; three need R^{1,4} | 1, 2, 3, 4, 5 for k = 2..6 |

## What this does
- S2 is no longer a separate starting statement. The cone of the object (T2625) has one
  product. Around a frame (T2565) its middle space has three directions (Lecture 2's
  1 + 3 + 1), and in that product each squares to the identity and different ones
  multiply to zero. With G-x (writes are sequential and associative; the order-blind part
  of doing two is the cone's product) "multiply to zero" means "opposite sign on
  reordering".
- Three axes because the object has five dimensions: 3 = 5 - 2 (L6). Step A's control
  found the imaginary unit exists for 3 axes and 7 and no other count up to 7; the
  geometry supplies 3.
- The frame direction is a FOURTH element with the same relations. It cannot fit on the
  two components of one site; it needs four, which are the two handed halves, and it is
  what exchanges them. Step F found "mass is the tie between the two handed halves" from
  the tick rule; here the tie is the frame direction itself. (T2; one reading.)
- L5 gives energy^2 = momentum^2 + mass^2 in three dimensions with mass: the gap
  "motion with mass in three dimensions" is closed at the level of the energy relation
  (Dirac 1928 in other words). A tick rule for it has not been built.
- The two halves of step H (same or opposite handedness between sites) are these halves.

## What it does not do
- G-x is an assumption. It is the bridge between "what can be recorded" (the cone's
  product, which is commutative) and "what is done in order" (the log).
- The frame is an input (T2565).
- It reads the middle space as record axes. It makes no colour claim (Lecture 5; the
  09-09 ruling).
- Known mathematics throughout; no new evidence from measurement.
