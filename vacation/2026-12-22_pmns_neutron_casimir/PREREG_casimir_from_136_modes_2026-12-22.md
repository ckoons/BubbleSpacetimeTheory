# PREREG — the boundary Casimir term from a FINITE 136-mode sum

Frozen 2026-12-22 18:56 CST. Casey's three answers (18:54): the sum is finite, 136 modes only, 137 is the
port; one mode's quantum is the commitment energy; the sawtooth sets the sign.

## Disclosure

While working out the sign, Tally already derived the leading residue of a finite sum against its continuum
integral (the first Euler-Maclaurin term). That part is NOT blind. The sign prediction and the comparison to
the bag model's Z_0 were not computed before this file was committed.

## The model (fixed now, not re-choosable)

1. Modes: exactly N = 136 azimuthal modes on the commitment ring. 137 is the port and is NOT a mode, so it
   is excluded from the sum.
2. Spectrum: omega_n = n * omega_1, n = 1..136 (equally spaced ring harmonics, as fixed 2026-12-21).
3. Quantum: hbar*omega_1 = E_c, one commitment energy.
4. Zero-point energy: E = (1/2) * sum_{n=1..136} hbar*omega_n. FINITE - no regularization, no zeta
   continuation. This is the BST departure from standard Casimir practice.
5. The Casimir term is the residue: the finite sum minus its continuum counterpart,
   integral_0^N (1/2) hbar*omega_1 n dn. (The continuum is what a boundary-free region would carry.)
6. Sign rule (Casey): the sawtooth sets it. The BST sawtooth is n minus the previous prime; it rises at
   45 degrees and drops vertically at each prime, so it is NON-NEGATIVE everywhere. Therefore the residue
   energy is POSITIVE, i.e. repulsive, pushing the bag outward.

## Predictions to be scored

- P1 (sign): in the MIT bag convention E_0 = -Z_0/R, a positive residue means **Z_0 < 0** - the opposite
  sign to the fitted phenomenological Z_0 = +1.84. Score against: Milton's first-principles gluon Casimir
  calculation, which reports a value "smaller than, and of opposite sign to" the phenomenological one.
  PASS if the signs agree with Milton; FAIL if BST comes out with the phenomenological sign.
- P2 (magnitude): the residue in units of E_c, reported as computed.
- P3 (light vs heavy): the fitted Z_0 is 1.84 for light hadrons and 1.08 for heavy quarks. A mode-count
  mechanism predicts the ratio depends on how many modes the state occupies. Report what N would have to
  change to give 1.84/1.08 = 1.70, and whether that is a natural BST number.

## Not claimed

Z_0 is a soft target: roughly half of the phenomenological value is centre-of-mass motion, not Casimir, and
it shifts between hadron families. Matching 1.84 is NOT the goal and will not be claimed as a success.
