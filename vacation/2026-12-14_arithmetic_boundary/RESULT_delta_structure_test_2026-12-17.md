# RESULT — Does the Frobenius functional carry a delta-structure? (2026-12-17 17:45)
Exploratory, not pre-registered. Casey 17:39 "try please", following the multiplication-to-
addition question at 17:37. Tested against DEF_Frobenius_Functional_Definition_2026-12-15.md.

## Background (all D, standard)
A delta-ring is a ring R with an endomorphism phi lifting x -> x^p mod p; the defect is
  delta(x) = (phi(x) - x^p)/p,   with   delta(x+y) = delta(x)+delta(y) - sum_{i=1}^{p-1} C(p,i)/p * x^i y^(p-i).
That sum is the explicit multiplication-to-addition correction. Modern home: delta-rings (Joyal),
prisms (Bhatt-Scholze) -- the machinery the shtuka-over-Spec Z program is built on.

## POSITIVE (exact): the commitment circle IS the delta-constant locus
Z_p = W(F_p) carries the canonical delta-structure with phi = id, so delta(x) = (x - x^p)/p
(a p-adic integer by Fermat). Then
  delta(x) = 0  <=>  x^p = x  <=>  x(x^(p-1) - 1) = 0  <=>  **x in mu_{p-1} u {0}**,
the Teichmuller representatives. Verified computationally: the equation x^p = x has exactly 137
solutions in Z/137^k for k = 1, 2, 3.

So the corpus object **F_137 = mu_136 u {0}** (Dec 9 Sec. 11; DEF Sec. 2) is EXACTLY the set of
delta-constants of Z_137. The commitment circle plus its contact point is precisely where the
multiplication-to-addition correction vanishes. This is an identity, not an analogy.

Vertex check (DEF Sec. 1): q = 1 (interior) and q = -1 (outer) are both delta-constants
(1 - 1^p = 0; (-1) - (-1)^p = 0 for odd p). q = n (inner vertex, "where the Frobenius enters an
L-function") has delta(n) != 0 unless n is itself a Teichmuller rep. **The correction lives on
exactly one leg of the triangle: the interior-to-inner leg.**

## NEGATIVE (sharp): the functional as defined is NOT a Frobenius lift
DEF Sec. 4 defines "the Frobenius" by T^2 - a T + p = 0. That is the GEOMETRIC FROBENIUS
ENDOMORPHISM of a curve over F_p, not a Frobenius lift on a ring. delta-theory requires the
latter. The bridge between them is the **Serre-Tate canonical lift**, which exists **only for
ORDINARY** abelian varieties; supersingular ones have no canonical lift.

DEF Sec. 4.1 identifies MATTER with the **supersingular** class (a = 0, alpha = i sqrt(p), the
pure i-rotation; at 137, y^2 = x^3 + B, since 137 = 2 mod 3). That is exactly the case where the
Frobenius lift does not exist. **So the functional carries no delta-structure on the class the
corpus identifies with matter.**

## The two repairs, and their costs
(a) Make matter ORDINARY rather than supersingular. Cost: gives up the resonance argument
    (mode returns to itself every four steps, alpha^4 = p^2) that motivated the identification in
    Sec. 4.1, and with it the "matter = resonant mode" chain in Sec. 4.2.
(b) Drop the Frobenius-LIFT reading; keep the circle. Cost: the T^2 - aT + p material is standard
    Hasse and carries no BST content, so little is lost. The delta-constant identification above
    stands on its own, needs no lift, and places the commitment circle inside delta-rings/prisms
    -- the same machinery as the shtuka-over-Spec Z program.
Claude's recommendation: (b). Casey to rule.

## Status
The delta-constant identification is D (standard, verified here). Its BST reading is S.
The negative is D: Serre-Tate canonical lifts are ordinary-only; this is not a judgement call.
Nothing here concerns whether 137 is special -- mu_{p-1} u {0} is the delta-constant locus for
every p.

## Addendum (17:50) — how the triangle lifts, precisely
Casey 17:48: "it does lift in its way relating three points... yet it gets lift how precisely?"

**The lift is the limit of Frobenius iterations (D, standard).** For x~ in Z_p reducing to x mod p,
the sequence x~, x~^p, x~^(p^2), ... converges p-adically to omega(x), the unique solution of
X^p = X congruent to x: the Teichmuller lift. So DEF/PAPER_B T2's "lifts are Frobenius
iterations" is LITERALLY the construction, not an analogy. Each iteration gains exactly one
p-adic digit -- verified at p = 137, n = 2, through 137^6: omega(2) = 1149107696131,
omega(2)^137 = omega(2) mod 137^6, omega(2) = 2 mod 137.

**What survives the lift, and what does not (verified at 137 mod 137^6):**
  omega(2)*omega(3) = omega(6)   TRUE   -- multiplication survives
  omega(2)+omega(3) = omega(5)   FALSE  -- addition does not
The corpus's interior-arithmetic / boundary-multiplication split is exactly this, and the size of
the additive failure is delta.

**The lift of a point is a TOWER, not a point.** Every element of Z_p is uniquely
  n = omega(a_0) + omega(a_1) p + omega(a_2) p^2 + ...,  a_i in F_p   (Witt/Teichmuller expansion)
so each interior index expands into a sequence of CIRCLE points, one per level. That is the
corpus's ladder of lifts, and the expansion is unique, so the ladder is forced.

| triangle piece | object | delta |
|---|---|---|
| interior point | n in F_p; + and x both work | -- |
| the lift | omega(n), limit of Frobenius iterates, on the circle | **0** |
| the gap | n - omega(n), divisible by p: the CARRIES | **nonzero** |

This says what lives on the interior-to-inner leg (where the main test found delta != 0): the
carries. Addition's failure is stored in the higher Witt digits, and each digit is itself a point
on the circle -- the correction is the next rung, not something outside the structure.

**Honest boundary.** All of this is ONE PRIME AT A TIME: F_p lifts to Z_p canonically. There is
no corresponding lift over Spec Z (all primes at once); that absence is precisely the
shtuka-over-Spec-Z gap. The triangle lifts cleanly LOCALLY. The global object is missing here as
it is everywhere else.
