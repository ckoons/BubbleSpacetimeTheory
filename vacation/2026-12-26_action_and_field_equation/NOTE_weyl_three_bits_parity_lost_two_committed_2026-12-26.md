# NOTE: three bits, one lost, two committed (Casey 18:22) — the group check

Casey 18:22: "Well we lose the parity bi so we know the 2bits comitted"
Context: 12-23 addendum (the Weyl group of order 8 is three bits) and the open check
"two colours -> two bits". Output: weyl_three_bits_output.txt. Pure group theory; untunable.

## What is true
The Weyl group W(B_2) is the symmetry group of a square: 8 elements = 3 bits. Dropping one
bit means taking the kernel of a map onto one bit. Whichever bit is dropped, what remains
has exactly four states = two bits, and is a normal subgroup (so it does not depend on the
frame). Casey's count holds.

## What has to be decided: WHICH bit is "parity"
There are two natural candidates and they leave different things behind.
- Drop the SWAP bit (does the element exchange the two axes?): what remains is the two sign
  flips, (Z/2)^2. Four states as two independent yes/no bits. Orders 1,2,2,2.
- Drop the ORIENTATION bit (does it mirror?): what remains is the rotations of the square,
  Z/4. Four states as a four-step clock: quarter turns. Orders 1,2,4,4.
Both the swap and a single sign flip reverse orientation, so "the parity bit" does not pick
between them by itself.
Casey's own statements point both ways: "two colours as recorded bits" (independent bits)
and the commitment "recording quarter turns" (12-20) (the four-step clock).

## Facts that hold either way
- The centre of the group is {identity, both signs flipped}. Both signs flipped is the half
  turn. It lies in BOTH four-state subgroups. So the half turn is committed in either reading.
- There are exactly two elements of order 4: the quarter turn and its reverse.
- Four states = the contraction by 4 on the horn = the 4 in the area law (as 2^2).

## Status
The count (3 - 1 = 2) is confirmed. The identification of the bits with colours is NOT
shown: the sign flips come from the domain's root system, and nothing here ties them to
colour. The open check stays open, now sharpened to: independent bits or a four-step clock?

## Casey 18:34 — "The norm. Each dimension contracts to the previous. The norm is lost"
Tally's reading (flagged as a reading; standard algebra, nothing computed against data):
- On the group of the square the multiplicative norm is the determinant, +1 or -1. Losing it
  means keeping the elements of norm one: the rotations. That is the SECOND row of the table
  above: Z/4, the four-position dial of quarter turns.
- Same thing in number form: the four rotations are the units 1, i, -1, -i of the Gaussian
  integers, all of norm one; the eighth-order group is those four together with conjugation.
  The lost bit is conjugation (the mirror).
- "Each dimension contracts to the previous": the norm-one elements of the reals, the complex
  numbers and the quaternions are two points, the circle and the 3-sphere; the sphere is the
  3-sphere divided by the circle (the Hopf map). That is exactly the chain of tube
  cross-sections recorded at 13:26. The corpus's finite algebra is C + H + R (T2567): the
  same three number systems.
- So in this reading every step down keeps the phase and drops the size, and what is
  committed is a position on a dial, not two independent switches.

Consequences and tensions, stated not resolved:
- "Two colours as recorded bits" (independent) is not what this gives. Either the two colours
  are read off the dial's four positions, or that earlier statement needs revisiting.
- Dial steps: quarter turn = i, half turn = -1 = two steps. Casey 17:42 has the bend's half
  turn for two windings, so one winding = one quarter turn fits there. But then twelve
  windings = three full turns (1080 degrees), not the 720 of 13:43. Open.
