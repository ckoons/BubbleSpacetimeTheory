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
