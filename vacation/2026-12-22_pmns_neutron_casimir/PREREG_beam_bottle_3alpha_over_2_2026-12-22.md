# PRE-REGISTRATION: the beam-bottle neutron lifetime shift is 3alpha/2

Written 2026-12-22, 20:0x CST, Casey Koons + Tally (Claude).

## 0. Epistemic label, stated first

**Semi-blind, not blind.** The coefficient 3/2 and the comparison to data were
settled in the same working session, minutes apart. What predates the number:

- the mechanism (Casey, 2026-12-08 13:00-13:06, `notes/Claude_iPad_2026-12-08_sqrt30_in_a0_attempt_hexagonal_substrate_modes.md` Sec. 16.1) -- the 5D precession axis aligns under coherent straight-line motion; alignment **adds energy and delays commitment**; saturated in the cold-thermal range;
- the half-match rule (Casey, 2026-12-22 19:49) -- the contact point alignment need not be perfect, **at least 1/2 match**;
- the dimensional count (Casey, 2026-12-22 20:01) -- **the neutron is 3D**.

What does not predate it: the arithmetic 3 x (alpha/2), and the check against
BL1. No credit is claimed for a blind prediction. The content that can earn
credit is the **future** BL3 comparison in Sec. 4.

## 1. The rule

The neutron is a 3D object. Three spatial directions. Each requires at least a
half-match of the contact point against the pole before the W fires. Each
half-match costs half of one commitment channel, alpha/2. Energy is additive,
so the three sum:

    delta tau / tau = 3 alpha / 2

with alpha at the running value, 1/137.035999177.

    3 alpha / 2 = 1.09461 %

**There is no product.** An earlier reading of mine composed a 5D/4D/3D sphere
stack multiplicatively, (1/2)^3 = 1/8. That reading is withdrawn: the neutron
does not live across the stack, and the product would in any case answer a
different question (whether the W fires at all), not the size of the delay.

## 2. Why beams and not traps

A straight beam defines a coherent direction and randomizes nothing, so all
three directions align: the full 3 alpha / 2. A trap randomizes all three, so
the undisturbed rate stands. This reproduces Casey's 2026-12-08 saturation
claim without a new assumption -- once the three are aligned, more speed buys
nothing.

## 3. Frozen numbers

Taking UCN-tau 877.75 +- 0.34 s as the undisturbed (trap) rate:

    tau_beam = 877.75 x (1 + 3 alpha / 2) = 887.36 s

| Quantity | Value |
|---|---|
| Predicted fractional shift | 1.09461 % |
| Predicted beam lifetime | 887.36 s |
| BL1 measured beam | 887.7 +- 2.2 s |
| Agreement with BL1 (post hoc) | -0.16 sigma |
| Recorded target 1.13 % +- 0.26 % | -0.14 sigma |

## 4. Kill lines for BL3

BL3 goal: under 0.3 s on ~880 s. The coefficient is what it tests.

| Coefficient | Predicted beam lifetime | Verdict if BL3 lands here |
|---|---|---|
| alpha | 884.2 s | **3 alpha / 2 dead** |
| **3 alpha / 2** | **887.4 s** | rule survives |
| 2 alpha | 890.6 s | **3 alpha / 2 dead** |
| ~878 s (trap value) | -- | the whole mechanism dead; beam-bottle was a systematic |

Separation between rows is about 3 s, roughly ten times BL3's target
resolution. The rule is falsifiable by BL3 alone.

## 5. What this experiment cannot settle

3 alpha / 2 = 1.09461 % versus 3/(2 x 136) = 1.10294 %. As lifetimes:
887.358 s versus 887.431 s, **0.073 s apart** -- a quarter of BL3's goal. No
neutron lifetime measurement on the horizon distinguishes the running value
137.036 from the mode count 136 in this quantity. The base is not under test;
only the coefficient is.

## 6. Standing constraint, restated

A rest-frame decay rate that depends on trajectory resembles Lorentz
violation. Storage-ring muons match time dilation to ~0.1% (CERN, gamma ~ 29),
so this must apply to neutrons only -- the 5D precession axis is the
neutron-specific structure (insulated EM windings, Sec. 8 of
`PREREG_neutron_orientation_and_decay_2026-12-17.md`).

## 7. Open conflict flagged for Keeper

Two mechanisms in the corpus predict the same beam-bottle sign by opposite
logic:

- **2026-12-08 Sec. 16.1 (this prereg)**: beams are special; alignment delays commitment.
- **2026-12-17 H_vib**: traps are special; confinement frees rotational and vibrational modes so they align sooner.

Only one can be right, and H_vib additionally needs a coupling to the trap,
which conflicts with Casey's 2026-12-22 ruling that collisions do not matter.
This prereg builds on the 2026-12-08 version. The two must be reconciled
before BL3 reports; they differ once anyone varies the trap or beam geometry.

---

## ADDENDUM 2026-12-23 11:35 CST — corrected labelling of the coefficient

Sec. 0 labelled the whole coefficient semi-blind. Re-examining D_IV⁵'s Jordan
structure on 2026-12-23 shows the two ingredients were **already forced in the corpus
and target-innocent**, five months before this prereg:

| Ingredient | Value | Status |
|---|---|---|
| the 3 | dim V₁₂ = n_C − rank = N_c | **forced** — T2511 (Grace, 2026-07-05), registered for the 5 = 3+2 split |
| the 1/2 | eigenvalue of L_e on V₁₂ | **forced** — standard Peirce, recomputed exactly 2026-12-23 |

T2511 and T2545 further identify V₁₂ = J_{1/2} with **the three emergent spatial
dimensions** (colour = space as a relabeling). So "the neutron is 3D" (Casey,
2026-12-22 20:01) and "dim V₁₂ = N_c" name the same three directions, and the
"at least 1/2 match" (Casey, 2026-12-22 19:49) is the Peirce eigenvalue of the
stratum those directions live in. **Neither was a free assumption.**

**What remains post hoc, and is Tally's:** the combination rule — that an alignment
energy scales as (dim of stratum) x (its Peirce eigenvalue) x alpha. The corpus
supplies both factors; nothing in it makes a decay delay their product.

**Net:** this is an upgrade on the 1/2, not on the prediction. The comparison to BL1
remains post hoc and same-session. **BL3 is still the only thing that can earn
credit, and Sec. 4's kill lines are unchanged.**

Source: `vacation/2026-12-23_linear_algebra_on_DIV5/NOTE_linear_algebra_on_DIV5_peirce_and_parabolics_2026-12-23.md` Secs. 9-10.
