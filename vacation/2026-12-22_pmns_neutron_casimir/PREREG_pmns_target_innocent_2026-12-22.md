# PREREG — item 8: PMNS angles from the twist and the cube diagonal, target-innocent

Frozen 2026-12-22 13:05 CST. Casey: "Yes run target innocent" — i.e. ignore BST's existing PMNS rows
(tier I or worse, solar superseded) and derive from yesterday's geometry alone. Written before looking up
any current global fit.

## Disclosures (made BEFORE the run, not after)

1. Tally recognises on sight that rules R1-R3 below are the tri-bimaximal (TBM) pattern of Harrison,
   Perkins and Scott (2002), and that TBM was excluded when Daya Bay measured theta_13 nonzero in 2012.
   So this is NOT a blind prediction of the leading pattern. What it tests is whether BST's own geometry
   lands on TBM independently, and what size the "packed" correction must then have.
2. Tally knows the measured angles only approximately from training (roughly: solar ~33 deg, reactor
   ~8.5 deg, atmospheric ~42-49 deg with an unresolved octant). Exact comparison values will be looked up
   AFTER this file is committed.

## Rules (from 2026-12-21 geometry, no fitting)

- R1 (atmospheric): theta_23 = 45 deg exactly. Source: Casey's 45 deg twist of the commitment circle
  against the boundary (dated 2026-12-14), the same angle that gives the light cone and the Koide amplitude.
- R2 (solar): sin^2 theta_12 = 1/3, i.e. theta_12 = arcsin(1/sqrt 3) = 35.264 deg. Source: the angle between
  the cube diagonal (1,1,1) and a coordinate axis — the same (1,1,1) the Koide vector is measured against,
  and the three R/G/B substrate axes of the Dec 11 note.
- R3 (reactor, leading order): theta_13 = 0. Source: with the three positions sharing equally (unpacked
  circle flow), no third mixing survives.
- R4 (the correction): theta_13 is NOT zero in nature; the deviation is the "packed" correction. Its size is
  a measured input here, not a prediction. What IS predicted: the SIGN and STRUCTURE of the knock-on shifts,
  namely that theta_12 must fall BELOW 35.264 deg once theta_13 is switched on, because the unitarity of the
  first row forces sin^2 theta_12 -> (1/3)/cos^2 theta_13 ... reported as computed, not asserted here.

## Scoring (fixed now)

- S1: |theta_23 - 45 deg| within the measured 1 sigma -> PASS for R1; outside 3 sigma -> FAIL.
- S2: sin^2 theta_12 against 1/3 at 1 sigma -> PASS; outside 3 sigma -> FAIL.
- S3: R3 is known false (theta_13 != 0). Report by how many sigma, as the size of the packed correction.
- S4: the parameter count. TBM has 0 free parameters for 3 angles; with the correction it has 1 (theta_13).
  State plainly whether BST does better than "zero parameters for two of three angles".
