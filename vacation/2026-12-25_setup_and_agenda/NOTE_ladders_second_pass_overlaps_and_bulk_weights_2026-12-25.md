# NOTE — ladders, second pass: overlaps, selection rules, and the bulk weights (2026-12-25 15:10-15:40)

Tally, on Casey's "Please continue". Not corpus. Pure mathematics; exact values checked
numerically (4 million points on the 4-sphere). No measurement enters anywhere in this note.

## 1. The second clock level
Fifteen states: one scalar and fourteen with direction. The fourteen, by level of the chain:
one about the centre axis (5D), four at the 4D level, nine at the 3D level and below
(by 3D spin: one of spin 0, three of spin 1, five of spin 2).

## 2. A worked overlap: the two ways round the 2D circle, multiplied
Take the two first-level states proposed for the electron and positron (ladders
(1;1,1,1,±1)). Their product is a second-level object. It splits **exactly** as:

| piece (ladder) | share |
|---|---|
| scalar, no direction (2;0,0,0,0) | **7/10** |
| 3D level, about the leading direction (2;2,2,2,0) | **1/6** |
| 4D level, about the frame direction (2;2,2,0,0) | **1/12** |
| 5D level, about the centre axis (2;2,0,0,0) | **1/20** |

(Numerical check: 0.6999, 0.1664, 0.0833, 0.0502.) In dimension n the scalar share is
(n + 2)/(2n); for n = 5 that is 7/10. The 7 here is n + 2. No claim is attached to that; it is
recorded because 7 is one of the five integers and the reason it appears is now visible.

**What this shows about method:** each object has a definite polynomial; products and
projections are exact rational numbers with a visible origin. This is the "mathematical
representation" Casey asked for, working on one example.

## 3. Selection rules (standard, stated for use)
- Parity: clock number + sphere degree is even (the boundary's half-turn rule).
- Ladder: 2D winding ≤ 3D spin ≤ 4D index ≤ 5D degree ≤ clock number.
- Acting with any first-level object (a direction) moves the clock by one and the sphere degree
  by one up or down; each lower index changes by at most one.
- The frame swap (reverse the frame direction) multiplies a state by −1 exactly when its
  polynomial is odd in that direction: this is the parity bit, read directly off the ladder.
- Going down a level (restricting to the next sphere) kills every state odd in the dropped
  direction and merges the rest: of the fifteen second-level states, four vanish and two become
  the same scalar, leaving ten — which is the correct count one dimension down.

## 4. CORRECTION to the first pass: the proton can be placed
I wrote that the proton "cannot be assigned" because the corpus puts it in a different
representation (label 6). That was too pessimistic. For this family of representations the
states are **the same polynomials for every label**; only the weight given to each level
changes. (Standard: Faraut–Korányi. **From memory; to be verified against the source and in
Lean before use** — Casey's rule.) A level is indexed by a pair (m₁, m₂) with
m₁ + m₂ = clock number and m₁ − m₂ = sphere degree, and its weight is

  (λ)·(λ+1)···(m₁ factors) × (λ − 3/2)·(λ − 1/2)···(m₂ factors),

λ being the label: 5/2 for the boundary (Hardy) space, 5 for the Bergman space, 6 for the
proton's representation in the corpus.

```
level (clock m, sphere degree p) -> partition (m1,m2) = ((m+p)/2,(m-p)/2); weight (lam)_m1 (lam-3/2)_m2
(m,p)      (m1,m2)      Hardy 5/2    Bergman 5     proton 6   Hardy/proton
(0, 0)     (0, 0)               1            1            1              1
(1, 1)     (1, 0)             5/2            5            6           5/12
(2, 2)     (2, 0)            35/4           30           42           5/24
(2, 0)     (1, 1)             5/2         35/2           27           5/54
(3, 3)     (3, 0)           315/8          210          336         15/128
(3, 1)     (2, 1)            35/4          105          189          5/108
zeros of the weight (where levels drop out): lam = 0 and lam = 3/2  -> the Wallach set {0, 3/2} U (3/2, inf)
```

- The **3/2** in the second factor is the same 3/2 again (Peirce trace; index of the boundary
  sphere; and the edge of the Wallach set, which is where this factor vanishes). Four
  appearances, one source: half the number of directions transverse to the frame.
- The lowest state of every label is the constant. So in this scheme the proton, as "the first
  state of label 6", is the constant in *its* space, and what distinguishes it from the
  boundary's vacuum is the label, i.e. the weights in the table.
- The bulk-to-boundary comparison is therefore explicit: the last column. The five first-level
  directions carry 5/12 as much weight on the boundary as in the proton's space; the scalar at
  the second level, 5/54.

**Status:** this replaces "not assignable" with "assignable, by a standard formula I have not
re-derived". It does not yet say what the neutron is in this scheme (the corpus: "proton level
plus a Hopf correction").

## 5. Not claimed
No physical number has been derived. 5/12, 7/10 and the rest are exact facts about the
geometry; whether any of them is something measured is a separate, future, pre-registered
question.
