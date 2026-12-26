# PREREG — five-direction count of excited proton-like states (frozen 2026-12-26 10:45)

Tally, on Casey's go (10:37: "Counts will follow bst. Try 1. The central axis makes sense...
You need to test then derive 3D mode numbers").

## Disclosure before freezing
I know the particle listings approximately from memory. I expect the first band to be
complete (7 of 7) and the second band to have about 12 well-established states and about 18
counting weak ones. So this cannot be blind. It is frozen so that the counting conventions
cannot move after the lookup. Any result is labelled NOT BLIND.

## Reference counts (standard three-quark model, six vibrational directions)
Non-strange excited states: first band (negative parity) 5 nucleon-type + 2 Δ-type = 7;
second band (positive parity) 13 nucleon-type + 8 Δ-type = 21. Spatial states per band for
6, 5 and 3 directions: (6, 21), (5, 15), (3, 6).

## Rules compared
- Q (six directions): 7 and 21.
- S (five directions, scaled): 7 × 5/6 = 5.8 and 21 × 15/21 = 15.
- P (only the three spatial directions visible in 3D): 7 × 3/6 = 3.5 and 21 × 6/21 = 6.
Stated limit: the scaling is NOT derived. How five-direction spatial states combine with spin
and flavour is undefined, so S and P are count hypotheses, "identified" at best if they pass.
Also stated: the direction 3D lacks cannot be one of the three spatial ones (that would break
rotation symmetry and split a spin multiplet); Casey's centre axis is not spatial, so the
five are read as three spatial plus two internal.

## Counting conventions (fixed)
- Source: Particle Data Group listings of N and Δ resonances with star ratings, looked up
  after this commit.
- First band: negative parity, nominal mass below 1800 MeV.
- Second band: positive parity, excluding the ground states N(939) and Δ(1232), spin up to
  7/2, nominal mass up to and including 2100 MeV.
- Primary count: three- and four-star states. Sensitivity line: all ratings.

## Decision
- First band cannot separate S (5.8) from Q (7) with whole numbers; it can only kill P.
  P is killed if the primary count is 6 or 7.
- Second band decides, on the primary count: 19 or more → Q; 11 to 18 → S; 10 or fewer → P.
- If the all-ratings count lands in a different bin from the primary, the verdict is
  "undecided between those two", not a pass.
- No second cut, no re-binning after the lookup.
