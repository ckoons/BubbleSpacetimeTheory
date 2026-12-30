# PREREG step Q: the edge of the object: one degree of freedom lost, a 2D disc left
(2026-12-30 21:44 by the clock, Tally. Frozen and pushed before computing.)

## Casey 21:43 (verbatim)
"When a 'black hole' collapses it loses 1 degree of freedom. The 'boundary' is the 'event
horizon' where the 2D area is written. Same forvD_IV^5"

## What is checked
Whether the object's own edge has that structure. Object: the Lie ball in C^5,
{ z : |z|^2 < 1 and 1 - 2|z|^2 + |z.z|^2 > 0 } (corpus T2328), z.z the plain (not
conjugated) product.

## Frozen statements (worked by hand; nothing computed yet)
Q1 Every point has two radial values, 1 > s1 >= s2 >= 0 inside, with
   1 - 2|z|^2 + |z.z|^2 = (1 - s1^2)(1 - s2^2). The edge is s1 = 1: exactly ONE of the two
   is pinned. (Casey: loses 1 degree of freedom.) Both pinned = the record boundary of
   T2555.
Q2 Through each edge point with s2 < 1 runs a flat DISC lying wholly in the edge:
   z = e + w e*, |w| < 1, where e.e = 0, |e|^2 = 1/2 and e* is the conjugate. A disc has
   2 real dimensions. (Casey: where the 2D area is written.) Its rim |w| = 1 lies on the
   record boundary: a circle.
Q3 Around such an e the five directions split 1 + 3 + 1: e itself, three across, and e*
   (the disc's own direction). Weights 1, 1/2 (three times), 0.
Q4 Counting: the edge has 9 real dimensions = 7 (the family of discs) + 2 (the disc).
## Fail
Any of Q1-Q4 false to rounding.
## Disclosure
Standard structure of this domain (boundary components; Wolf, Koranyi-Wolf, Loos). I
expect a pass. What it can show: the object's edge has the structure Casey names. What
it cannot show: that a physical horizon IS such a disc; that is Casey's identification.
My torus candidate of 21:36 is superseded if Q2 holds (the disc and its rim circle).
