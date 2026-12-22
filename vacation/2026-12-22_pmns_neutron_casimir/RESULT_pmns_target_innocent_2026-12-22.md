# RESULT — item 8: the twist + cube diagonal give tri-bimaximal mixing; excluded in 2012, and the two
# surviving angles are both ~2 sigma too large

Prereg: `PREREG_pmns_target_innocent_2026-12-22.md` (committed before any data lookup).
Data: NuFIT 6.0, normal ordering, IC24 with SK (Esteban, Gonzalez-Garcia, Maltoni, Martinez-Soler,
Pinheiro, Schwetz, JHEP 12 (2024) 216). Script: `pmns_target_innocent.py`.

| rule | prediction | measured (NO) | result |
|---|---|---|---|
| R1 theta_23 = 45 deg (the twist) | 45.000 | 43.3 +1.0/-0.8 | +1.70 sigma — marginal (not PASS at 1 sigma, not FAIL at 3) |
| R2 sin^2 theta_12 = 1/3 (cube diagonal) | 35.264 deg | 33.68 +0.73/-0.70 | +2.17 sigma — marginal, leaning against |
| R3 theta_13 = 0 (unpacked) | 0 | 8.56 +- 0.11 | -78 sigma — known false; this IS the packed correction |
| R4 Tally's guessed knock-on | moves theta_12 UP to 35.72 deg | data sit BELOW 1/3 | WRONG DIRECTION (+2.80 sigma) |

## What this says

1. The leading pattern is tri-bimaximal (Harrison–Perkins–Scott 2002), disclosed in the prereg before the
   run. BST's geometry reaching it independently is of structural interest, but TBM is not new and was
   excluded by Daya Bay's theta_13 in 2012. So the twist + cube diagonal cannot be the whole story.
2. Both surviving angles are too LARGE, by 1.7 and 2.2 sigma, in the SAME direction. A common downward
   correction — not two unrelated misses — is what the data want. In Casey's language, the packed
   correction reduces both.
3. Tally's guessed correction (keeping the (1,1,1)/sqrt 3 column and restoring unitarity) moves theta_12 the
   wrong way. It is dead. Recorded because it was frozen in advance.
4. Parameter count, stated plainly: this does NOT give three angles from zero parameters. It gives two
   angles, each about 2 sigma off, and takes theta_13 from measurement. A referee would call that a
   near-miss on a known pattern, not a derivation.
5. Octant note: theta_23 = 45 deg is +1.70 sigma in the normal-ordering fit but -3.22 sigma against the
   inverted-ordering value (47.9 deg). BST predicts normal ordering (K1030), so the +1.70 is the relevant
   number. If JUNO confirms normal ordering AND the lower octant hardens, the twist rule is in trouble.

## Open question for the next freeze

What geometric object lowers BOTH theta_23 and theta_12 from their unpacked values, by roughly 1.7 deg and
1.6 deg, while putting 8.56 deg into theta_13? A single packing deformation, with one parameter, would be
the thing to freeze — and it must be stated before comparing.
