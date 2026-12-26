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

## Casey 18:36 — "Two colors are two bits."  CORRECTION of my 18:34 reading
Two independent bits is the FIRST row of the table: the two sign flips, (Z/2)^2. Inside this
group that is what remains only when the lost bit is the SWAP. So my reading of "the norm"
as the determinant (which leaves the quarter-turn dial) was wrong for Casey's picture.

Reading that makes both of Casey's sentences true together:
- In the field sense a norm is an element times its swapped partner (its conjugate). The swap
  is what the norm is built from. Lose the swap and the norm can no longer be formed: "the
  norm is lost". The lost bit is the swap = the frame swap of 12-23 (it generates the
  boundary's loop and reverses orientation) = Casey's leading axis / parity bit.
- What remains: two sign flips, one per axis, independent. Four states: none, A, B, both.
  "Two colours are two bits."
- This is the 12-23 addendum's split (one swap bit, two sign bits) with the roles now named
  by Casey. Consistent with it; no change to the group facts above.

What follows, group facts:
- "Both flipped" is the half turn, the centre. Still committed.
- The quarter turn is NOT among the committed states: it is a swap times one sign flip, so it
  needs the lost bit. In this reading a quarter turn is a transition (it uses the frame
  swap, which Casey identifies with the W), not a record. Casey's 12-20 "recording quarter
  turns" should be re-read in that light; to confirm with him.
- One winding = one sign flip, two windings = both = half turn: fits 17:42 (the bend's half
  turn for two windings). Flips undo themselves in pairs, so the 1080-versus-720 tension at
  18:34 came from treating windings as dial steps and is withdrawn with that reading.

Still not shown: that the two sign flips ARE colours. Colour is imported in the corpus
(T2567: SU(3) not derived). The identification is Casey's; the count agrees.

## Casey 18:38 — "Look at the phase based on the value of the two 'colors'."
Output: two_colour_phase_output.txt. Elementary; nothing fitted, nothing compared with data.
Write the two bits as signs A, B and read them as one complex number A + iB:
  (+,+) 45 deg | (-,+) 135 deg | (-,-) 225 deg | (+,-) 315 deg; modulus sqrt(2); norm 2.
- The four committed states sit at 45 degrees plus quarter turns. The 45 degree offset is
  forced: no state lies on an axis.
- Flipping ONE colour moves the phase by a quarter turn; flipping BOTH by a half turn.
  So the record does change by quarter turns in phase (Casey 12-20), even though the quarter
  turn as a group element needs the lost swap. Both statements stand; my 18:36 "re-read"
  remark is resolved this way.
- Going once round, the flips alternate A, B, A, B: one bit changes per step (a Gray code).
  Four flips = one full turn of phase; eight = 720 degrees.
- Modulus sqrt(2), norm 2. Post hoc resonances with today, counts only: the 45 degree twist;
  the height sqrt(2); the dome's 135 + 2. The 5D step (two windings = two flips) is a half
  turn, as in the bend. NOT claimed as derivations.
- In number terms the four states are the unit multiples of 1 + i, the Gaussian prime of
  norm 2. The "lost norm" is that 2.
