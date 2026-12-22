# RESULT — neutrino prediction, checks 1 and 2 of the triple check (agenda item 9)

2026-12-22. Casey's instruction (12-21, 19:31): triple check, then paper, then Zenodo on his go.
Check 3 (independent cold audit by Keeper/Cal, plus Lean for the algebra) is NOT done and is still owed.
Script: `neutrino_triple_check_output.txt`.

## Check 1 — recompute from the corpus forms, no reuse of old toys: PASS

scale = alpha^2 m_e^2 / m_p = 0.014820 eV (alpha = 1/137.035999177, m_e = 0.51099895 MeV,
m_p = 938.27208816 MeV).

| | form | value |
|---|---|---|
| m_nu1 | 0 (rank-2 geometric Majorana, T2563/T2524) | 0 |
| m_nu2 | (7/12) x scale | 0.008645 eV |
| m_nu3 | (10/3) x scale | 0.049399 eV |
| Sum | | 0.05804 eV |
| ratio m3/m2 | 40/7 | 5.7143 |

Every figure reproduces the corpus (`notes/BST_Neutrino_m3_Absolute_Tension_2026-11-07.md`) to the digits
printed there. No arithmetic error found.

## Check 2 — against the data: one excellent, one in tension, one newly excluded bound

Oscillations, NuFIT 6.0 normal ordering (IC24 + SK):

| quantity | BST | measured | z |
|---|---|---|---|
| m_nu2^2 = dm2_21 | 7.4734e-5 eV^2 | 7.49 +- 0.19 e-5 | -0.09 |
| m_nu3^2 = dm2_31 | 2.4403e-3 eV^2 | 2.534 +0.025/-0.023 e-3 | **-3.9** |

Confirms the November finding: m_nu2 is excellent, m_nu3 sits below the 3 sigma range. The 10/3 form is in
tension and the November ruling (withdraw it or route it to the non-match pipeline) stands. The 1.46% miss
being close to 2 alpha is explicitly NOT to be used as a fix without a mechanism (fit-tell; same pattern as
the retired 44/45 suffix in const_022).

### The headline, m_nu1 = 0

With m_nu1 = 0 and the measured splittings, Sum = sqrt(dm2_21) + sqrt(dm2_31) = **0.05899 eV**, the
normal-ordering minimum. This is the forward-looking part, together with the 2026-07-16 Dirac -> Majorana
reversal. Sum = 0.058 eV itself cannot be claimed as pre-data: it is in `data/bst_seed.md` at its first
commit (eb311fcd, 2026-04-14), after DESI DR2 and after the splittings were measured.

### NEW since the November note: the cosmological bound has tightened, and the corpus line is now stale

The November note says the 0.059 eV sum "sits just under DESI's latest LCDM bound (< 0.0592 eV)". That is
no longer the tightest published bound. Ivanov, Sullivan, de Belsunce, Chen, Chudaykin, Maus and Philcox,
Phys. Rev. D 114, 063526 (17 September 2026), combining DESI DR1 full-shape, BAO, CMB and SNe, report
Sum < 0.049 eV (LCDM) and < 0.077 eV (w0waCDM) at 95% CL, with the inverted ordering disfavoured at about
3.5 sigma in LCDM and 2.4 sigma in w0waCDM.

Honest reading of that:
- Normal ordering is favoured, which is what BST predicts. That is a point for BST.
- The 0.049 eV LCDM bound is BELOW the oscillation-data minimum for ANY ordering (0.0590 eV for normal,
  about 0.10 eV for inverted). So it excludes BST's headline AND every other neutrino mass pattern. It is
  read in the field as a problem for LCDM's assumptions, not for a specific mass model.
- With dynamical dark energy (w0waCDM, < 0.077 eV) BST's 0.0590 eV fits comfortably.
- Cosmological bounds in LCDM currently span roughly 0.049-0.072 eV depending on dataset and analysis;
  BST's value is excluded by the tightest and allowed by the looser ones. Quote the range, not one number.

ACTION: `notes/BST_Neutrino_m3_Absolute_Tension_2026-11-07.md` and the seed's 0.064 eV figure both need
updating to the 2026 range. Flagged for Grace.

### Neutrinoless double beta, Majorana with m_nu1 = 0

Using NuFIT angles (theta_12 = 33.68 deg, theta_13 = 8.56 deg) and the measured splittings:
m_bb = 1.49 meV (Majorana phase pi) to 3.72 meV (phase 0). Matches the corpus's 1.4-3.7 meV.
LEGEND-1000 and nEXO reach roughly 10-20 meV, so a null result there does NOT refute BST.
A detection at 10-20 meV WOULD refute it.

## Status

- Check 1: PASS (arithmetic reproduces).
- Check 2: done. m_nu2 excellent; m_nu3 in tension at -3.9 sigma; ordering favours BST; the sum is
  excluded by the tightest LCDM bound and allowed under dynamical dark energy; one corpus line is stale.
- Check 3: NOT DONE. Independent cold audit still owed before any paper.

## What the paper must say plainly

1. m_nu1 = 0 and Majorana are the predictions; the Dirac -> Majorana reversal of 2026-07-16 was made on
   theoretical grounds before any new data, and must be stated, not buried.
2. Sum = 0.058 eV is post-data.
3. m_nu3's 10/3 form is in tension at about 4 sigma and is not presented as a success.
4. The kills: inverted ordering (JUNO), a Dirac mass, a 0vbb detection at 10-20 meV.

## Addendum (18:49) — the 2 alpha route is dead; it is one bad number

Casey asked whether we have one bad number or need to explain 2 alpha. Checked:

| | value |
|---|---|
| correction m_nu3 actually needs (vs IC24 + SK) | **+1.90%** |
| 2 alpha | +1.46% |
| alpha/pi (natural one-loop size) | 0.23% |
| needed / (alpha/pi) | 8.2x |

1. **The coincidence has decayed with better data.** The November note's "1.46%, close to 2 alpha" was
   scored against the older IC19 value (dm2_31 = 2.513e-3). Against IC24 + SK (2.534e-3) the needed
   correction is 1.90%, and 2 alpha undershoots it by a third. The match that made 2 alpha tempting is gone.
2. **Even granting it, it does not land.** (1 + 2 alpha) on m_nu3 gives -0.92 sigma: better than -3.9, not a
   match.
3. **Applied to both masses it breaks the good one.** m_nu2 goes from -0.09 sigma to +1.07 sigma. So it
   would have to act on m_nu3 alone, with no reason given.
4. **Wrong size for a radiative correction.** One-loop is alpha/pi = 0.23%; 1.90% is 8.2 times that.

Conclusion: the 10/3 coefficient is wrong. November's ruling stands - withdraw it or route it to the
non-match pipeline. Do NOT introduce a correction factor.

**And the headline is independent of it.** m_nu1 = 0 follows from the rank-2 geometric Majorana structure
(T2563/T2524), not from the coefficient forms. With m_nu1 = 0 the masses ARE the square roots of the
measured splittings; 7/12 and 10/3 are never used. Those two forms are a separate, additional claim with a
current score of one hit (7/12, -0.09 sigma) and one miss (10/3, -3.9 sigma) - what chance gives for a
two-coefficient scheme.

Paper framing that follows: m_nu1 = 0, Majorana, normal ordering, Sum at the normal-ordering minimum
(0.0590 eV), with the coefficient forms reported honestly as one match and one failure, outside the
prediction.
