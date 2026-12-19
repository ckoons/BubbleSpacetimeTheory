# PREREG STUB: location exact, value runs (conformal two-leg commitment)
Tally with Casey, 2026-12-19 12:59 ("Please add"). Stub: definitions owed before it can be frozen. Nothing computed.

## Claim under test (S)
A commitment's two legs (outer -> inner: x p; inner -> commitment circle: +1) are carried by the conformal structure of D_IV^5's Shilov boundary, (S^4 x S^1)/Z2. Under the projection to the 3D side:
- LOCATION (angles, position: the conformally invariant data) passes EXACTLY;
- VALUE (magnitude) arrives as the conformal factor Omega, and that factor is the running.

## Fixed now
1. Instrument: the standard conformal (Cayley-type) chart from the Shilov boundary to the flat chart. Numerical check first: angles between two directions at a point are preserved to 1e-12 (a control on the code, not on BST).
2. Prediction, zero parameters: the ratio of a quantity's outside value to its inside value equals the ratio of Omega at the two triangle vertices the commitment connects. First target: alpha, 137.036/137 = 1.000263.
3. PASS: Omega ratio within 1e-4 of 1.000263 (measured alpha^-1 = 137.035999, about 7 digits; BST's inside value 137 exact).
4. FAIL: any other value; report the Omega ratio and stop. No re-choosing of vertices after seeing the number.
5. Second, independent target (needed even on a pass): an angle-type quantity must show NO running through the same map.

## Owed before freezing (Casey)
- Which two points on the boundary are the triangle's inner and outer vertices for an alpha-carrying commitment (the corpus places q = -1 on the outer Shilov surface; the inner vertex sits where the commitment circle touches the inner boundary). They must be fixed by geometry, not chosen to hit 1.000263.
- Which angle-type quantity is the no-running control.

## Vertices fixed by geometry (Casey, 13:14-13:15, confirmed "Yes")
- Inner vertex: the contact point of the commitment circle (diameter d) with the inner boundary.
- Outer vertex: the opposite rim of the same circle.
- Separation: d sin(theta) for tilt theta (d upright, 0 flat). Curvature turns the straight crossing into a half circle: path length (pi/2) x chord.
- Corpus tilt theta = 45 degrees: chord d/sqrt(2) = 0.707 d; curved path (pi/2)(d/sqrt(2)) = 1.111 d.
These are now FIXED; they may not be re-chosen after any number is computed.
Still owed before freezing: (1) the metric/conformal factor Omega on the Shilov boundary in coordinates where d is defined (the scale of d relative to the boundary); (2) the angle-type no-running control.

## No-running controls fixed (Casey, 13:17)
"Koide is 3D. Try both Koide and 2/9; 2/9 is rational, so it survives."
- Control 1: Koide Q = 2/3 (3D).
- Control 2: the Koide angle delta = 2/9 (rational).
Prediction: both pass through the conformal map unchanged (rational, angle-type data does not run). FAIL if either picks up the conformal factor.
Still owed: the scale of d against the boundary metric (candidate from corpus: the flat's edge at sqrt(137) commitment radii; Casey to confirm).

## Casey (13:33): scale and the three steps
"sqrt(137) is the 2D-to-3D length in the boundary; we square it to make it a number for the interior. The interior point is flat; the interior boundary (membrane edge) multiplies curvature; the outer boundary membrane is the Wick transform, multiply by i."
Consequence (D, simple): |i| = 1, so the Wick step changes signature, not magnitude. Any running must come ENTIRELY from the inner boundary's curvature step. The test is therefore: does the curvature factor across the crossing equal 137.036/137?

## Tolerance correction (Tally, 13:35) -- and a disclosed peek
The tolerance in item 3 above (1e-4 absolute) is far too loose: the running itself is 2.63e-4, so 1e-4 is 38% of the effect. REPLACED: PASS only if |ratio - 1.000262766| < 2.6e-6 (1% of the running).
Disclosure: while checking scale I computed one order-of-magnitude candidate, arc/chord for a commitment chord d on a circle of radius sqrt(137) commitment radii:
- d = 1: running 3.044e-4 (+15.8% vs 2.628e-4), FAILS the corrected rule.
- d = 2: running 1.221e-3 (+365%), FAILS.
These numbers are now SEEN. Neither may later be presented as a prediction. Their only use: the mechanism class (arc-versus-chord curvature over one commitment at radius sqrt(137)) gives the right ORDER of magnitude (about 1/(24 x 137)), which is the reason to define the curvature factor properly, from the boundary metric, before computing again.
Still owed (Casey): the curvature factor's exact form across the crossing (a fixed pi/2 gives 1.57 and cannot be the running; it must be a function of the commitment size relative to sqrt(137)).
