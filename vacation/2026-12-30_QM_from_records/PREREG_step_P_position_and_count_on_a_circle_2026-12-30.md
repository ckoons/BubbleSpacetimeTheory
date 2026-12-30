# PREREG step P: position and count on a circle of N points; the Gauss sum as the bridge
(2026-12-30 21:24 by the clock, Tally. Casey 21:23: "Yes". Frozen and pushed before
computing.)

## Setting and its one assumption
P-a Position is a point on a circle (Casey 21:07: "The 4D 'point in a circle' is
    position") and the circle has a whole number N of places. What is written is a count
    (momentum per area). N is NOT fixed here; statements are for general N or prime p.
Two operations: the SHIFT (move one place round) and the CLOCK (multiply place j by the
j-th power of w, w = one N-th of a turn). The clock's eigen-labels are the count.

## Frozen statements
P1 clock x shift = w x shift x clock. For N = 2, w = -1: that is the reordering rule S2.
   So S2 is the two-place case of the position-count rule.
P2 The transform F (entries w^(jk)/sqrt N) turns the clock into the shift or its inverse
   and the shift into the clock or its inverse. A state with a definite count is spread
   evenly over all N places (odds 1/N each), and the reverse.
P3 Uncertainty, with no continuum: for every state, (entropy of position) + (entropy of
   count) >= log2 N bits. Equality for a definite place or a definite count.
   (Maassen-Uffink 1988.) Checked on random states for N = 2, 5, 7, 137.
P4 For prime p no square block of F has zero determinant; for N = 4 and 6 some do. So
   for prime p: (number of places a state occupies) + (number of counts it uses) >= p + 1
   (Chebotarev; Tao 2005). Checked exhaustively for p = 3, 5, 7.
P5 The bridge. For an odd prime p the trace of F is 1 when p = 1 mod 4 and i when
   p = 3 mod 4 (Gauss). With w replaced by w^a, (trace for a)/(trace for 1) is +1 or -1
   and equals "a is / is not a square mod p". From these, for odd primes p, q:
   (p a square mod q) x (q a square mod p) = -1 exactly when both are 3 mod 4: quadratic
   reciprocity. Checked for all odd primes below 150, including 137.
P6 F applied four times is the identity; its eigenvalues are 1, -1, i, -i only.
## Fail
Any of P1-P6 false to rounding.
## Disclosure
Known mathematics (Weyl 1927; Schwinger 1960; Gauss; Schur 1921). I expect a pass. No
unit of action comes out: the phase-space cell is one N-th of a turn, and N is open.
Structure only; nothing here bears on encryption.
