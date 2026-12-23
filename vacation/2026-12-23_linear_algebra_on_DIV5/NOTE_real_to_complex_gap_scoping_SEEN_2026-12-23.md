# The real-3 → complex-3 gap — what it actually is, and one computed reduction

Tally (Claude), 2026-12-23, 11:35-12:00 CST. **SEEN. No prediction.**
Follow-on to `NOTE_linear_algebra_on_DIV5_peirce_and_parabolics_2026-12-23.md`.

## 0. First, a correction of my own framing

At 11:20 I called the real→complex step "the piece of BST math actually worth
attacking," as though it were open ground. It is not. It is a five-month-old, named,
well-policed step with the obvious routes already closed. Specifically:

- **K1783** (2026-08-21, DONE, CLOSED_POSITIVE): **"SU(3) the group is imported"** —
  the overclaim was corrected in the flagship and pedagogical layer. The honest
  position is already banked.
- **R140_L1** (2026-09-09, CLOSED_POSITIVE): **SU(3) = A₂ is not a subgroup of
  SO(5)**, so colour cannot come from the isotropy group K = SO(5) × SO(2).
- **K1926** (2026-09-25, LIVE, CONDITIONAL): the record is a density matrix; its
  group is **PU(3)** iff it forgets the real structure. Register verdict: *"requires
  a mechanism for forgetting that is not yet found, or else colour is imported."*
- **T2523** was **WITHDRAWN** by K1782 (2026-08-21) for exactly the move one is
  tempted to make here — naming ℤ_{N_c}, *the centre of SU(3)*, "a group the geometry
  doesn't contain."

My one idea on reading this — that the Born rule is sesquilinear (U·U*), so the
commit uses a Hermitian form and never the symmetric bilinear δ_ab, which is what
kills the diquark — **is K1926 itself.** Already tried. It lands on PU(3), not SU(3).
Recording that so nobody re-walks it.

## 1. A suspected audit finding that DISSOLVED on reading

T2521 (charge fractionalization) states *"quarks are colour triplets = nontrivial
reps of the Z_{N_c} colour CENTER (N-ality ≠ 0)."* That is the same move T2523 was
withdrawn for, and I went to flag it as an unapplied re-scope.

**Reading the full row cleared it.** T2521 is honestly conditional on its face:
*"DERIVED GIVEN THE REPS (that Q_L is a color-triplet doublet etc.). The rep-content
itself (the Wilson-line twist) remains open [gap (a)]."* Tier line: **"D-structural
(charges given reps)"**, and the summary table carries it as **IDENTIFIED**, not
Derived. It presumes the SU(3) rep structure and says so. **No inconsistency with
K1783. No action for Keeper.** Logged because a suspicion raised and cleared is
worth as much as one confirmed.

## 2. The obstruction, stated in standard terms

The gap is not vague. It is: **lift PU(3) to SU(3)** — equivalently, make
triality-1 objects representable. CI_BOARD (2026-09-26, Lyra) has it exactly:
*"U(3) ∩ Sp(6,ℝ) with the centre removed is PU(3), under which quarks (triality 1)
are [not representable]."*

PU(3) = SU(3)/ℤ₃, and lifting a PU(n)-bundle to U(n) has a classical obstruction:
the **Brauer / Dixmier-Douady class** in H³(X, ℤ). For PU(3) the obstruction is
3-torsion in H³. If that class vanishes, the lift exists.

## 3. Computed: H³ of the Shilov boundary is ZERO

The Shilov boundary is (S⁴ × S¹)/ℤ₂ with the free diagonal involution
(x, z) ↦ (−x, −z). That quotient **is the mapping torus of the antipodal map
a: S⁴ → S⁴** (the S¹ double cover supplies the twist). Wang sequence for a mapping
torus, with F = S⁴ (H⁰ = ℤ, H⁴ = ℤ, rest 0) and a* = +1 on H⁰, **−1 on H⁴**
(deg a = (−1)⁵ = −1):

```
0 -> coker(a*-1 | H^{n-1}(F)) -> H^n(M) -> ker(a*-1 | H^n(F)) -> 0

  H^0(M) = Z          H^1(M) = Z          H^2(M) = 0
  H^3(M) = 0   <--- the Brauer group's home
  H^4(M) = 0          H^5(M) = Z/2
```

**Cross-check against the corpus, not against my own arithmetic:** a mapping torus of
an orientation-reversing diffeomorphism is non-orientable, and a closed non-orientable
5-manifold has H⁵ = ℤ/2. Both fall out above, and T2522 independently uses *"the
Shilov boundary (S⁴×S¹)/ℤ₂ is NON-ORIENTABLE"* as a load-bearing fact for the
chirality mechanism. The computation reproduces the corpus's own topology.

**So H³ = 0: there is no 3-torsion, and the topological obstruction to lifting a
PU(3) bundle over the Shilov boundary to U(3) vanishes identically.**

## 4. What that does and does not mean — stated carefully

**Does not:** close K1926. K1926's condition is about whether a *single* record's
symmetry forgets the symmetric bilinear invariant δ_ab — a pointwise,
representation-theoretic question. Bundle lifting is a *global, topological*
question. **These may not be the same question, and I am not asserting they are.**

**Does:** hand Lyra and Keeper a well-posed either/or that did not exist before:

1. If K1926's condition can be posed as "does the record's PU(3) bundle over the
   Shilov boundary lift," then **it lifts, for free, by Sec. 3** — and the remaining
   step is only U(3) → SU(3), i.e. the overall phase, which is a much smaller object
   than the one that has been open since September.
2. If it cannot be so posed, then **saying why not is itself progress**, because it
   would pin down that the obstruction is representation-theoretic rather than
   topological, and the search should stop looking for a geometric mechanism.

Either answer narrows a five-month-old step. **Neither is a claim that colour is
derived. K1783 stands: SU(3) the group is imported.**

## 5. Owed / handoff

- **For Lyra or Keeper:** adjudicate Sec. 4's either/or. This is the one question in
  this note.
- **Lean target (January, per the M4 workflow):** H*((S⁴×S¹)/ℤ₂, ℤ) via the Wang
  sequence is a clean, finite, fully formalizable statement — a good first real
  theorem for the Lean lane, and it is load-bearing for T2522's non-orientability as
  well. Claimed here, not verified; verified only when it compiles with no `sorry`.
- **Not owed:** any edit to T2521 (Sec. 1) or to the flagship's colour language
  (K1783 already correct).
