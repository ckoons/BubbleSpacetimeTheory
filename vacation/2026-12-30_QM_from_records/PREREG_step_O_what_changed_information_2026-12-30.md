# PREREG step O: "what changed" as information; mutual information = the comparison of axes
(2026-12-30 21:11 by the clock, Tally. Frozen and pushed before computing.)

## Casey 21:10 (verbatim)
"Look a basic information theory, the substrate has a question 'what changed', the
unlikely answer is 'something when you compare axis', that creates an entropy bit, the
mutual information is 'the comparison of axis'"

## Setting
The pair, with the answer to "what changed" being one of the four words (null, or one of
three written), with probabilities p = (p0, p1, p2, p3). Entropy H(p) in bits.

## Frozen statements (worked by hand; nothing computed yet)
O1 Each site alone carries exactly 1 bit, whatever p is. The pair carries H(p). So the
   mutual information between the two sites is 2 - H(p) bits:
   (entropy of the question) + (mutual information) = 2, always.
O2 When the answer is known (one word), the mutual information is exactly 2 bits: the two
   independent axis comparisons (step N: a record registers on two axes; the third is
   parity).
O3 Axis by axis: the ordinary (classical) mutual information between the two sites'
   records on axis i is 1 - h(q_i) bits, q_i the probability that the sites agree on that
   axis, h the two-outcome entropy. Certain comparison: 1 bit. Even odds: 0.
O4 Nothing known (all four words equally likely): H = 2, mutual information 0 on every
   axis and in total.
O5 Consequence for the count of 21:07: the entropy of a write is H of the answer, not a
   flat ln 3. ln 3 (1.585 bits) is its value when the three written answers are equally
   likely and the null is excluded.
## Fail
O1-O4 false to rounding.
## Disclosure
Standard information theory on the pair (the four words are the Bell states). I expect a
pass.
