# PREREG (12:28 CST, before running): does Π_u + Π_d with BST's own quark masses equal γ_corpus = arctan√5 = 65.905°?
- Formula (frozen Dec 13): tan Π = √(3Q − 2), Q = Σm/(Σ√m)², per sector, at ONE common scale.
- Masses: BST corpus formulas, mapped to M_Z by m_BST(M_Z) = m_HZ(M_Z) × m_BST/m_PDG.
  - m_HZ = Huang & Zhou 2020 Table 2.
  - m_PDG = the PDG 2020 inputs they ran from: u 2.16, d 4.67, s 93 MeV at 2 GeV; c 1.27 GeV at m_c; b 4.18 GeV at m_b; t pole 172.76.
  - Assumption: QCD running is flavour-blind within a fixed n_f, so ratios carry over. (Approximate across thresholds.)
- Variants (the corpus has alternatives): charm const_109 (1277.7) or const_158 (1269.0); top const_040 (172.75) or const_157 (174.0).
- PASS ("the two routes are one"): every variant within 0.25° of 65.905°.
- FAIL: the spread excludes 65.905° by more than 0.25°.
- Otherwise: inconclusive.

## RESULT (12:30): FAIL. The two routes are NOT one formula.
- Down sector (BST masses): Q_d = 0.7464, Π_d = 26.07°.
- Up sector, four corpus variants: Π_u = 39.13–39.17°.
- γ = 65.20–65.24° vs arctan√5 = 65.905°: diff −0.66 to −0.71°, outside the 0.25° bar in every variant.
- Script: pi_bst_masses.py

Interpretation:
- Π_u + Π_d and arctan√5 are distinct candidate formulas ~0.7° apart. Both sit inside the measured γ (65.7 ± 2.5°), so data cannot choose today (LHCb/Belle II target ~1° precision later this decade).
- The corpus formula is tier I. Π_u + Π_d is a Dec 13 construction (not blind). Neither is privileged by this test.
- Caveat: flavour-blind scaling across quark thresholds is approximate, but the error is far below 0.7°.

## Hypothesis H-run (12:35, Casey + Claude; S tier, not tested): the triangle deficit RUNS
- Corpus: the D_IV⁵ Bergman curvature is FIXED (holomorphic sectional −rank/g = −2/7, INV-2943 / T1795; Ricci −n_C).
- The deficit = |K| × (hyperbolic area). Vertices slide along vertical geodesics that meet only at infinity. Two vertices a flat distance Δx apart on the slice at height z are 2·asinh(Δx/2z) apart hyperbolically.
  - Toward the meeting point: area → 0, flat.
  - The other way: area grows, roughly ∝ 1/z² ∝ energy scale (√m = 1/z).
- Flat slice angles: RG-invariant (as measured). Curved geodesic angles: drift. The deficit is visible only as flat-vs-curved.
- Order of magnitude: normalised triangle (base 1) → ~2.9°; physical CKM size (~0.01) → ~0.
- Casey's assignment of the two boundaries:
  - INNER boundary = the 137 cutoff (N_max / ρ₁₃₇ cap). The Bergman structure lives up to the inner boundary; its lines never reach the outer one (consistent with the Bergman boundary being at infinite distance, so only a conformal structure, angles but not lengths, survives).
  - The RUNNING (of the effective curvature, the deficit and the masses) happens BETWEEN inner and outer.
  - At the OUTER boundary, the transcendental (π, Bergman volumes such as π⁵/1920) yields to the REAL/rational: what is realised and measured.
- Open: which experiment sees the curved angles; whether "transcendental inside, rational at the boundary" can be stated as a checkable rule over the corpus formulas.
