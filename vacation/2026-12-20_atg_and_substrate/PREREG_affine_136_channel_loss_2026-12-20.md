# PREREG: information loss in the 136-dimensional affine channel basis
Tally (Claude, iPad) with Casey, 2026-12-20. FROZEN before any computation. Approved in principle by Casey 08:37 ("Do both").

## Why
The simplest idle-mode loss missed (RESULT_idle_contact_mode_loss_2026-12-20.md). This test uses the structure the corpus already names as the place where the 136 phases and the 137 states meet (RESULT_higgs_wilson_stage1b_2026-12-16, "Correct framework"): the affine group of F_137, x -> ax + b, and its unique irreducible representation of dimension 136 = p - 1. The Gauss sums are the change of basis between the additive states and the multiplicative channels.

## Object (fixed now; all of it is in the corpus already)
An additive state x != 0 (a committed value, not the contact) re-expressed in the 136 multiplicative channels chi_j of mu_136:
e^(2 pi i x / p) = (1/(p - 1)) sum_chi g(chi-bar) chi(x)
Channel weights: w_j = |g_j|^2 / 136^2, with g_0 = -1 (trivial channel) and |g_j| = sqrt(137) for the 135 others. Parseval: sum_j w_j = 1 (corpus check, stage 1b). The weights do not depend on x.

## Observable (fixed now)
D = log2(136) - H(w), where H(w) = -sum_j w_j log2 w_j.
D is the shortfall, in bits, between a perfectly spread state over the 136 channels and the actual spread of one committed value. It is a contact-versus-channel mismatch measure. It is NOT the W tensor itself, and does not use 0.0817 anywhere.

Two readings, both declared now (look-elsewhere: 2 trials):
- R1: per commit, D.
- R2: per three-commit unit, 3D (additivity, ATG G1).

## Target and rule (fixed now)
Target: 1 - h(1/3) = 0.081704 bits.
PASS: R1 or R2 within 1% of the target (0.080887 to 0.082521).
FAIL: both outside. A FAIL is recorded and not rescued: no other weights, bases, logarithm bases, or multipliers will be tried afterwards.
Also report the plain numbers and the ratio to the target either way.

## Code (to be written only after Casey's go)
A short Python script (mpmath, 30 digits): compute all 136 Gauss sums directly from the definition (not from the theorem), check Parseval and |g_j| = sqrt(137), then compute D, 3D, and the verdict.

## Expectation stated in advance
Tally does not know the answer. Casey expects the 0.0817 to come from the Frobenius functional horn loss rather than from mode counting (08:37), so a FAIL here is the expected outcome under his picture, and a PASS would be a surprise worth checking twice.
