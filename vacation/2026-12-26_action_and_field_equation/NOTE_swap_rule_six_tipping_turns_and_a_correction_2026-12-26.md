# NOTE — the swap rule, the six tipping turns, and a correction to the five-direction table (2026-12-26 11:15)

Tally with Casey. Not corpus. Sections 1-3 are exact mathematics. Section 4 is a correction of
my previous note. Section 5 is post hoc and labelled.

## Casey (10:57, verbatim)
"So do you think for the swap rule both directions are used each swap or just one, we might
have two polarity swaps, note how the 6 matches the winding count so it might be how the 4D
and 5D knots are tied?"

## Output
```
1. The four ways three-quark swaps can act on two internal directions
   doublet rule, swap 1: eigenvalues [-1.  1.]  (one direction kept, one flipped; axis at 0 deg)
   doublet rule, swap 2: eigenvalues [-1.  1.]  (one direction kept, one flipped; axis at 60 deg)
   doublet rule, swap 3: eigenvalues [-1.  1.]  (one direction kept, one flipped; axis at 120 deg)
   two different swaps in a row = a rotation by 120 degrees (det +1)
   operations in all: 6  (3 flips + 2 rotations + identity)
   other rules: neither direction changes; one changes sign under every swap; both change sign under every swap (= a half-turn, and then two swaps = nothing)

2. The six turns that tip an internal axis into space
   under 3D rotations: l(l+1) = [np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0), np.float64(2.0)] -> two space-vectors
   under the internal turn: charges = [np.float64(-1.0), np.float64(-1.0), np.float64(-1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)] -> an internal doublet for each spatial direction
   so the six = (3 spatial) x (2 internal): the same type as the quark model's six vibration directions

3. The internal turn itself under a swap (a flip of one internal direction)
   flipped turn = -turn ? True -> odd under every swap
   count of directions: SO(5) has 10 turns; 3 are ordinary rotations; 6 tip an axis into space; 1 is the internal turn
```

## 1. One direction per swap
There are exactly four ways swaps of three identical things can act on two directions.
Only one treats the three quarks even-handedly and uses both directions: **each swap flips
one direction and keeps the other, and the three swaps flip along three lines 60° apart.**
- **Two swaps in a row are a rotation by 120°.** That is Casey's "two polarity swaps": two
  flips make a turn, not a flip.
- Six operations in all: three flips, two rotations, the identity. It is the symmetry of an
  equilateral triangle in the internal plane (the three quarks at 120°; compare the triangle
  touching three points of the commitment circle, 12-22).
- "Both directions flip every swap" is a half-turn of the internal plane; then two swaps do
  nothing and the three quarks cannot be told apart by it. It is allowed mathematically but
  carries no triangle.

## 2. Casey's six
The six turns that tip an internal axis into space (three for the 4D axis, three for the
centre axis; this morning's "4D wobble" and "5D precession") transform as
**(3 spatial) × (2 internal)**: each one has a spatial direction AND an internal polarity.
That is exactly the type of the standard quark model's six vibration directions (two
relative coordinates, three directions each, the pair mixed by swaps).
**So the 4D wobble and the 5D precession are the two relative vibrations, and the swap rule
of Section 1 is what ties them together.** That is "how the 4D and 5D knots are tied", as
mathematics.
Count: 10 turns = 3 ordinary rotations + 6 tipping turns + 1 internal turn.

## 3. The seventh
The one remaining turn rotates the two internal axes into each other. It is a scalar in
space (no angular momentum, parity unchanged) and it is **odd under every swap**.

## 4. Correction to the previous note (parity-mixed bands)
There I counted vibrations as 3 spatial **plus** 2 internal (a sum: 5). Casey's six is
3 **times** 2 (a product: 6). They are different structures, and the sum fails a test I
should have run before writing it up:
- The first excited band is complete in the listings: five nucleon-type and two Δ-type
  negative-parity states. That pattern is the signature of a vibration that is a
  space-vector AND a swap-doublet at once.
