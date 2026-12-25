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

---

## Addendum 11:10 — what OpenAI's repository itself says is and is not machine-checked

Casey 10:53: *"So I looked for an airtight proof of OpenAI ATG and didn't find one. I thought it
best to ask and so far nobody claims to know."*

Read today: github.com/openai/math, shallow clone, last commit 2026-12-19 (25d68c0): README.md,
CONTENTS.md, lean/docs/379.md, 382.md, 384.md, lean/ComparatorChallenges/{README.md,
Schanuel.lean, Schanuel.json, ExtendedRiemannHypothesis.lean, .json}. **Not done:** building
the Lean project or running the checker (far beyond this workspace); reading the PDFs'
theorem hypotheses.

### How their verification is set up
- For each checked result there is a "challenge" file that states the theorem using only the
  public Mathlib library, with the proof left blank, and a configuration naming the solution
  module and the **permitted axioms: propext, Quot.sound, Classical.choice** (Lean's three
  standard ones; nothing added). A separate tool (leanprover/comparator) checks that the
  solution proves exactly that statement with only those axioms.
- Examples read: `riemannHypothesis : RiemannHypothesis` (Mathlib's own definition);
  `extended_riemann_hypothesis` for every number field; `schanuel` (transcendence degree of
  z and exp z at least n for ℚ-independent z). None takes a tensor-geometry structure as a
  hypothesis.

### What follows for the "unverified setup" worry
- **For the end theorems the worry does not apply, if the check passes.** They are
  unconditional statements in Mathlib's vocabulary. An unconditional theorem cannot be
  vacuous because some internal structure is empty: whatever tensor machinery the proof uses
  had to be constructed and its properties proved inside Lean, with no extra axioms, or the
  final statement could not be reached. The only "setup" left is Mathlib's definitions of ℂ, ζ
  and so on, and the human judgment that those are the right objects.
- Classical.choice is permitted, so proofs by contradiction are allowed. Inside a development
  with no added axioms and no hypotheses, a contradiction argument cannot draw its
  contradiction from an empty setup; there is none.
- **For arithmetic tensor geometry as a general theory, Casey's finding matches their own
  scope note.** lean/docs/382.md says the checked statements do not cover the papers' general
  tensor bounds or the adelic comparison of Hodge filtrations (paraphrase). So the general
  theorem the counter lemma is about (the floor for all realisations) is not among the
  independently checkable statements. lean/docs/379.md: for the Euclidean paper, Lean
  constructs the prices in finite dimension and proves the mean-width / half-perimeter value;
  the infinite-dimensional extension and several stronger bounds are listed as unformalized.
- The README says the collection is at different stages of verification, about 42% of
  top-line results formalized, and that unformalized results "could have issues".
- There is a third paper I had not seen: "Simultaneous adelic comparison and arithmetic
  tensor geometry" (2026-12-14). Its abstract says one geometric functional and one
  probability law per prime work for every tensor at every positive scale. That is the
  "simultaneous" question addressed directly, in a paper, not (per the scope notes) in a
  checked statement. Not read.

### Net
1. "Lean passes only because Lean does not verify the setup" is not right for RH, ERH or
   Schanuel as they are stated there: no setup is assumed in those statements.
2. "There is no airtight, independently checkable proof of ATG's general bounds" is consistent
   with what the repository says about its own coverage.
3. Whether the checker actually passes on the current commit, I have not verified.

---

## Addendum 11:05 — does BST use the tensor geometry? Casey's ruling
- Corpus proper (notes/, data/, play/, Guide/, Curriculum/): no use. Vacation work: ~30 files,
  12-19 onward; calculations use only the geometric price; the arithmetic side appears only
  as readings. No frozen prediction depends on it.
- Casey 11:03: *"Fine. I'll not be as concerned. The cost is Shannon theory."*
- Two marks made (12-20 summary: "floor"; draft paper v0.1: framing).

---

## Addendum 11:15 — Casey's rule for using theorems as tools, and one application

Casey 11:08 (verbatim): *"ATG combined all three sub areas of math and added information
theory. While that's 'my typical' approach it complicates proofs. I knew that and still want
to treat every result as a tool. Specialists tend to stick to their specialties because it's
familiar ground. What I need to do is 'when using a theorem, verify any overstatements are
properly constrained'; if a constraint must be applied, or two or more are applied, make sure
it's shown simultaneously."*

**The rule as a checklist (proposed wording; for Keeper/Cal to adopt or amend as a standing
rule in the referee log — I have not edited the log):**
1. Name the theorem and write out its hypotheses in full, not from memory.
2. For each hypothesis, point to where our object is shown to satisfy it.
3. If the statement we want is wider than the theorem's, write the constraint that narrows it.
4. If two or more constraints are needed, exhibit **one** object (or one quantity) on which
   all of them hold together. Separate demonstrations on separate objects do not count.
Companion to the 12-23 rule "name the source of every integer".

**One application, done today (reading only; no corpus file edited).**
- Tool: the Selberg trace formula on Γ(137)\D_IV⁵ (used in Papers 75, 78, 81; 89 notes name
  the quotient).
- Hypothesis that matters: the simple form of the formula (discrete spectrum against closed
  geodesics) is for a **compact** quotient. For a non-compact one of finite volume there are
  extra terms: a continuous spectrum and contributions from the cusps.
- Our object: for every rational quadratic form of signature (5,2) the quotient is
  **non-compact**. Reason (standard, Meyer's theorem): an indefinite rational form in five or
  more variables always has a rational null vector, and a rational null vector gives a cusp.
  This holds whichever Q is chosen, so it does not wait on fixing Q.
- What the papers show: Paper 75 mentions cusps (9 times), Eisenstein series and the
  continuous spectrum. **Paper 78 and Paper 81 do not mention any of them**; Paper 81's
  Theorem 7.1 invokes "the Selberg trace formula for Γ(N_max)\D_IV⁵" directly.
- Under the rule: Papers 78 and 81 use the tool with an unshown constraint. Either the
  statements are restricted to the discrete (cuspidal) part and say so, or the cusp and
  continuous terms are carried. Flag for Keeper/Lyra. Not a claim that their conclusions are
  wrong; a claim that the constraint is not shown where the theorem is used.
