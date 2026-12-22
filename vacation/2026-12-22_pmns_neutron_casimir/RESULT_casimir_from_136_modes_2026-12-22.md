# RESULT — the finite 136-mode Casimir: a POSITIVE residue of N/4, opposite in sign to standard practice

Prereg: `PREREG_casimir_from_136_modes_2026-12-22.md` (committed before the computation).
Output: `casimir_136_modes_output.txt`. Tier S.

## What came out

| quantity | value |
|---|---|
| finite zero-point sum, (1/2) sum_{n=1..136} n | 4658 E_c |
| continuum counterpart, (1/2) int_0^136 n dn | 4624 E_c |
| **residue (the Casimir term)** | **+34 E_c = N/4** |

The residue is exactly N/4, the first Euler-Maclaurin boundary term (disclosed in the prereg as already
seen). Its SIGN is the result: **positive, hence repulsive**.

## P1 (sign) — the substantive finding

Standard practice replaces the divergent sum by zeta(-1) = -1/12, giving -0.0417 E_c: **attractive**. BST's
finite 136-mode sum gives **+34 E_c: repulsive**. The two differ in sign, not merely in magnitude. That is a
real, checkable consequence of refusing the regularization, and it is the kind of statement Casey's
finite-field position predicts.

In the MIT bag convention E_0 = -Z_0/R, a positive residue means **Z_0 < 0**, opposite to the fitted
phenomenological Z_0 = +1.84.

Scored against Milton (`Zero-Point Energy in Bag Models`), who computed the gluon Casimir energy from first
principles and found it "smaller than, and of opposite sign to" the phenomenological value, and
"quite incompatible with" it. **BST's sign agrees with the first-principles calculation and disagrees with
the fit.** P1 PASSES against Milton.

Honest weight: this is one bit of information (a sign), and the field already knew the first-principles sign
disagrees with the fit. BST reproducing the known disagreement is a consistency check, not a discovery. What
would be new is BST explaining WHY the fit wants the other sign - and that is unaddressed.

## P2 (magnitude) — not scorable yet

The residue is 34 E_c. Turning that into a dimensionless Z_0 needs E_c in units of 1/R, i.e. the commitment
energy against the bag radius. That relation is not fixed, so no number is claimed. Recorded: 34 = N/4 = 136/4
= 2 C_2 + ... (no BST reading attempted; the quarter comes from Euler-Maclaurin, not from BST).

## P3 (light vs heavy) — FAILS as stated, and the near-miss is disclosed

The fitted ratio is Z_0(light)/Z_0(heavy) = 1.84/1.08 = 1.704. With a residue proportional to N, that needs
N_heavy = 136/1.704 = 79.8. Tally noted while computing that 80 = 2^4 * n_C; that is post hoc, uses no
mechanism, and is NOT offered as a result. No BST rule says heavy quarks see 80 modes. P3 is unaddressed.

## Status

- P1 (sign): PASS against the first-principles calculation, FAIL against the phenomenological fit. The
  sign is BST's actual prediction and it is falsifiable: a rigorous bag Casimir computation with the
  phenomenological sign would kill it.
- P2: needs E_c in units of 1/R before it is a number.
- P3: open; the 80 observation is post hoc and parked.
