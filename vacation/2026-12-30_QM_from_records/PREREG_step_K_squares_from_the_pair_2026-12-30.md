# PREREG step K: the squares rule from the pair's symmetry and the log (Zurek's route)
(2026-12-30 19:55, Tally. Casey 19:51: "Yes please". Frozen before computing.)

## Aim
Replace A1 (odds do not depend on an alternative's companions) and A2 (the comparator's
threshold equals the squared overlap) of FINAL v1.0. The argument is Zurek's (2003, 2005).
What is checked here is that every fact it uses is already in the build.

## Exactly what is assumed (frozen so nothing hides)
Z1 Records at a site have definite odds, and those odds depend only on the state.
   (A state is named by what is sharp in it, so a state and its negative are one state.)
Z2 An operation done at other sites does not change the odds at this site. (S5; step E.)
Z3 A sharp record is certain. (S2: done twice gives the same.)
Z4 Odds of exclusive records add, and total one.
Z5 Odds vary without jumps as the state varies (needed only for weights that are not
   fractions).
Z6 Extra sites are available, and several sites combine as two do (checked in K1).
NOT assumed: any formula for odds; A1; A2; Gleason.
Critics (Barnum 2003; Schlosshauer and Fine 2005; Mohrhoff 2004) say the weight is in Z1.
That is recorded here as the price.

## The argument
(i) In the opposite pair, a half turn at site 1 that exchanges the two records along an
axis is undone by a half turn at site 2. Site 2's records are untouched by the first
(Z2), and the two sites' records are tied with certainty (Z3). So the exchanged record
has the odds the other had; undoing at site 2 changes nothing at site 1 (Z2) and returns
the state (Z1). Hence equal odds: 1/2 each.
(ii) Unequal weights: with amplitudes sqrt(m/N) and sqrt((N-m)/N), an operation on OTHER
sites alone splits the first case into m and the second into N-m equal, exclusive pieces.
By (i) extended to N pieces each has odds 1/N; adding (Z4): m/N, the square of the
amplitude. The operations allowed keep the sum of squares (a fact of the algebra, step A:
the axes are rotations), which is why equal pieces carry amplitudes 1/sqrt(N).

## Frozen checks
K1 Three and four sites with H-2 and H-3 (real matrices): the one-handed part has 8 and
   16 complex dimensions, with 128 and 512 independent elements (the full matrix algebra).
K2 Opposite pair, random axis a and b perpendicular to it: the half turn about b reverses
   the record along a; half turns about b at both sites return the same state (overlap 1);
   the joint record along a is sharp.
K3 Splitting, for (m, N) = (1,3), (1,4), (1,5), (2,5), (3,7): the splitting operation is
   the identity on site 1; the result has N equal weights 1/N between (site 1 + counter)
   and the rest; every exchange of two pieces on one side is undone on the other
   (overlap 1).
K4 Control: with unequal amplitudes a0, a1 the best possible undoing at site 2 reaches
   overlap 2 a0 a1, below 1 unless equal. Unshared pair: the same formula with one
   amplitude zero gives 0. So sharing with equal weights is what forces equal odds.
K5 Arithmetic control at (1,3): this route gives 1/3; "plain size" would give 0.414 and
   "fourth power" 0.200. Only the square agrees.
## Fail
Any of K1-K4 false to rounding.
## Disclosure
A known theorem; I expect every check to pass. No number here is new. If it passes, the
build trades A1 and A2 for Z1, Z4, Z5 (Z2, Z3, Z6 are already in it). Whether that trade
is an improvement is Casey's judgment, not a computed result.
