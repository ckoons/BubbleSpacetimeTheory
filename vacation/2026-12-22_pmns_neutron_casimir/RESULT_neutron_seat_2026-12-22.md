# RESULT — neutron seat: the magnetic ratio passes but is not new; n - p remains out of reach

Prereg: `PREREG_neutron_seat_2026-12-22.md` (committed before computing). Output: `neutron_seat_output.txt`.

| | prediction | measured | result |
|---|---|---|---|
| P1 mu_n / mu_p | -2/3 = -0.666667 | -0.684979 | -2.67% — **PASS** (threshold 5%) |
| P2 order-2 seat -> 2+1 winding split | 2+1 | neutron udd = 2+1 | consistent, but NOT discriminating |

## Honest weight

- **P1 passes and is worth almost nothing.** -2/3 is the standard SU(6) spin-flavour result, known since the
  1960s, and the 2.67% residual is the familiar QCD correction. BST's 120-degree three-winding structure
  reproducing it is internal consistency: it confirms BST's spin bookkeeping is not broken. It is not a
  discovery and must not be presented as one.
- **P2 is confirmed weak, as disclosed in advance.** The proton is also 2+1, so the order-2 cone point
  cannot be assigned to the neutron on this basis. The check shows only that a 2+1 split is consistent with
  the seat, not that the neutron occupies it.
- **n - p was declared out of scope before computing, and stays there.** Casey's rule fixes a POSITION (one
  proton radius above the boundary, on the diagonal); n - p is an ENERGY. No BST rule converts elevation
  into energy, so no number was produced. Inventing a cost function to land on 1.293 MeV would have been
  fitting. The corpus's (91/36) m_e = 1.2917 MeV (T2022, -0.13%) remains an identified ratio with no
  mechanism and was not re-scored.

## What would make the neutron seat a real test

An energy rule: what it costs a winding to sit one proton radius off the boundary without committing. Until
that exists, the egg-carton picture is geometry with no observable attached. Two candidates to freeze LATER,
neither computed tonight:
1. The elevation cost as the work against whatever holds the proton seated (needs the boundary's restoring
   force, which BST does not have).
2. A discriminating version of P2: find something the order-2 seat forbids that the order-3 seat allows.
   Spin, charge and the 2+1 split do not discriminate. Candidate: the precession Casey mentioned
   ("aligned but precessing") — if the order-2 seat implies a precession rate, that IS a number.

## Status

Item 3 closes as: one known result reproduced (no credit claimed), one weak consistency check, and the
headline target untouched for a stated structural reason.

## CORRECTION (19:44) — the energy rule exists; tonight's "out of scope" was Tally's error

Casey (19:40) pointed to recent work. `vacation/2026-12-14_arithmetic_boundary/PREREG_neutron_orientation_and_decay_2026-12-17.md`
already contains the rule tonight's prereg said BST lacked. Tonight's claim that "no BST rule converts
elevation into energy" is WITHDRAWN. Tally failed to search the corpus before freezing, which is the one
standing instruction on BST work.

What the Dec 17 prereg actually has:

- **Rule P-Delta (frozen 2026-12-17):** (m_n - m_p)/m_e = n_C x 1/2 = 5/2 — one half-winding per complex
  dimension of D_IV^5. Predicts 2.500 against the measured 2.53099: **-1.22%**, tier at most S.
  Casey's reason (09:58): the SMOOTH side of the committed neutron/proton makes the contact, so half of each
  dimension's winding presents to it. Still owed: why the unit is m_e.
  The residual 0.031 has NO rule; the fitted forms (5/2 + 1/32 - 5 alpha^2, 5/2 + 17 alpha/4) are post hoc
  and barred from adoption without a rule written first.
- **The decay picture matches what Casey restated tonight:** the neutron does not fit the hole and must
  orient in every dimension before it can commit; bound neutrons cannot precess freely so they do not
  align; the electron mediates the commitment circle that holds the hole open; the antineutrino is shed
  when the windings make contact. Sec. 9: decay = shedding mass windings pole to anti-pole, the shed amount
  being the continuous beta spectrum.
- **A real discriminating test is already frozen, with kill lines (Sec. 7, H_vib):** confinement frees
  rotational/vibrational motion so a trapped neutron aligns sooner (approx. 878 s); free flight suppresses
  those modes (approx. 888 s). Frozen predictions: NIST BL3 approx. 888 s; improved J-PARC approx. 888 s
  (this REVERSED the Dec 8 field-damping call); every trap type approx. 878 s; unconfined neutrons in space
  approx. 888 s. Kill lines: BL3 at 878; improved J-PARC at 878; any trap at 888; or a velocity trend inside
  the cold-thermal beam slices.
  Owed: the 1.13% +- 0.26% size from the geometry of the suppressed modes, BEFORE comparison.

So item 3's real state is better than tonight's write-up implies: one structural rule at -1.22%, and one
pre-registered falsifiable prediction awaiting data. Tonight's mu_n/mu_p PASS and the weak order-2 check
stand as recorded, and add little to it.
