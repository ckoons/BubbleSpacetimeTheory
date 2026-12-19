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