- In the sum, a negative-parity quantum is a space-vector only. If it is even under swaps the
  band would be two nucleon-type and three Δ-type states including a low Δ with spin 5/2
  (none is listed below 1900); if odd, two nucleon-type states only. Neither is what is
  listed, for any internal swap rule.
- **So the five-direction sum cannot be the vibration structure of the first band. The
  product can, and it is the standard one.** The "post hoc match" of the previous note's
  Section C stands only for its positive-parity half (below).
The count test of this morning is unaffected (it compared totals), but its reading changes:
"five" there was a scaling, and this note says the right native count for tipping
vibrations is six.

## 5. What survives, post hoc
Seven directions of vibration = six tipping (negative parity, space-vector × doublet) plus
one internal turn (positive parity, no angular momentum). The first band would then hold the
complete negative-parity set **and one positive-parity state type at about the same
height** — which is where N(1440) sits (501 above the proton against 581 and up).
- Sharp consequence of Section 3, stated before checking anything: because the internal
  turn is odd under swaps, its one-quantum state can be nucleon-type but **not** Δ-type.
  So if N(1440) is the internal turn, Δ(1600) is not its partner and must be something else.
  The standard reading makes them partners. That is a real difference and it is checkable
  against how the two decay; I have not looked.
- Seven = dim SO(5)/SO(3) = g. Noted, not leaned on.
- This gives no reduction in the number of states: with six tipping directions the count is
  the quark model's (plus the internal-turn states). So the "missing levels" are not
  explained by this structure. If there is a 3D cutoff it has to come from somewhere else:
  the tipping space is closed and curved (ten turns minus four, a finite space), not a flat
  six-dimensional one, and on a closed space high bands hold fewer states than on a flat
  one. That count is computable and is the natural next step.

## 6. Flags
- For Keeper/Cal: previous note Section B/C corrected here; please read the two together.
- Open for Casey: winding counts 6, 4, 2 (12-24). Here 6 = tipping turns. The 4 and the 2
  are not identified in this note.

## 7. Recorded, Casey 11:06 — the winding picture of confinement
"What I'm seeing is interesting, in 3D the confinement of quarks has one leg of each winding
going through a pole of each quark, and the return path through the center of the
configuration. That seems to me to show the center of the quark configuration exerts the
entire binding energy to all quarks and the single winding through each quark contribute 1/3,
this is the highly energetic highly curved environment and the gluons sort of feed off this
energy."

Tally's notes (looked up 11:07):
- This is the Y-junction picture, and lattice calculations support it: the three-quark
  binding energy grows with the minimal total length of three tubes meeting at one central
  point (Takahashi, Suganuma et al., arXiv hep-lat/0006005, 0204011, 0401001), with the same
  tension per leg as the single tube in a quark-antiquark pair. The alternative, tubes
  running pairwise between quarks, is disfavoured at long distance.
- The three legs of a minimal Y meet at 120°. The swap rule of Section 1 is a 120° triangle
  in the internal plane. Same triangle seen in space and inside; not shown to be the same
  object.
- Corpus: BST_BaryonCircuit_ContactIntegral.md (March) has a Z₃ baryon circuit with the
  three-point contact integral still open; T1945 has baryon number as a trefoil cycle count.
  Casey's "return path through the centre" is a statement about where that circuit closes.
- "Each winding contributes 1/3": with equal tension per leg and a symmetric arrangement
  each leg holds one third of the confining energy. Consistent; not a new number.

## 8. Recorded, Casey 11:11
"I see the center pulling the one string and that pulls all the quarks inward the inward force
is stronger than any one quark's outward pull but the center doesn't shorten it vibrates."

Tally's notes:
- Force balance at a three-leg junction (standard): each leg pulls with the same tension;
  at 120° any two legs together pull exactly as hard as the third (two legs at 120 deg against the third: 1.0000000000000002 x tension).
  So no single quark can drag the centre toward itself, and the centre's total pull (three
  legs) is three times what any one quark feels. That is Casey's sentence in numbers.
