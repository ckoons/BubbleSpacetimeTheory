# PREREG R1: the curvature formulas of the March note, checked symbolically
(Frozen 2027-01-01 12:5x by the clock, Tally; commit time is authoritative. Nothing
below has been computed.)

## Casey 12:49 (verbatim)
"Rebuild"
(in answer to: boundary law as our equation with the March note as a claim to test, or
rebuild the March derivation?) So: the March derivation, notes/BST_Field_Equation.md,
is rebuilt link by link. Steps R1 to R5 (task list).

## What R1 checks
Sec. 3.1 of the March note: total space S^2 x S^1 with metric
  ds^2 = g_ab dx^a dx^b + r^2 (d theta + A_a dx^a)^2     (2 base coordinates + 1 fibre)
Sec. 3.2 claims:
  (i)  R_ab(total) = R_ab(S^2) - (r^2/2) F_ac F_b^c + nabla_a nabla_b ln r
  (ii) R_theta-theta(total) = -(r^2/4) F_ab F^ab - r Box r
and says (i) "encodes gravity" and (ii) "encodes electromagnetism".

## Method (frozen)
sympy. Coordinates (x, y, theta). Base metric g_ab = exp(2 s(x,y)) delta_ab (any 2D
metric can be put in this form locally). A = (A1(x,y), A2(x,y)), r = r(x,y), all
general functions. Compute the Ricci tensor of the 3D metric exactly. Compare:
- (ii) with the coordinate component R_theta-theta;
- (i) with the components along the horizontal directions e_a = d_a - A_a d_theta.
Differences simplified to zero or not.

## Frozen predictions (each can fail)
 P1. Formula (i) as written does NOT hold exactly. From memory of the standard
     result I expect the last term to be -(1/r) nabla_a nabla_b r, which equals
     -nabla_a nabla_b ln r - (nabla_a ln r)(nabla_b ln r): opposite sign and one more
     term. If (i) holds exactly, P1 fails and the note is right.
 P2. Formula (ii) as written does NOT hold exactly. I expect +(r^4/4) F_ab F^ab - r Box r:
     opposite sign and r^4 in place of r^2 on the first term. If (ii) holds, P2 fails.
 P3. In two base dimensions F_ac F_b^c = (1/2) F^2 g_ab and R_ab(S^2) = (R/2) g_ab
     exactly: both are pure multiples of the base metric. So the only part of R_ab(total)
     that is NOT a multiple of g_ab comes from the second derivatives of r.
 P4. The field F on a 2D base has ONE independent component (F_12).
Audit point, no computation: base 2 + fibre 1 = 3 dimensions; spacetime has 4. The map
Pi of Sec. 3.3 must supply the rest; the note names Pi and its output form but gives
no rule for it.

## Disclosure
P1 and P2 rest on my memory of textbook formulas, which may itself be wrong in a sign
or power; that is why the computation decides. Nothing here has been run.
