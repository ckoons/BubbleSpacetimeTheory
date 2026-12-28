# PREREG (FROZEN) — the axial strength with a first-order dressing; scored on FUTURE data only

Frozen 2026-12-28 ~11:50 CST, on Casey 11:46: "Let's say first order correction."
Supersedes the draft PREREG_DRAFT_axial_strength_NOT_FROZEN_2026-12-28.md (kept).

## Claim (primary)
The bare axial strength is 4/pi (corpus, March 2026; the fundamental of a unit square wave).
What is measured in neutron decay travels a leg and carries one first-order electromagnetic
dressing:
    lambda = (4/pi) (1 + alpha/pi) = 1.27620        spin weight 1 + 3 lambda^2 = 5.8861
This is the row Casey chose from the table shown to him at 11:37.

## Named alternatives, frozen alongside (gA_frozen_ladder_output.txt)
    H-bare    4/pi                         1.27324
    H-half    4/pi (1 + alpha/2pi)         1.27472
    H-eight   4/pi (one bend)^8            1.27592
    H-first   4/pi (1 + alpha/pi)          1.27620   PRIMARY

## Honest status against PRESENT data: NOT a test
All four were computed before freezing and their agreement with today's measurements is
known (average 1.2754 +- 0.0013; best single 1.27641 +- 0.00056). Eleven readings of this
number precede this file. Nothing here may be cited as confirmed by existing data.

## Disclosure on the coefficient
The textbook unit for a first-order electromagnetic correction is alpha/2pi, not alpha/pi.
I wrote alpha/pi in the table at 11:37 because it was the simplest form and because I had
seen that it fits; that is a fit-influenced choice of mine, not an argument of Casey's.
With alpha/2pi the value is 1.27472, which agrees with the average and misses the best
single measurement by 3 sigma. A possible reason for alpha/pi (one alpha/2pi on the way out
and one on the way back) is post hoc and is NOT adopted here. Casey may confirm the
coefficient or change it; any change before new data is to be logged as an amendment with
its reason.

## Scoring (tier 1, future)
Target: the first published determination of the ratio lambda = g_A/g_V from neutron decay,
after this date, with total uncertainty 0.0004 or better.
- PASS for the primary: within 2 sigma of 1.27620.
- The result also scores the alternatives; H-bare and H-half are separated from the primary
  by 7 and 4 such sigmas. H-eight differs from the primary by 0.0003 and will probably not
  be separated; say so if not.
- If the published value is dressed differently from the convention above (some analyses
  quote a strong-interaction-only value), compare like with like and state the conversion.
Failures are kept.

## AMENDMENT LOG
### 2026-12-28 11:49 — coefficient confirmed by Casey; first echo
Casey: "Assume one out and one back.. does the first echo have any impact?"
- Coefficient: alpha/pi stands, as one alpha/2pi out and one back. Logged honestly: this
  reason was given after the fit was known (I had named it as a possibility at 11:46). It
  is now the stated rule; it does not make the present agreement evidence.
- First echo (gA_first_echo_output.txt): if it enters as it does in the proton's mass, as
  (1 + alpha^2 / (2 sqrt 2)), the value moves from 1.276196 to 1.276220, a shift of 2.4e-5
  = 0.06 of the 0.0004 target error. No measurable impact. The second echo is 2e-9.
  The frozen primary stays 1.27620; "with first echo" = 1.27622 is recorded and cannot be
  told apart from it.
- Pattern, noted: bare, then alpha/pi (2.3e-3), then alpha^2/(2 sqrt 2) (1.9e-5), then
  (8/pi^2) alpha^4 (2.3e-9). The proton's mass has NO order-alpha term (one would move
  m_p/m_e by 4.3); the decay strength does. Consistent with 12-26: the proton's base sits,
  what travels is dressed.