- Size, from the lattice tension 0.89 GeV/fm: tension per leg 1.426e+05 N = 14.5 tonnes-force; three legs 43.6.
- "Doesn't shorten": the tension of such a tube does not depend on its length (a string,
  not a spring), so pulling harder does not relax it; energy just grows with length.
- "It vibrates": the centre's own vibration is a separate degree of freedom from the six
  quark vibrations. Lattice work treats it as an excitation of the gluon field itself.
  Not yet placed in today's count of ten turns; candidate: the seventh (internal) turn.

## 9. Recorded, Casey 11:23 — sympathetic synchronisation
"I think the gluon field is energized by the vibrations like a sympathetic synchronization of
clocks. It's just adding energy to the gluon field sort of the ether dampening local
vibration."

Tally's check (a toy, not a model of the proton): three equal oscillators on one shared
support, with only the support able to lose energy.
```
three clocks on one beam: modes (decay rate, frequency, pattern of the three, motion of the beam)
   decay -0.000  freq 0.000  net pull on beam 1.500  beam moves 0.500
   decay -0.000  freq 1.000  net pull on beam 0.000  beam moves 0.000
   decay -0.000  freq 1.000  net pull on beam 0.000  beam moves 0.000
   decay  0.240  freq 0.000  net pull on beam 1.438  beam moves 0.507
   decay  0.680  freq 2.492  net pull on beam 0.178  beam moves 0.346
phases 0, 120, 240 degrees: net pull = 0.0
```
- **Two patterns never decay**: the ones whose pulls on the support cancel (for three, the
  120° patterns). They leave the support still, so nothing reaches the medium.
- **The pattern with all three in step shakes the support and is damped.** Its energy goes
  into the medium.
- The undamped pair is the swap-doublet of Section 1. So for each spatial direction, the two
  doublet vibrations survive and the in-step one feeds the field: 9 = 6 surviving + 3 damped,
  and the 6 are this morning's six.
- Reading for the listings, NOT checked: sharp lines should be patterns with no net pull on
  the centre; vibrations that pump the centre should be broad or absent. The lowest excited
  nucleon is usually read as an in-step (breathing) vibration and is, as far as I recall,
  much broader than its neighbours. Widths not looked up today.

## 10. Recorded, Casey 11:27-11:28 — collapse, string length, breaking
"I sort of wonder what keeps windings from collapsing, are they repulsive or something
interesting. I think the string length has an effect on the total energy a 3D particle can
'maintain'."
"Is string breaking similar to magnetic lines reconnecting?"

Tally's notes (standard physics; string-breaking distance looked up 11:29, Bali et al.,
arXiv hep-lat/0505012 and hep-lat/0512018):
```
balance of squeeze cost (hbar c / r) against string pull (sigma r), per leg:
   size r = sqrt(hbar c / sigma) = 0.471 fm;   energy at balance = 838 MeV (crude: ignores the short-range attraction and a constant)
string breaks at about 1.25 fm: energy stored in one string of that length = sigma x L = 1112 MeV
   in units of the corpus scale pi^5 m_e = 156.4 MeV: 7.11;  in proton masses: 1.19
```
- **What stops collapse is not repulsion; it is the cost of squeezing.** Confining a quark
  to a smaller region costs energy in inverse proportion to the size (Heisenberg). The string
  pulls in, the squeeze cost pushes back, and the balance sets the size: about 0.47 fm per
  leg from the lattice tension alone. Casey's "Heisenberg resolution" again.
- **String length caps the energy a hadron can hold.** A string breaks when it holds enough
  energy to make a new quark-antiquark pair. The lattice finds the breaking distance at
  about 1.25 fm, i.e. about 1.1 GeV stored per string. Above that an excited state falls
  apart into two hadrons instead of ringing. This is a concrete form of the "3D cutoff".
