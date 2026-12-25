# NOTE — is the setup inhabited? ATG, and the same question put to BST (2026-12-25 10:50)

Tally with Casey. Not corpus. For Keeper / Lyra / Cal.

## Casey's statements (10:42-10:46, verbatim)
- "I read the original 2014 paper and see it's 'pure geometry' without arithmetic constraint.
  The OpenAI paper proposes ATG and assumes the dual geometric and arithmetic constraints hold
  simultaneously by assertion in the setup. I think this only passes Lean because Lean doesn't
  verify the setup. For me there isn't a proof of ATG that holds both constraints meet
  simultaneously on the same object. It's cool but not proven."
- "We have multiple locations in D_IV^5. I had an AI write a counter lemma and honestly we'd
  need to prove that on our BST proof."
- "What I hate is they rely on the proof by contradiction, 0 or N."

## The logical point (general; not a finding about OpenAI's code, which I have not read)
A proof checker confirms that the conclusion follows from the stated hypotheses. If the
hypotheses are bundled as "let X satisfy G and A" and no X is exhibited, the theorems are
conditional and may be empty. Proof by contradiction makes this worse, not better: if no X
exists, *every* statement about X is provable, so a contradiction reached "from assuming the
opposite" may come from the setup itself. The two complaints are one: a contradiction proof is
exactly as good as the proof that the setup has a model. The remedy is constructive: exhibit
the object. Checkable in their repository: an explicit instance of the combined structure;
the axiom listing of the main theorem; whether the structure is a hypothesis of it.
(2014 paper: not identified; Casey to name it. Our 12-19 draft has the width construction
credited to Bryant and Tupper.)

## The same question for BST — one concrete gap found in the corpus today
The corpus uses "Γ(137)\D_IV⁵" in 89 notes. Paper 75 (line 113) defines it:
"Let Γ = SO(Q, ℤ) be the arithmetic lattice preserving **an** integral quadratic form Q of
signature (5,2), and let Γ(137) ⊂ Γ be the principal congruence subgroup of level 137."
**Q is not specified.** Different integral forms of signature (5,2) give different groups, so
"Γ(137)\D_IV⁵" is not yet one object. This is BST's version of the unverified setup. I found
no note that fixes Q (search: principal congruence, integral form, lattice, Hasse; not
exhaustive — Keeper to confirm).

## What is and is not owed, once Q is fixed
*Supplied by standard theorems, constructively (no contradiction needed):* an explicit Q
exhibits the object; arithmetic subgroups are lattices (Borel–Harish-Chandra); the quotient is
an algebraic variety (Baily–Borel) with a model over a number field (Shimura, Deligne). So on
this object geometry and arithmetic do live together, by theorem, not by assertion.
*BST-specific and unproven until checked for that Q:* each identification that uses both sides
at once — the 136 modes as characters mod 137; closed geodesics against primes ≡ 1 mod 137;
the Hecke/Frobenius statements of Paper 78 — and each "location" where they are used. The
rational boundary of such a quotient has two kinds of location (points, from the P₁ parabolic;
curves, from the P₂ parabolic), plus special interior points. A counter lemma should be stated
per location.

## Asked of Casey
The text of the counter lemma; which 2014 paper.

---

## Addendum 10:55 — the counter lemma (text supplied by Casey, written by another AI)

**Lemma as given (condensed; full text in the chat of 2026-12-25 10:49):** a target integer
tensor Y is realised by projections and decompositions, with an Archimedean error ‖L‖∞ < ε and
a divisibility condition G ≡ 0 mod p^q, at routing cost C ≥ (3/2)n − o(n). For the height-gap
contradiction (Y − Z = G + L ≠ 0) to force the 1.5 floor, every valid realisation must produce
one non-zero integer x with |x|∞ < p^q and |x|_p ≤ p^(−q) **simultaneously**. Equivalently:
no factorisation Y = B(A) in which A absorbs the divisibility and B the size, without any
single integer meeting both bounds. Claim: ATG never proves this.

### What the lemma gets right
1. The engine is the product formula for one integer: a non-zero integer divisible by p^q has
   size at least p^q. This is the "0 or N" step. It only bites when **the same** integer is
   both small and divisible.
2. A sum does not qualify. Any integer x can be written x = G + L with G divisible by p^q and
   |L| < p^q (take the remainder). So "Y − Z = G + L, G divisible, L small" by itself forces
   nothing. A proof must show that one quantity carries both constraints.
3. A proof by contradiction must cover every realisation, not a convenient one.

### Where the lemma, as written, is loose
4. "Instantiated at a single stage t" is not what such proofs need. The integer is built by the
   prover from the whole realisation (a coefficient, a determinant, a functional of Y − Z); the
   computation never has to hold it. Decoupling the *computation* into A and B does not by
   itself stop the *prover* forming it.
5. "Every exit" is normally delivered by a monotonicity theorem: a functional that no allowed
   map can increase. From our 12-19 reading of the ERH paper, Sec. 4: a functional at each
   finite place that integral local maps cannot increase, a geometric one that local linear
   maps cannot increase, and Theorem 4.2 bounding the total divisibility saving at finite
   places by coefficient sizes at infinity. If a realisation is a chain of allowed maps, the
   bound covers all of them without enumerating exits.

### So the real question is the class of allowed maps (not checked; needs the theorem's hypotheses)
- If the theorem quantifies over maps that are **at once** integral at every finite place and
  bounded at infinity (integer coefficients of controlled size), then both constraints do sit
  on the same coefficients, and the lemma holds inside that model.
- "Projecting out the carry" (taking a remainder, rounding) is not a linear map over the
  integers. A computation that does it is outside such a model. Then the lemma's bottom line is
  correct as a statement of **scope**: the 1.5 floor is a bound for that class of
  realisations. That is a restriction, common to every lower bound, not necessarily a hole in
  the proof.
- It is a hole only if the paper claims the floor for a wider class than its monotonicity
  theorem covers. Deciding that needs Theorem 4.2's exact hypotheses and the definition of
  "realisation" in the main theorem. Not done.

### The same lemma for BST
- Our 12-19 notes lean on the same step: "the product formula lives over ℚ, where the 2-adic
  place and the archimedean size coexist for the same number"; "one correlation, priced at two
  places, not two correlations". We asserted the sameness; we did not prove it for BST.
- Casey's own picture is the decoupled one. 12-23: "the geometry is the kernel and we record
  the remainder" (x = G + L, kernel plus remainder). 12-24: the decay writes one half of the
  information at 2D and the other half at 5D (Secs. 16, 27), and no record holds both halves.
- **So the lemma BST owes is precise:** at which location, and for which single quantity, do
  the size bound and the divisibility bound hold together? Candidate, from 12-24 Sec. 15.4:
  the commitment itself, where a half-turn of phase and a flip of direction are one point of
  the boundary. To be stated per location (the two kinds of boundary piece, and the 2D and 5D
  record sites), and proved by exhibiting the quantity, not by contradiction.
