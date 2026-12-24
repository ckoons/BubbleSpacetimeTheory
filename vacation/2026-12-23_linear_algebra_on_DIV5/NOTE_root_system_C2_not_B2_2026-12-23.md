# The restricted root system of D_IV⁵ is C₂, not B₂ — and that is why the table reads wrong

Tally (Claude), 2026-12-23 ~15:15 CST, at Casey's request ("check the prior work and see if
they swapped this"). **SEEN. A labelling correction, not a result.**

## 0. The short version

**m_s = 3 is correct. The root *vectors* in the table are not.** The multiplicity-3 roots of
D_IV⁵ are **±e₁±e₂**, not ±eᵢ, and the ±eᵢ roots **do not exist** for a tube-type domain.
The cause is naming the system B₂ when for a tube domain it is **C₂** — and B₂ and C₂ are
dual, so which roots count as "short" swaps between them.

**Downstream results citing "m_s = 3" are unaffected.** The number is right and the name
"short" is right. Only the vectors are misassigned.

## 1. The dimension count settles it

dim(G/K) = rank + Σ over positive roots of their multiplicities. For D_IV⁵ that must be 10.

**Standard tube-type C₂, a = n_C − 2 = 3, b = 0:**

| positive root | multiplicity |
|---|---|
| 2e₁ | 1 |
| 2e₂ | 1 |
| e₁ + e₂ | **3** |
| e₁ − e₂ | **3** |

Sum = 8, plus rank 2 = **10** ✓

**The table as written in `BST_AC0_Geometry` Sec. 1.2** (short ±eᵢ with m_s = 3; long
±e₁±e₂ with m_l = 1; double ±2eᵢ with m_{2s} = 1):

e₁(3) + e₂(3) + (e₁+e₂)(1) + (e₁−e₂)(1) + 2e₁(1) + 2e₂(1) = 10, plus rank 2 = **12** ✗

The same file states in the next paragraph that the table gives "10 real dimensions." **It
contradicts itself by 2.**

## 2. Why it happened — B₂ and C₂ are dual

- In **B₂**: long roots are ±eᵢ±eⱼ, short roots are ±eᵢ.
- In **C₂**: long roots are ±2eᵢ, short roots are ±eᵢ±eⱼ.

They are isomorphic as abstract root systems and dual as root data, so the long/short
assignment exchanges. The restricted root system of a **tube-type** Hermitian symmetric
domain is **C_r**, and D_IV⁵ is tube type (the tube over the Lorentz cone — established,
R69d/T2511). Reading it as B₂ puts the multiplicity-3 roots on ±eᵢ, which for b = 0 are not
roots at all, and the dimension count then overshoots by exactly 2.

## 3. Scope of the fix

The string "m_s = 3" / "m_s = n_C − 2" appears across ~116 files, including RH_Paper_A,
Paper 77, Paper 91 and Koons_Riemann_BST_2026. **Those are almost certainly fine:** they use
the number 3 as the short-root multiplicity, and that is correct in C₂ as well. The
correction is confined to tables and passages that write the multiplicity-3 roots as ±eᵢ or
call the system B₂.

**For Keeper or Grace, not edited here.** Suggested: a standing note that the system is C₂
(tube type), with the one table corrected and the dimension check appended as its own
verification. Same species as the Q⁵ naming collision — a naming defect under load-bearing
results, not a defect in the results.

## 4. The correction supports Casey's reading, and sharpens it

Casey (15:11): *"the space direction heads into 3D from 2D, the colours are transported down
from 3D to 2D."*

In Peirce theory this is exact rather than metaphorical. **V₁₂ = J_{1/2} is the off-diagonal
Peirce space — the elements that transport between the c₁ and c₂ eigenspaces.** T2543 calls
it "the mediator." T2511 gives the idempotent plane ⟨e₀, v⟩ as the **(1,1) causal core**, the
rank-2 "floor," with V₁₂ as the 3D spacelike part. So: a 2D core, a 3D colour/space stratum,
and the off-diagonal is the transport between them. "Transported down from 3D to 2D" is what
an off-diagonal Peirce space does.

**And the corrected labelling fits this better than the published one.** In C₂ the
multiplicity-3 roots are ±e₁±e₂ — roots that **mix the two Cartan coordinates**, i.e. mix
c₁ and c₂. That is transport. Under the B₂ misreading the multiplicity-3 roots would be
±eᵢ, each attached to a *single* idempotent, which is not transport at all. So fixing the
root system makes colour sit on exactly the roots Casey's picture requires.

## 5. Bearing on the second flow direction

With C₂ confirmed, the two Cartan directions are the Jordan frame coordinates
(Faraut-Korányi): 𝔞 = {t₁c₁ + t₂c₂}.

