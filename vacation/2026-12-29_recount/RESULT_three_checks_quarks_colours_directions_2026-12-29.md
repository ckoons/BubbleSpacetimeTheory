# RESULT: three checks on "colour = slot axis = lost direction" (2026-12-29, Tally)

Agreed with Casey 12:23. The checks and what would count were written in RECOUNT section 17
and pushed (commit 38f801f0) BEFORE anything was computed. Disclosure: between that push
and the run I worked out by reasoning what C2 and C3 would give; nothing in the statements
was changed. Script three_checks.py, output three_checks_output.txt. No number was fitted.

## C1. Does the slot split as one direction per descent step?  PASS
In the tube model (T2625) the five real directions are time and four of space. Choosing
the frame = time plus ONE space direction, the three-dimensional slot is exactly the three
OTHER space directions (computed: eigenvalues 0, 1/2 x3, 1; the slot has no time and no
chosen-direction component). The descent 5D -> 4D -> 3D -> 2D drops three space
directions, one per step, and what is left is the frame plane.
So N_c = n_C - rank reads: (directions at the top) - (directions of the bottom plane) =
number of steps down = 3. Weight: exact, but it is the corpus's own formula read as a
descent; any picture with three steps passes. Tier 2, count 1.
Note: the bottom plane here has one time and one space direction; Casey 12-24 called the
2D level Euclidean. The count does not depend on that.

## C2. Does A1 let exactly the length and the volume reach the boundary?  FAIL
A1 (Cal 2026-08-22): only K-types with lambda_2 = 0 have a boundary value. Computed:
  single axis   (1,0)          has a boundary value    (expected: none)
  length        (0,0) + (2,0)  has a boundary value    (as expected)
  volume        (1,1)          has NO boundary value   (expected: has one)
Two of three wrong. S2 as I stated it is dead. Cal's note already says the single triplet
sits inside a lambda_2 = 0 type, and that this is why the claim of geometric confinement
(T2523) was withdrawn. I should have read that note before writing S2.

Found in the same calculation (AFTER the fact; not what was frozen; tier 2, count 1,
no weight as a test):
- the volume of the three slot axes is the lowest type the boundary map rejects (Casimir 6,
  the smallest with lambda_2 > 0). Corpus seed line 156: "hadrons are bulk states (the
  proton is the first bulk state)". Three axes together = the first bulk state.
- in five dimensions the oriented volume of three directions and the oriented area of the
  remaining plane are the same object (computed: same type). Three quarks together = one
  oriented unit of the bottom plane's area. Casey 12-29: a proton holds a position (an
  area) on the 2D boundary.
- against this reading: the length (quark with antiquark) HAS a boundary value, yet such
  particles are hadrons, which the corpus calls bulk states. Unresolved.

## C3. Do the five real directions turn as the colour group's "five others"?  FAIL
Under the slot's rotations the five directions turn as 1 + 1 + 3. The colour group needs a
single five-fold piece (its eight are 3 + 5: confirmed, in the output with the values 2 and
6 printed in quarter units). So the missing five are NOT the five real directions under
these rotations. S3 fails, as the risk note in section 17 said it might. The count
8 = 3 + 5 stays in the index as a count only.

## Score
1 pass (low information), 2 fails. What survives: S1 (colour = slot axis = lost direction)
as a counting statement. What is dead: S2 as stated, S3. What is new and unweighed: the
volume = first bulk state = oriented area of the bottom plane.
For Cal: seed line 157 says two-row states are "coloured"; Cal's own note puts the single
triplet in a lambda_2 = 0 type. The two sentences do not agree as written.
