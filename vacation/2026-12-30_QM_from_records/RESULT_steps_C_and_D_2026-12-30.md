# RESULT: QM from records, steps C and D (2026-12-30, Tally)

Frozen first: PREREG_steps_C_and_D_2026-12-30.md (commit 7ae9ad68), then computed.
Script steps_C_D.py, output steps_C_D_output.txt. Nothing changed after the freeze. No
corpus number enters.

## STEP C — PASS
 C1  squared direction cosines over three perpendicular alternatives add to 1 for every
     orientation (20000 tried): 1.000000 to 1.000000.
 C2  the other rules tried do not: triangle 1.000 to 1.175; cos^4 0.333 to 1.000; |cos|
     1.003 to 1.732; squares with a small ripple 1.000 to 1.133. All rejected.
 C3  with only TWO alternatives the triangle rule also adds to one. So two alternatives do
     not force squares; three do. The triangle is the local-record rule of step B (S = 2).
 C4  for two two-valued records, the three squared pair-sums commute and their joint values
     are exactly 000, 011, 101, 110: the zero-parity three-unit words. No other word
     occurs.
 C5  the pair state with total zero carries the word 000.
Reading:
- Odds are squares because a commitment has THREE perpendicular alternatives and the odds
  must add to one however the three axes are turned. That is Pythagoras for direction
  cosines. The general theorem is Gleason's (1957); the tested rules are only an
  illustration of it.
- Casey's three-unit word with zero parity (12-20) is the joint record of two bits (two
  two-valued records): 011, 101, 110 each leave one axis at zero, the lost axis (12-24);
  000 is the unwritten word (12-30) and it is the state with total zero.
- Textbook identification of the four words: the pair of spin-halves emitted in neutron
  decay. Total zero = the no-axis route (17% of decays); total one, three axis states =
  the three axis routes (83%). The 12-28 "four routes = two bits" is the same statement.
- In the geometry-first corpus route the remark "dimension at least 3 because N_c = 3" was
  removed as decoration (Lecture 3), correctly, since that space is infinite. In the
  records-first route the three carries weight: one write has three alternatives, and with
  two the squares would not be forced (C3; Bell 1966).
Limits: C2 tests five rules, not all rules; the "for all rules" is Gleason's theorem,
borrowed. Non-contextuality (an alternative's odds do not depend on its companions) is an
assumption here, stated in the prereg as "one record, one meaning".

## STEP D — PASS; assumption B-ii of step B is removed
 D1  exactly ONE pair state has the same-axis records oppositely related on all three axes.
 D2  "the same on all three" is impossible: the three products can sum to at most 1, not 3.
 D3  for that state the correlation is minus the cosine of the angle, to 4e-16, and it has
     no second, third or fifth harmonic.
 D4  S = 2.828427 at 45 degree spacing.
Reading: error detection on every axis (P6) picks out one state; the algebra of step A and
the squares of step C then give a pure cosine. The "one wavelength = one harmonic" reading
of step B is no longer needed as an assumption. The unique state is the one carrying the
word 000 (C5): two sites are perfectly correlated when, taken together, they have written
nothing: a balanced ledger entry. D2 says the relation must be "opposite", never "same":
the sign is forced, as handedness was in step A.
Limit: D3 uses the standard average on the four-state pair; that is licensed by step C's
theorem (four alternatives, more than the three it needs).

## Where the build stands
Derived from Casey's principles with named borrowed theorems: complex amplitudes (A);
two-valued repeatable records that cannot all be sharp (A); squared odds (C); the cosine
correlation and 2 sqrt 2 (B, D). Assumptions carried: (A-i) an axis done twice is the
identity; (A-ii) all pairs of axes anticommute; non-contextuality (C).
Next: E (which outcome and when), F (the equation of motion), G (row-by-row comparison
with Spine Lecture 3).
