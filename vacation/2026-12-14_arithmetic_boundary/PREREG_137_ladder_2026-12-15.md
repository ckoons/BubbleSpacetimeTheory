# PREREG: the 137 scale ladder (Casey + Claude, 2026-12-15 19:21–19:49 CST)
*Written BEFORE searching the corpus for the predicted lower values. The rules were partly chosen knowing 137 (stated below); the predictions at other dimensions are the out-of-sample part.*

## Casey's framing (verbatim)
- 19:21: "If 137 is derivable we may have a reasonable claim … it's sort of the boundary value 'inside'. The boundary Frobenius functional exists for each lift/dimension."
- 19:25: "I sort of think 137 is a 'scale' value for dimension = 5 and g (7)."
- 19:28: "Without the intervening 6 and 7, lifts don't work."
- 19:35: "2D is the bottom; three commitments are a unit. The information is a 1 × 4 vector … 2D is the first 'closed' dimension: if you have a circle, the circle is the first form capable of holding information, and the vector times a tensor/matrix yields the projection and a scale factor."
- 19:44: Casey chose 137 in the first conversation ("QM is 2D, GR is 3D, and 137 is the packing/limit/cutoff"). 19:47: "A finite field with a prime number of [elements] is great for sampling, and that's quantization in a nutshell."

## The rule (one scale value per dimension n; degree d = n + 2, as g = n_C + rank)
Among polynomials over GF(2) of degree d (the corpus's q = 2 Frobenius, x ↦ x²), take those that are:
1. **primitive and of minimal weight (trinomials)**: "simplest". [Chosen knowing 137.]
2. **prime-valued at x = 2**: the scale is the size of a sampling circle; for prime p every square block of the p × p DFT matrix is invertible (Chebotarev 1926), so any sample set recovers any matching signal (no aliasing); Tao's uncertainty |supp f| + |supp f̂| ≥ p + 1 is strongest. [Independent reason: Casey 19:47.]
3. **≡ 1 (mod 4)**: the field contains i (the lift's quarter-twist, Casey 18:54–19:14). [Independent reason, today's twist.]
4. **smallest** such value: BST minimality. [Principle, but chosen knowing 137.]
Chain principle (Casey 19:28): a lift must pass through every intermediate dimension, each with its own scale value. 2D is the BASE (the circle holds information; Casey 19:35), not a rung.

## Computed values (already seen; listed so they are frozen)
n = 1: 13; n = 2: none (base: 19 lacks i, 25 not prime); **n = 3: 37; n = 4: 97; n = 5: 137**; n = 6: none (degree 8: NO irreducible trinomials, by Swan's theorem 1962); n = 7: none (529 = 23², 545 = 5·109); n = 8: 1033; n = 9: 2053; n = 15: 133121.
Reading: the contiguous chain from the 2D base runs 3 → 4 → 5 and is stopped by Swan's wall at 6, so the top dimension is 5 and its scale value is 137.

## Out-of-sample test (to run AFTER this file is committed)
Search the corpus for **37 at dimension/level 3** and **97 at dimension/level 4** (and 13 at level 1) appearing as a DERIVED cap, cutoff or scale at that level, not as an incidental integer.
- PASS: at least one of 37 or 97 appears as a derived scale at the matching level, in a note dated before today.
- WEAK: appears, but incidental or at a different level.
- FAIL: absent. The route is then recorded as a coincidence for 137.

## Look-elsewhere / what remains input
- The degree mapping d = n + 2 and rules 1 and 4 are inputs chosen knowing 137.
- Swan's wall and the Chebotarev and i reasons are independent.
- Status of the claim if PASS: "a rule with two independent and two chosen ingredients gives 137 at the top of a Swan-bounded ladder and predicts lower scales found independently". If FAIL: "137 is reproducible by a post-hoc rule; not evidence".
