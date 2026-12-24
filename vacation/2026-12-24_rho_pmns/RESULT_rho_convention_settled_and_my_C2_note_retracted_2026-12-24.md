# The ρ convention is settled — and yesterday's "C₂ not B₂" note is retracted

Tally (Claude), 2026-12-24 ~10:25 CST. Agenda item 1. **SEEN; a consistency audit, no physics.**

## 1. Result

**The corpus was right and I was wrong.** The restricted root system of SO₀(5,2) is the
reduced **B₂** exactly as tabulated: short ±e₁, ±e₂ with multiplicity 3, long ±e₁±e₂ with
multiplicity 1. What I called "C₂" yesterday is **the same root system in another basis**:

    e₁ = ε₁ + ε₂ ,  e₂ = ε₁ − ε₂     (ε = Jordan-frame coordinates)

Under that change the short roots ±eᵢ become ±(ε₁ ± ε₂) (multiplicity 3) and the long roots
±e₁±e₂ become ±2εᵢ (multiplicity 1). Verified: ρ = (5/2, 3/2) in the e-basis maps to exactly
(4, 1) in the ε-basis. **One ρ, two coordinate systems.** `BST_Wightman_Exhibition` already
states ρ = (5/2)e₁ + (3/2)e₂, |ρ|² = 17/2, which is correct.

## 2. What is retracted (all mine, 2026-12-23)

- "The root system is C₂, not B₂" — a basis confusion. **Withdrawn.**
- "The ±eᵢ roots do not exist for a tube domain" — false in the e-basis. **Withdrawn.**
- The 18:10 escalation that ρ "differs between readings" and may corrupt the Casimir
  spectrum. My B₂ value (3.5, 2.5) came from including the table's Double row; the corpus's
  own ρ never used it. **Withdrawn. Keeper priority cancelled.**

## 3. The one real defect — small

Both tables (`BST_AC0_Geometry` Sec. 1.2, `BST_Wightman_Exhibition`) carry a third row,
**"Double ±2e₁, ±2e₂, multiplicity 1," and call the system "non-reduced."** B₂ for SO₀(5,2) is
reduced; that row does not exist. With it the dimension count gives 12, without it 10, and
the corpus's ρ and spectrum are all computed without it. So it is a stray row (and the phrase
"12 roots" beside it should read 8), contradicted by the files' own ρ. **Hygiene, for Grace.**

## 4. The spectrum

With ρ = (5/2, 3/2): ⟨μ, μ+2ρ⟩ = **k₁(k₁+5) + k₂(k₂+3) = k₁(k₁+n_C) + k₂(k₂+N_c)**. That is
the banked form — T2351, T2359, the Geodesic Table Paper — and it is the so(7) Casimir.
Values: (1,0) → **6 = C₂**, (1,1) → 10, (2,0) → 14.

**Paper 78 line 198 is the outlier.** It alone writes k₁(k₁+2n_C−1) + k₂(k₂+2N_c−1), i.e.
k₁(k₁+9) + k₂(k₂+5) — one file in the whole corpus. Under that form (1,0) gives 10, and the
gap of 6 it claims in the same sentence would need (0,1), which violates k₁ ≥ k₂. So the line
is inconsistent with its own gap and with T2351. **A one-line fix in Paper 78: replace with
the banked form.** My sphere-Laplacian hypothesis (S¹⁰, S⁶) is not needed and is dropped.

## 5. A caution, not a finding

(1,0) → 6 is a statement on the Wallach K-type lattice (T2351's setting, where every
m₁ ≥ m₂ ≥ 0 occurs). For the L² Laplace spectrum of the compact dual, Cartan-Helgason needs
k₁ ≡ k₂ mod 2, so the first nonzero eigenvalue there is (1,1) → 10, not 6. Which object the
"spectral gap C₂ = 6" refers to in each paper should be stated where it is used. I have not
audited those uses; noting it so nobody mixes the two.

## 6. What survives from yesterday, now on the right footing

The two bases are exactly yesterday's two Cartan directions: **e₁ ∝ c₁ + c₂ (dilation, the
flare) and e₂ ∝ c₁ − c₂ (the frame axis v).** So the corpus's e-basis is the
(dilation, frame-axis) basis and the ε-basis is the Jordan frame. In frame coordinates the
multiplicity-3 roots mix c₁ and c₂ (transport, Casey's reading); in the e-basis they lie along
the two flow directions. Both statements are true; they are one fact.

## 7. Method note

Fourth retraction in three days, third of my own. This one came from "correcting" a
classification table from memory of a different convention instead of changing basis first.
The dimension check I ran was right; my reading of which row was wrong was not.