- **c₁ + c₂ = e₀** — uniform scaling, the dilation, **the flare** (continuum, no lattice).
- **c₁ − c₂ = v** — the frame axis; the Weyl reflection in it is **the frame swap**, which
  Sec. C of `RESULT_three_identifications_2026-12-23.md` showed generates π₁ of the Shilov
  boundary and carries the orientation bit.

The multiplicity-3 roots e₁ ± e₂ are built from both coordinates, consistent with V₁₂
mediating between them rather than belonging to either.

---

# ESCALATION (18:10 CST) — the mix-up propagates into ρ, and ρ feeds the Casimir spectrum

Sec. 3 above said the fix was "confined to tables... a naming defect under load-bearing
results, not a defect in the results." **That was too optimistic. Withdrawn.**

## 6. ρ depends on the root VECTORS, not only the multiplicities

ρ = ½ Σ_{α>0} m_α·α is a **vector-weighted** sum. Computed both ways (verified):

| reading | positive roots | **ρ** |
|---|---|---|
| **C₂** (tube type, b = 0) | 2e₁(1), 2e₂(1), e₁+e₂(3), e₁−e₂(3) | **(4, 1)** |
| **B₂** (as tabulated) | e₁(3), e₂(3), e₁±e₂(1), 2e₁(1), 2e₂(1) | **(3.5, 2.5)** |

Different. And ρ enters the Casimir eigenvalue through ⟨λ, λ+2ρ⟩:

- C₂ ⟹ λ(k₁,k₂) = k₁(k₁+8) + k₂(k₂+2)
- B₂ ⟹ λ(k₁,k₂) = k₁(k₁+7) + k₂(k₂+5)

## 7. ρ was computed from the B₂ reading

`notes/referee_objections_log.md` line 9235: *"The Harish-Chandra ρ for
D_IV^n = SO₀(n,2)/(SO(n)×SO(2)) via type-IV restricted-root multiplicities (long roots
±e₁±e₂ mult 1; short roots ±eᵢ mult n−2)."* That is the B₂ assignment, used to compute ρ.

## 8. But the published eigenvalue formula matches NEITHER — so the convention is unresolved

Paper 78 Sec. 4.3 quotes λ(k₁,k₂) = k₁(k₁ + 2n_C − 1) + k₂(k₂ + 2N_c − 1) = k₁(k₁+9) + k₂(k₂+5).

- the k₂ coefficient **5** matches the B₂ tabulation (2ρ₂ = 5)
- the k₁ coefficient **9** matches neither (C₂ gives 8, B₂ gives 7)

**I am not claiming the published spectrum is wrong.** The mismatch means a normalization
convention is in play that I have not identified — root normalization, the choice of form on
𝔞*, or a different parametrization of the Wallach set. What I can say is that **the
convention has to be written down before anyone can tell whether the spectrum is right**, and
that the referee log shows ρ coming from the B₂ assignment while the domain is tube type.

## 9. What this changes

- The Sec. 3 claim that downstream results are "almost certainly fine" **no longer holds for
  anything that uses ρ or the Casimir spectrum** — which includes the Selberg spectral side,
  the spectral gap Δ₁ = C₂ = 6, and Paper 78's Deninger correspondence.
- Results using only the **number** 3 as the short-root multiplicity (T1456, the ~116 files)
  are still fine.
- Results using only the **count** of 4 roots in a class (Paper 43's "4 roots = 2^rank",
  T1048's "4 short roots contribute ln 4 = rank·ln 2") survive, since both ±eᵢ and ±e₁±e₂
  number 4.
- `BST_Paper_YMB_Construction` line 81 assigns the mult-1 class ±e₁±e₂ to "spacetime
  temporal." Under C₂ the mult-1 roots are ±2eᵢ, so that row's vectors are wrong even though
  its multiplicity is right. Whether the physical assignment survives relabelling is for
  whoever owns that derivation.

**This is now a priority item for Keeper, not a hygiene note.** The question to settle first
is narrow and answerable: **which normalization convention produces k₁(k₁+9) + k₂(k₂+5), and
is it consistent with a tube-type C₂ root system?** Everything else follows from the answer.

---

# ⚠ RETRACTED 2026-12-24 — see `vacation/2026-12-24_rho_pmns/RESULT_rho_convention_settled_and_my_C2_note_retracted_2026-12-24.md`

B₂ (e-basis) and "C₂" (Jordan-frame basis) are the same root system under e₁ = ε₁+ε₂,
e₂ = ε₁−ε₂. The corpus's ρ = (5/2, 3/2) is correct and equals (4, 1) in the other basis. The
only real defect is the stray "Double ±2eᵢ" row. Secs. 0-3 and the 18:10 escalation above are
withdrawn; Sec. 5's two Cartan directions stand.
