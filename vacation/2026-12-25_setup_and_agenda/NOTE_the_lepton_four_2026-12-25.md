# NOTE — the lepton four, written out (2026-12-25 20:21-20:55)

Tally with Casey. Not corpus. Explicit 4×4 matrices; no measurement enters.

## Casey (20:21, verbatim)
"Wait, you said neutrino and electron, left and right. BST doesn't permit right hand
neutrinos. The left handed neutrino and an electron are partners. Are the proton and neutron
two partners the nearly the same 'degenerate' particle, or is a neutron just an uncommitted
proton that undergoes a quark modification when committed/decays. Please write out the lepton
four."

## Correction of mine
Casey is right and the corpus is explicit; I listed it as "to check" when I should have read
it first. **T1949/T1984/T1985/T2552/T2563:** the right-handed neutrino is topologically
forbidden on D_IV⁵ (the Möbius / Pin(2) mechanism); BST is the Standard-Model structure, not
the left-right symmetric one; neutrinos are Majorana with m₁ = 0. **T1953:** per generation 8
left-handed and **7** right-handed states; the missing one is this slot. **T2524:** that slot
is the one fermion with zero hypercharge, a real representation.

## The four
The spinor of the five-dimensional rotation group has four components. Directions named as in
the thread: centre axis x₀; frame direction v; leading direction u; the 2D circle (a, b).
Charge = (turn in the 2D circle) + (B − L)/2, with B − L = −1 for leptons.

```
state                       pair    T3L    T3R  2D-circle J (v,u)-plane J  charge
nu_L                        left   +0.5   +0.0         +0.5         +0.5      +0
e_L                         left   -0.5   +0.0         -0.5         -0.5      -1
e_R                        right   +0.0   -0.5         -0.5         +0.5      -1
(barred slot, 'nu_R')      right   +0.0   +0.5         +0.5         -0.5      +0

turn the frame direction v into the 2D circle (v,a)       : nu_L <-> e_L, e_R <-> (barred slot, 'nu_R')
turn the leading direction u into the 2D circle (u,a)     : nu_L <-> e_L, e_R <-> (barred slot, 'nu_R')
the same turn, left-handed part only                      : nu_L <-> e_L
the same turn, right-handed part only                     : e_R <-> (barred slot, 'nu_R')
turn within the (v,u) plane (the frame flip as a motion)  : nothing (diagonal: only phases)
turn within the 2D circle                                 : nothing (diagonal: only phases)
turn direction a into the centre axis x0                  : nu_L <-> e_R, e_L <-> (barred slot, 'nu_R')
turn direction b into the centre axis x0                  : nu_L <-> e_R, e_L <-> (barred slot, 'nu_R')
turn direction v into the centre axis x0                  : nu_L <-> (barred slot, 'nu_R'), e_L <-> e_R
turn direction u into the centre axis x0                  : nu_L <-> (barred slot, 'nu_R'), e_L <-> e_R
```

**So the lepton four is: ν_L and e_L (partners, the left pair); e_R; and one slot that the
mathematics of the spinor provides and BST bars.** Three particles and one barred slot.

## What connects them (each line is a rotation acting on the four)
1. **Turning a neutral direction (frame v, or leading u) into the 2D circle** takes
   ν_L ↔ e_L. It changes the 2D winding by one, i.e. the charge by one. This is the W.
   On the right-handed side the same turn would take e_R to the barred slot, so it has
   nowhere to go: **for leptons the charged current is left-handed only, and that is the same
   fact as "no right-handed neutrino".**
2. **A turn inside the (v, u) plane changes nothing but phases.** So the "frame flip done as a
   motion in the (v,u) plane" of thread Sec. 7 is **not** the W; it is charge-neutral.
   **Refinement of thread Secs. 6-7:** the W is "leading direction into the 2D circle", which
   is closer to Casey's words there ("the frame 3D to 2D commitment") than my reading was.
3. **Turning the frame direction (or the leading one) into the centre axis** takes
   e_L ↔ e_R. Connecting left to right is what a mass does, and the frame direction is the
   Higgs direction (thread Sec. 3): the electron gets its mass from the Higgs direction, as in
   the Standard Model. **The same turn takes ν_L to the barred slot: the neutrino can get no
   mass this way.** That is T1985 (no Dirac mass) read off the table.
4. Only turns that involve the centre axis connect left with right. Dropping the centre axis
   (the 5 → 4 step, K976) is what separates the two pairs.

## What this does NOT establish
- **Parity violation for quarks.** With B − L = +1/3 the four is u_L, d_L, u_R, d_R with
  charges +2/3, −1/3, +2/3, −1/3 and **no** barred slot. Line 1's argument would then allow a
  right-handed charged current for quarks, which does not exist. So "no ν_R" explains the
  lepton case only; the general reason is the corpus's T2522 (the boundary's chirality
  mechanism), which this note does not rederive.
- Why the slot is barred. Taken from the corpus (T1949), not shown here.
- Where B − L comes from.

## Proton and neutron: partners, or an uncommitted proton?
**Both, and they are not in conflict.**
- *Mathematically* they are partners: the same three-quark object with one quark's left-pair
  label flipped (d for u). In the standard language, an isospin doublet, nearly degenerate
  (0.14% apart). The corpus says the same: "the proton's Hopf sibling — same colour structure,
  different flavour content"; T2115 calls it a Pin(2) doublet.
- *Physically, in Casey's picture*, the neutron is the member that has not committed, and the
  decay is one quark changing (d → u) as it commits. In the table that is line 1 acting on
  **one** of the three quarks: one direction turned into the 2D circle, charge changed by one,
  an electron and an antineutrino carrying off the difference. "One colour leads" (12-24).
So the neutron is the proton's partner, and the commitment is the step from one partner to the
other. What the doublet does not say is why the proton is the committed one; that is Casey's
physics (lower state, sits on the boundary), consistent with the 5/2 rule.

## Flags
- For Keeper: thread Sec. 7 (12-24) and this note differ on which rotation is the W; this
  note's is the one that changes charge.
- For Keeper/Grace: the particle file's neutron row gives (m_n − m_p)/m_e = 91/36; the 12-17
  rule gives 5/2. Two formulas on file for one quantity.
