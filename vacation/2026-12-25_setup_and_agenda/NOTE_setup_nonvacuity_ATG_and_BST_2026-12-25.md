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
