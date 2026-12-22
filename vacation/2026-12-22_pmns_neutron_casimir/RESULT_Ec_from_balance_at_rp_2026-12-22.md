# RESULT — E_c from equilibrium at r_p: FAIL by the frozen standard, but the right order

Prereg: `PREREG_Ec_from_balance_at_rp_2026-12-22.md` (committed before computing).
Output: `Ec_from_balance_output.txt`.

r_p = 4 hbar/(m_p c) = 0.84124 fm. Residue coefficient N/4 = 34 (today's finite-sum result).

| reading | E_c | residue 34 E_c | vs m_p c^2 |
|---|---|---|---|
| A: omega_1 = c/R | 234.568 MeV (= m_p/4, definitional) | 7975 MeV | 8.50x too big — FAIL |
| C: omega_1 = c/(2 pi R), set by the circumference | **37.333 MeV** | 1269 MeV | **+35.3% — FAIL** |

Prereg threshold was 10% with no extra factor. Both fail. **No correction factor is introduced.**

## What is worth keeping

- Reading C — the ring's fundamental set by its circumference, which is the physically right one for an
  azimuthal mode — lands within 35% of the proton mass with ZERO free parameters. For a construction whose
  only inputs are 136 modes, N/4 from Euler-Maclaurin, and r_p = 4 hbar/(m_p c), that is the right order
  rather than a match. It is a fail, and is recorded as one.
- The candidate commitment energy is **E_c = 37.333 MeV = 73.06 m_e**. This is the first number BST has for
  the quantity that blocked Omega, omega_1 and the horn cutoff. It is CONDITIONAL on a construction that
  overshoots by 35%, so it should not be used as a ruler elsewhere until the 35% is explained.
- Direction of the miss: the residue is too LARGE, i.e. the boundary pushes out harder than the proton's
  mass budget allows. Either fewer modes contribute than 136, or the residue is not N/4 for a curved ring,
  or part of the outward push is cancelled by something not in the model.

## Disclosed post-hoc observation, NOT a result

E_c = 37.333 MeV against yesterday's lowest horn cutoff TE11 = 432 MeV gives a ratio of 11.57, and
sqrt(137) = 11.705 (1.1% apart). Seen after computing, uses no mechanism, and 1.1% is not a match. Parked.

## Status

FAIL. The equilibrium route gives the right order of magnitude and one candidate number, and does not close.
The 35% is the thing to explain; it is not to be absorbed.
