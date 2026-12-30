# PREREG step I: one object in two directions
(2026-12-30 19:10, Tally. Casey 19:01, verbatim: "I agree, the question you pose is of one
object in two directions." Frozen before computing.)

## The object and the two directions
The pair's four-state space (step H). Direction S ("sites"): two legs, one per site.
Direction A ("axes"): three legs, one per axis; leg i carries the joint record on axis i
(bit 1 = same). In direction A a state is a three-leg tensor on the words 000, 011, 101, 110.
The 19:05 test as I worded it ("is the cost the same?") was too loose: cost belongs to a
state seen in a direction. Sharpened below.

## Frozen statements
I1 (direction A, by word count) For a tensor on the four words, the standard invariant
   (Cayley's) equals 4 x the product of the four coefficients. So: four words present =
   the shared-label class (the 12-19 unit); exactly three = the one-mark class (W); two =
   one bit shared between two axes only; one = nothing shared.
I2 (complementarity) Each single word, seen in direction S, is a fully shared bit between
   the sites (each site alone is an even mixture). So nothing is unshared in both
   directions: unshared among axes means fully shared between sites.
I3 (direction S unshared, seen in A) For a state that is unshared between sites, with
   spin directions a and b: weight on the null word 000 is (1 - a.b)/4.
I4 If both sites are in the SAME state along direction m: the null word is absent, and the
   word whose odd axis is k has weight (1 - m_k^2)/2. So: along an axis, two words; any
   other direction, exactly three words (the one-mark pattern); equal thirds exactly when
   m is a diagonal of the three axes (the direction from which the axes look like the
   triangle).
## Reading if these pass (tier 2, not a test)
Casey's three written states with the null unwritten = two sites pointed the same way;
equal weights = pointed along the diagonal. Costs on file: shared label on the unit
triangle 1.5 bits (cited 12-20, not recomputed); a shared bit between two sites costs
their distance x 1 bit.
## Fail
Any of I1-I4 false to rounding.
## Disclosure
I worked these out by hand before freezing; no computed number seen. Standard algebra
once step H is granted; adds no evidence from measurement.
