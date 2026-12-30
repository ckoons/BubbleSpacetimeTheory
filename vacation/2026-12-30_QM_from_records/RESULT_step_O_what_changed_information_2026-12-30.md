# RESULT step O: "what changed" as information; mutual information = the comparison of axes
(2026-12-30 21:14 by the clock, Tally. Prereg 88a53ebd frozen and pushed first. Output:
step_O_output.txt. No script change after the freeze.)

## Outcome: O1-O4 PASS
| | frozen | found |
|---|---|---|
| O1 | each site 1 bit; pair H(p); mutual information 2 - H(p) | miss 1e-15 over 3000 random p |
| O2 | answer known: exactly 2 bits | 2.0000 for the null and for a written word |
| O3 | per axis: 1 - h(q_i) | miss 6e-15 |
| O4 | nothing known: H = 2, mutual information 0 | 2.0000; 0 in total and on each axis |

## Casey's sentence (21:10) as an equation
(entropy of the question "what changed") + (mutual information between the two) = 2 bits.
The 2 is the two axes of step N. Before the answer: all entropy, no mutual information.
When the answer is in: no entropy, 2 bits of mutual information, 1 bit per axis compared.
A write moves information from the first term to the second. Axis by axis the mutual
information IS the comparison: 1 - h(odds that the two agree on that axis).

## Correction to the count I proposed at 21:07 (O5)
"Writes = entropy / ln 3" was too crude. The entropy of a write is the entropy of the
answer. ln 3 (1.585 bits) is the special case of three equally likely written answers
with the null excluded. With the null counted the ceiling is 2 bits.

## Found, not aimed at (T2; number on file since 12-19)
Three written answers equally likely, null excluded: mutual information per axis =
1 - h(1/3) = 0.0817 bits. That is the 12-19 gap between the shared label (1 bit) and the
one-mark pattern (0.9183 bits). Total: 2 - log2(3) = 0.4150 bits.
Free-neutron route odds (0.170, 0.277 x 3): H = 1.9733 bits (on file since 12-29),
mutual information 0.0267 bits: the decay's four routes are close to "nothing known".

## Not shown
Standard information theory on the pair. No new evidence from measurement.
