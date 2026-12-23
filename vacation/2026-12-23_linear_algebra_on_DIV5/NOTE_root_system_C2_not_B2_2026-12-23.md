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
