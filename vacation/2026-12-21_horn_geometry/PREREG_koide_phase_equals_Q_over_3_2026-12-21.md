# PREREG — item 1: does the lepton phase follow the 45° twist? Test delta = Q/3

Frozen 2026-12-21 16:30 CST, Casey's GO ("start 1 and 2"). Not yet computed.

## The idea

Write the three charged leptons as sqrt m_k = M (1 + A cos(delta + 2 pi k/3)) (Brannen's form; k = 0 tau,
1 electron, 2 muon). Two numbers describe the generations:
- A, the amplitude. Koide Q = (1 + A^2/2)/3. The 45° twist gives A^2 = 2, so Q = 2/3 (corpus: A^2 = rank).
- delta, the phase. Measured near 2/9 (K1690; Dec 11 note).

Reading to test (Tally, from today's twist): the phase is the twist's share per position,
delta = Q/N_c = (1 + A^2/2)/9. At A^2 = 2 this is 2/9. The claim is stronger than "delta = 2/9": it ties the
phase to the amplitude, so if the measured A is not exactly sqrt 2, delta must move with it.

## Disclosure

2/9 = (2/3)/3 is arithmetic anyone could see, so the 2/9 itself is not evidence. What is not yet known to
us: whether the FITTED delta and FITTED A from the three measured masses satisfy delta = (1 + A^2/2)/9
to within errors. That is the test.

## Procedure (fixed)

1. Fit M, A, delta exactly from m_e = 0.51099895, m_mu = 105.6583755, m_tau = 1776.86 MeV.
2. Propagate the tau error (+/- 0.12 MeV; muon and electron errors are negligible) by refitting at
   m_tau +/- 0.12.
3. Compute D = delta_fit - (1 + A_fit^2/2)/9 and its uncertainty sigma_D from step 2.
4. PASS if |D| <= 2 sigma_D. Also report delta_fit - 2/9 in units of its own uncertainty (control).
