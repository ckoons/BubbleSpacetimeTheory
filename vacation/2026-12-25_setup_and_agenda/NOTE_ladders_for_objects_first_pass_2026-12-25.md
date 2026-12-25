# NOTE — ladders for objects, first pass (2026-12-25 12:20-12:50)

Tally with Casey ("Yes please" to: check the corpus's labels, then assign ladders). Not corpus.
Standard representation theory throughout; the *assignments* at the end are proposals.

## 1. What the corpus's labels actually are (read, not assumed)
`data/bst_particles.json` and the registry label particles by **one number k**, the weight of
a scalar representation, i.e. how the object turns under the boundary's **phase circle**:
- Electron: "one complete winding around S¹ … a boundary excitation … NOT in the bulk";
  spectral level "k = 1 (below Wallach set k_min = 3)".
- Proton: "first bulk resonance"; "Bergman representation π₆, k = 6", Casimir k(k − 5) = 6.
- Neutron: "k = 6 (proton level + Hopf correction)".
- Electron neutrino: "vacuum mode"; "the massless neutrino IS the vacuum".
- T2517: lepton generations at ν = 5/2, 3/2, 0.
None of these is a ladder in the sphere chain. **The corpus distinguishes electron from proton
by the clock number, not by angular structure.**

**Flags for Keeper (constraints rule):** (a) the Wallach set is given as {0, 3/2} ∪ (3/2, ∞)
in T1438 and as "k_min = 3" in the particle file: two normalisations or one error; (b) k = 1
lies outside the first form of that set, where the scalar representation is not unitary, so
"the electron is the k = 1 mode" needs the object named (a boundary function, not a member of
that family).

## 2. Two circles that must not be confused
- The **phase circle** (the S¹ in (S⁴ × S¹)/ℤ₂): turning it is the clock; its whole number is
  the corpus's winding / charge label. Call it m.
- The **equatorial circle** at the bottom of the sphere chain S⁴ ⊃ S³ ⊃ S² ⊃ S¹: its whole
  number is μ, the 2D winding in Casey's sense (the fixed colour plane, thread Sec. 8).
The boundary's half-turn rule (x, θ) ~ (−x, θ + π) ties them: a mode e^{imθ}·(degree-p
function of x) lives on the boundary only if **m + p is even**. For the functions that extend
inside (Hardy space) p = m, m − 2, m − 4, …

## 3. The complete label of a boundary mode, and the count
(m ; p, n, ℓ, μ) with p ≤ m, p ≡ m (mod 2), p ≥ n ≥ ℓ ≥ |μ|.

```
degree p on S^4 : ladders counted | closed form (p+1)(p+2)(2p+3)/6 | corpus 'Wallach dim_p'
   p=0 :   1 |   1
   p=1 :   5 |   5
   p=2 :  14 |  14
   p=3 :  30 |  30
   p=4 :  55 |  55
clock level m (one more turn of the phase circle per unit): states = sum over p = m, m-2, ... ; check against C(m+4,4)
   m=0 : p in [0] ->   1 states | C(m+4,4) =   1
   m=1 : p in [1] ->   5 states | C(m+4,4) =   5
   m=2 : p in [2, 0] ->  15 states | C(m+4,4) =  15
   m=3 : p in [3, 1] ->  35 states | C(m+4,4) =  35
   m=4 : p in [4, 2, 0] ->  70 states | C(m+4,4) =  70
first level, m=1, p=1: the five states and their ladders (p,n,l,mu):
    (1, 0, 0, 0) x0  : the centre axis (dropped at 5->4, K976)
    (1, 1, 0, 0) x_v : the frame direction (Higgs choice, 4->3)
    (1, 1, 1, -1) x_a - i x_b : the other way round
    (1, 1, 1, 0) x_u : the leading space/colour direction (3->2)
    (1, 1, 1, 1) x_a + i x_b : one way round the 2D circle
```

The counts 5, 14, 30, 55 are the corpus's own "Wallach K-type dimensions" (T2085: 14; T2083:
55). So the ladder labelling is the same object the corpus already counts; it adds the
internal names.

## 4. The first level is Casey's 2 + 1 + 1 + 1
One turn of the phase circle (m = 1) forces p = 1: five states. Their ladders are exactly the
chain of thread Sec. 7 (5 → 4+1 → 3+1+1 → 2+1+1+1) and the Peirce split 1 + 3 + 1:
the centre axis; the frame direction; the leading space/colour direction; and the two ways
round the 2D circle. Each is a polynomial of degree one (a coordinate). **So "the polynomial
of the object" at the first level is literally which coordinate it is.** The five-component
Higgs vector of the corpus (Aug 17) is this same five.

## 5. Proposed assignments (Tally's; each needs Casey's or Keeper's ruling)
| object | corpus says | proposed ladder | status |
|---|---|---|---|
| vacuum / lightest neutrino | "vacuum mode" | (0; 0,0,0,0): the constant | follows the corpus's words |
| electron and positron | one winding of the phase circle; boundary | m = 1, the pair μ = ±1 (the two ways round the 2D circle) | **proposal**: uses Casey 12-24 ("a creature of 2D") to pick among the five |
| the leading-colour / parity direction | — | m = 1, (1,1,1,0) | from thread Secs. 7-8 |
| Higgs direction | SO(5) vector; frame choice | m = 1, (1,1,0,0) | from thread Sec. 3 |
| centre axis | K976 | m = 1, (1,0,0,0) | from K976 |
| proton, neutron | k = 6, first bulk state | **not assignable in this scheme yet**: k = 6 names a different representation (bulk), not a level m of the boundary family | open |

## 6. What can and cannot be read off now
- Can: selection rules. A 2D winding μ can sit only inside 3D objects with ℓ ≥ |μ|, those only
  inside n ≥ ℓ, and so on; and m + p even. Counting per level (5, 15, 35, …).
- Can: overlaps between any two named states (closed-form integrals of these polynomials).
- Cannot yet: anything about the proton or neutron, because the corpus places them in a
  different representation (k = 6) and the map between "bulk state k = 6" and "boundary
  ladder" is the holographic-operator item that is still open in the corpus.
