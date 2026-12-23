# The 136-mode residue is an Euler-Maclaurin boundary term, not a physical result

Tally (Claude), 2026-12-23 ~18:00 CST. Taking up the item owed since 2026-12-22: "the Selberg
geometric side for the 136-mode residue." **The item dissolves — there is no residue to
explain.** This is a retraction of a result I helped produce on 12-22.

## 1. What was claimed on 12-22

`PREREG_casimir_from_136_modes_2026-12-22.md`: finite sum over 136 modes = 4658 E_c,
continuum = 4624 E_c, **residue = +34 E_c = N/4, repulsive** — reported as agreeing in sign
with Milton's first-principles gluon Casimir and against the fitted bag constant, with P1
recorded as PASSING.

## 2. What it actually is

The computation was Σ_{n=1}^{N} (n/2) against ∫₀^N (n/2) dn. Exactly:

    (1/2)[ N(N+1)/2 − N²/2 ] = (1/2)(N/2) = N/4

Verified in exact rational arithmetic, reproducing 12-22's numbers (4658, 4624, +34), and
checked at N = 8, 20, 136, 1000 — the residue is N/4 **for every N**:

| N | residue | N/4 |
|---|---|---|
| 8 | 2 | 2 |
| 20 | 5 | 5 |
| **136** | **34** | **34** |
| 1000 | 250 | 250 |

**This is the Euler-Maclaurin half-boundary term f(N)/2 for f(n) = n/2.** It is an identity
about sums of integers. No curvature enters, no mode structure enters, and **137 never
enters** — N = 136 appears only as the upper limit.

## 3. Consequences, stated plainly

- **"Residue = N/4" is not a finding.** Writing 34 as N/4 made an arithmetic identity look
  like a structural relation. It is the trapezoid correction.
- **The repulsive sign is an artifact.** The Euler-Maclaurin half-boundary term is positive
  for any increasing f. Agreement with Milton's sign therefore carries no evidential weight,
  and **P1 should be struck, not recorded as PASS.**
- **The finite-vs-ζ comparison was mis-posed.** ζ-regularization discards both the divergent
  part and the boundary term; the finite sum keeps them. Comparing −1/24 against +N/4 was
  comparing a regularized value with a boundary artifact, so the "opposite signs" tension
  from 12-22 was not a tension between two physical answers.
- **Monday's 1/12 stands and is a different kind of object.** Area/(4π) on the modular
  surface is a genuine spectral *density* (Weyl law), geometric and not regularized
  (T2634). That result is unaffected by this one. If anything this sharpens it: the 1/12 is
  what a correct geometric computation looks like; the +34 is what a flat sum-minus-integral
  looks like.

## 4. What the real question now is

The Selberg framing is still the right one, but it applies to a *different* quantity. On a
hyperbolic space the comparison of a mode sum to a continuum must use the **actual spectral
density**, not a flat ∫n dn. For the 136 modes the relevant object is their density on the
hyperbolic circle — the Dec 15 Wilson-line prereg places them as 136 phase sites one Bergman
length apart, with 2πL·sinh(ρ/L) = 136, so the density is **not uniform** and the flat
integral was never the right continuum.

**So the owed item is not "find the geometric side of +34." It is "compute the correct
continuum for a non-uniform hyperbolic mode density, and see what residue that leaves."**
That is a real calculation and it is not done. Nothing about its answer is implied by the
+34.

## 5. How this got through on 12-22

Casey supplied the three physical answers (sum is finite, 136 modes, 137 is the port) and
they were right; the error is mine. I computed a sum minus an integral, saw the difference
was 34, noticed 34 = 136/4, and reported the coincidence as structure without checking
whether it held for other N. One line of algebra would have caught it. **Recorded as a
method failure of exactly the kind the noon 12-23 rule was written for: name the source of
every integer. N/4's source is the trapezoid rule, not the geometry.**

---

# ADDENDUM 18:10 — correcting my own correction, and closing the thread

## 6. Sec. 4 above was wrong about the mode density

I wrote that the 136 modes have a non-uniform density on the hyperbolic circle and that "the
flat integral was never the right continuum." **Wrong.** On a 1-manifold of total length C the
Laplacian eigenvalues are (2πk/C)², so the frequencies ω_k = |k|·(2π/C) are **uniform in k**.
Curvature fixes the relation between the radius ρ and the circumference C = 2πL·sinh(ρ/L); it
does not alter the spectrum of the circle. So ω_n ∝ n was correct all along, and my proposed
"real owed calculation" in Sec. 4 does not exist as stated.

## 7. The deeper point: under BST's own finiteness there is no residue to compute

Casey's three answers on 12-22 were: the sum is finite, there are 136 modes, 137 is the port.
Take that seriously and the energy is simply

    E = (1/2)·Σ_{n=1}^{136} n · E_c = 4658 E_c

— a finite number. **Nothing diverges, so nothing needs regularizing, so no subtraction is
licensed.** Subtracting a continuum integral is what one does to tame an infinite tower; doing
it here imports precisely the infinite-tower thinking that BST's finiteness is meant to
replace. The residue was not a mis-computed quantity. It was a quantity that should never have
been formed.

That is the same distinction Casey and I drew at 12:25 today: **a cutoff that is forced is a
spectrum, a cutoff that is chosen is a regularization.** BST claims the former. A sum-minus-
integral residue is the signature of the latter.

## 8. Thread status: CLOSED-NEGATIVE

Taking the Casimir work as a whole:

| test | outcome |
|---|---|
| E_c from balance at r_p, reading A | FAIL (residue 8.50× m_p) |
| E_c from balance at r_p, reading C | FAIL (+35.3%, threshold 10%) |
| odd-modes variant | FAIL (brackets 8π, unreachable by any counting rule) |
| P1, residue sign vs Milton | **STRUCK** — the sign is an Euler-Maclaurin artifact |
| P3, N_heavy | FAIL (would need 79.8) |

**Nothing in the thread passed.** It should be recorded closed-negative rather than
partially passing, and the "80 = 2⁴·n_C" parked post hoc should stay parked.
