# PREREG (frozen before any computation): QM from records, steps A and B (2026-12-30, Tally)

Casey 14:40: "Ok, earlier models and limited context needs to be questioned. Let's rederive
QM from bst first principles." Casey's direction on where to start (14:4x, verbatim):
"Start with comittment, how writing records 'is the measurement' and how correlations are
processed by the information recorded being written to the log." Order of the rest: Tally's
choice. Method: fix the result wanted, build bottom-up as a demonstration; every borrowed
theorem named; the corpus Lecture 3 is a claim to compare against at the end, not an input.

## Principles used (Casey's, with dates)
 P1  A commitment writes a record; one tick each (corpus T1922; 12-28).
 P2  A record reads the same twice (corpus T2543: a record is an idempotent).
 P3  Per axis the record is two-valued: shifted or not (12-29 14:06).
 P4  Handedness is a constant: which of two channels leads is fixed (12-27). In the
     quadrature-encoder picture on file (12-27) that means order matters: A then B is one
     step forward, B then A one step back.
 P5  There are three axes (12-29 14:51); the third is the one normal to the area (12-24).
 P6  Everything recorded carries error detection (12-30 14:04): two sites comparing the
     SAME axis agree every time.
 P7  The wave is capped at one wavelength per commitment area (12-29 14:17).

## STEP A — writing a record is a measurement, and where the imaginary unit comes from
Formal statement of P3 + P4 + P5: three operations e1, e2, e3 with e_i e_i = 1 (P2, P3) and
e_i e_j = - e_j e_i for different axes (P4). ASSUMPTIONS flagged: (A-i) the square is +1,
not -1; (A-ii) all three pairs anticommute, not only the two area axes.
To be shown by computation in a matrix representation:
 A1  the products of the three generate exactly 8 independent elements (1; 3 single; 3
     pairs; 1 triple);
 A2  the triple V = e1 e2 e3 commutes with every e_i and V V = -1;
 A3  each pair equals V times the remaining axis (e1 e2 = V e3, cyclic): the area element
     is "V times the normal";
 A4  (1 + e_i)/2 and (1 - e_i)/2 are idempotent and exclusive: a repeatable two-valued
     record;
 A5  for any unit state, <e1>^2 + <e2>^2 + <e3>^2 = 1: no two axes are sharp together.
FAIL if A2 fails (no central square root of -1: no complex amplitudes from these
principles).
Controls (decide whether the result is special to three axes and to "order matters"):
 C1  commuting axes instead of P4: does the triple still square to -1?
 C2  the same construction with n = 2, 4, 5, 6, 7 axes: for which n is the product of all
     axes central AND of square -1?
Borrowed mathematics to be named in the result: Clifford algebras (Clifford 1878); the
identification of the unit volume element with the imaginary unit of spin (Hestenes 1966).

## STEP B — correlations between two sites' records
Two sites each write a two-valued record about an axis; their axes differ by an angle t.
E(t) = (fraction agreeing) - (fraction disagreeing). Combination tested (CHSH):
S = E(a,b) + E(a,b') + E(a',b) - E(a',b').
 B1  Local sign records (each site reads the sign of a shared direction along its own
     axis; Bell's 1964 example): compute E(t) and the largest S over all angle choices.
     Expected by the textbook: a triangle wave and S = 2.
 B2  P6 + P7 as a formal rule: E depends only on t, E(0) = 1 (P6), and E is a SINGLE
     harmonic (P7): E(t) = cos t. Compute the largest S and the angles that give it.
     Expected by the textbook: 2 sqrt 2 at 45 degree spacing (Tsirelson 1980).
 B3  Necessity of the single harmonic: E(t) = (1 - b) cos t + b cos 3t (still E(0) = 1).
     Compute the largest S for b from -0.2 to +0.2.
 B4  The fundamental coefficient of B1's triangle wave.
What can fail here is not the arithmetic but the claim that P6 and P7 are the right formal
reading of Casey's principles; that is stated as the open assumption (B-i, B-ii).
Borrowed results to be named: Bell 1964; Clauser, Horne, Shimony, Holt 1969; Tsirelson
1980; information causality (Pawlowski et al. 2009), which derives the same bound from a
limit on recorded information.
Nothing in this file has been computed. No number of the corpus enters either step.