- **Breaking and reconnection.** Magnetic lines never end, so they can only swap partners.
  The standard strong-force string ends on quarks, so it "breaks" by making a new pair of
  ends. Seen from the ends it is a reconnection: one string becomes two. **In Casey's
  picture the windings are closed circuits (out through a quark, back through the centre),
  and a closed circuit cannot break; it can only pinch into two closed circuits. So in BST
  string breaking has to be reconnection.**

## 11. Recorded, Casey 12:05 — mirror opposites collapsing
"I suspect some 'turns' or exchanges don't occur and likely we have 3 in 3D with their mirror
opposites collapsing into one , like the electron going around the circle in two direction
being indecernable."

Tally's notes (exact statements; the last is this morning's result):
1. **Swaps.** The six operations of Section 1 fall into three kinds once mirror images are
   merged: the identity; a flip (the three flips are the same kind); a 120° rotation (the
   clockwise and anticlockwise ones are mirror images of each other).
2. **Tipping turns.** Under the internal turn the six carry charge +1 three times and −1
   three times (output of Section 2): they are three directions, each with the internal
   circle traversed one way or the other. Six real directions = three complex ones. The
   corpus already writes the spatial triple as ℂ³ (Lecture 9, V₁₂).
3. **"Some turns don't occur."** On the time circle the corpus has exactly this: only one
   sense occurs, because the clock's values are bounded below (Lecture 4; the derived
   "single-chirality positive-energy spectrum" of the state block). That is "absent", not
   "indiscernible": the two senses are distinguishable and one is missing.
4. **Limit, from this morning's frozen count:** reading the collapse as "only three vibration
   directions" is the rule P that was killed (the first excited band is complete, which needs
   both members of each mirror pair as vibrations). So for the three-quark vibrations both
   senses are present; they can be paired into three complex directions without changing the
   count of states.

## 12. Recorded, Casey 12:08 — handedness
"This is the 5D chirality, I think the 3D physics is probably one handed too ."

Tally's notes: "one-handed" can mean three different things, and they have different answers.
(a) Sense round the time circle: one only, for all physics (positive energy; corpus Lecture 4).
(b) Mirror reflection in space: the weak force is one-handed; the strong and electromagnetic
    forces are mirror-symmetric to high precision, and the corpus agrees (T1964: the strong
    force's mirror-breaking angle is zero; T1978 predicts a neutron electric dipole moment far
    below current bounds). This morning's count also needs both senses of each quark vibration.
(c) Matter versus antimatter: the universe's contents are one-handed (matter only).
So: yes for (a) and (c), yes for the weak force in (b), no for the strong force in (b).

## 13. Recorded, Casey 12:09 — the windings have a sense
"Note how windings find a quark in one direction and all share the center in another."

Tally's notes:
- That is an orientation: out through a quark, back through the centre, the same for all
  three. Reversing it (in through the quarks, out at the centre) is the antiparticle. In
  standard terms the three tubes of a proton all point the same way relative to the junction
  and those of an antiproton the other way.
- A spatial mirror does not reverse "out" and "in". So this sense is meaning (c) of Section 12
  (matter versus antimatter), not meaning (b). It lets the proton be one-handed as matter
  while the strong force stays mirror-symmetric in space.
- Link to Section 11: the two 120° rotations of the internal triangle are mirror opposites.
  One cyclic order is matter, the other antimatter; in bulk only one occurs.
- For Keeper: T1945 has baryon number as a trefoil count. A trefoil is a handed knot (its
  mirror image is a different knot) but reversing its direction gives the same knot. If the
  trefoil sat in ordinary space, a spatial mirror would change it, which the strong force's
  mirror symmetry forbids. So the trefoil's handedness has to be internal. Worth a sentence
  in that row.

## 14. Recorded, Casey 12:11 — the one-line summary
"We have 'chiral' loops crossing boundaries with constraints."
Tally's unpacking against today's notes: loops = closed windings (cannot break, only
reconnect); chiral = they carry a sense (one sense round the time circle; one cyclic order of
the internal triangle); crossing boundaries = each lift costs the same per node, and what
crosses is one-handed; constraints = whole turns, the half-turn identification, the swap rule.
