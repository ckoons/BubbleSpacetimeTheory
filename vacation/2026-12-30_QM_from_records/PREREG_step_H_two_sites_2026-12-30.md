# PREREG step H: how two sites combine, without assuming the product rule
(2026-12-30 18:45, Tally. Casey 18:40: "Yes please". Frozen before any number is computed.)

## What is being replaced
Steps C4, D and E combined two sites by the standard product (Lecture 3 rule 7). Step G
listed that as the build's weakest assumption.

## What is used instead (three statements, none of them the product rule)
H-1 Each site alone is step A: three two-valued axes, each done twice is the identity,
    different axes anticommute.
H-2 Writes at different sites can be entered in the log in either order with the same
    result (step E2). So an axis at one site commutes with an axis at the other.
H-3 Handedness is one constant (Casey: decided in 5D). So the ordered product of the three
    axes is the SAME element at both sites.
The calculation uses real matrices only (16 by 16). No complex numbers and no product of
state spaces is put in.

## Frozen statements
H1 The six axes generate 64 independent elements.
H2 The ordered triple product at each site (V1, V2) commutes with everything and squares
   to minus one. Z = V1 V2 squares to plus one and splits the space into two equal halves:
   Z = -1 (same handedness, H-3) and Z = +1 (opposite handedness).
H3 In the same-handed half the pair has 4 complex dimensions (8 real, with V as the
   imaginary unit): 2 x 2, the product rule's count.
H4 Joint records J_i = (axis i at site 1)(axis i at site 2) commute, and their product is
   Z. In the same-handed half the allowed sign patterns are exactly those with product
   minus one: (-,-,-), (-,+,+), (+,-,+), (+,+,-). One state each. With bit 1 = "same",
   these are the words 000, 011, 101, 110.
H5 "Opposite on all three axes" is one state. For it, the average of (record along a at
   site 1)(record along b at site 2) is minus the cosine of the angle between a and b, each
   site alone averages zero, and the four-setting sum is 2.8284.
   (As in steps A5 and D, "average" is the standard one: the squares rule is used, not
   re-derived here.)
## Controls (frozen)
K1 Opposite-handed half (H-3 dropped): "same on all three" is the unique state, "opposite
   on all three" is impossible, and the average is PLUS the cosine.
K2 H-2 dropped (axes at different sites anticommute instead): no central triple product,
   and writes at different sites do not commute (the order of log entries would matter).
## Fail
Any of H1-H5 false. In particular: a same-handed pair space that is not 4 complex
dimensions, more or fewer than one all-opposite state, or an average that is not minus the
cosine to rounding.
## Disclosure
This is textbook algebra (two commuting copies of the 2 by 2 complex matrices over the
reals split into two blocks). I expect H1-H5 and K1-K2 to pass; no number here is new to
me. The value, if it passes, is that rule 7 is replaced by H-2 and H-3, which are
statements already in the build. Tier 1 as a check; it adds no new evidence from
measurement.
