# SESSION SUMMARY 2026-12-15 (Casey + Claude iPad) — for Keeper (Plan C)
*09:59–18:56 CST. Files in vacation/2026-12-14_arithmetic_boundary/. All commits are LOCAL ONLY: push blocked (repo not attached to this session). Commits 9a7851ab … this file.*

## 1. Built today (files)
- DEF_Frobenius_Functional_Definition_2026-12-15.md: definition section for the Plan B paper (Sec. 1–Sec. 5.4).
- PREREG_gamma_lattice + RESULT_gamma_lattice (+ gamma_lattice.c).
- EXACT_FORMULAS_TABLE (+ exact_formulas_table.py): exact BST mass formulas vs PDG/FLAG 2024.
- EXPLORE_compaction_circle (post hoc throughout).
- PREREG_lift_rule (A1–A4) + RESULT_lift_rule (A–A5) (+ lift_rule.py, sphere_measures.py, thomson_relax.c).
- PREREG_higgs_wilson_line (NOT RUN; next session).

## 2. Genuine results (mathematics or computed with controls)
- Frobenius as a guided mode (D): T² − aT + p; propagating ⇔ a² < 4p; Hasse = cutoff; resonant ⇔ supersingular (α⁴ = p²); at 137, y² = x³ + B gives α = i√137.
- Projection triangle vertices (Casey): interior q = 1 (F₁), inner q = n, outer q = −1 = the ℤ₂ gluing of the Shilov double cover; the ℤ₂ splits as a fiber half-turn (inside) plus the S⁴ antipode (external contact).
- Born rule form from guide orthogonality (Parseval); one-mode-per-commitment is the BST postulate.
- m_s/m_d = 20 vs FLAG 19.94 ± 0.33 (scheme-independent): PASS.
- Thomson-137 ground state: exactly 12 pentagons + 125 hexagons, no scars; topological charge exactly 1.
- Dimension counting on spheres (M = 137 … 18,769): area deficit = 2 × frequency deficit; volume = 3×. Bag balance in d dimensions: scalar share of mass = 1/(d+1) (¼ in 3D; = Ji's trace-anomaly share).
- Textbook GR equivalence: "confinement radius ∝ local clock rate" ⇔ γ = 1.

## 3. Unexpected structure (seen, not pre-registered; worth a frozen test)
- After the circle step (ζ(2)/137² on the Koide radius and phase), the μ/e and τ/e remainders are EQUAL (+241.8 / +251.0 ppm): an electron-only offset; m_τ/m_μ then lands at +0.18σ.
- Both Koide-circle offsets of the exact ratios (radius 8.64, phase 8.82 ×10⁻⁵) ≈ ζ(2)/137² = 8.76×10⁻⁵.
- The γ lattice: R2 gives C = 1 + (kℓ)²; γ = 1 ⇔ ℓ ≈ λ/2π = the reduced wavelength (now read as the confinement radius; candidate for open item 14).

## 4. Post-hoc matches — NOT evidence (look-elsewhere applies)
- 3ε (volume deficit at 137²) = 242.87 ppm vs electron 241.8 (same coincidence as the "137/3" flag).
- 241.8 ppm ≈ α/30; RSA jam 0.5471 vs sin²θ₂₃ = 75/137; hexagonal 5/6/7 vs n_C/C₂/g; Koide phase ≈ 2/9 (Brannen).

## 5. Clean failures (pre-registered)
- γ lattice: R1 fails (shape b^(−1/2)); R2 shape passes but size needs kℓ ≈ 1 (not yet derived).
- Lift circle → sphere (energy ×46; amplitude wrong sign); topological-charge lift (×91); scaled cutoff 137² primary (−6.6 / −13.5 ppm, wrong sign).
- Proton with 3ε: P1 −261.6 ppm, P2 −18.8 ppm (unchanged). Quarks lifted 1D → 2D → 3D: +162/+175 ppm or wrong sign. The proton's 18.8 ppm is unexplained.

## 6. Corpus items to check (Keeper)
- K1242 quotes the muon at ~1580σ; with PDG 2024 errors it is ~5×10⁴σ (conclusion unchanged).
- The down-type ladder 840 / 42 vs data: at mixed scales 42 is ~7% low and running widens it; the "closed" status needs a common-scale check.
- Mass definition: exact lepton values sit between pole and running ratios (at 5.8% and 1.6% of the way); K1242's σ-scoring assumes pole masses.

## 7. Casey's positions recorded today (see DEF Secs. 1–5.4)
Frobenius ↔ F₁ as shadows; the 137-fiber bundle; Born sorting; the confirmation light (phase + helicity complementary to the contact); failed windings = magnetic endpoints (KK monopole), radiate away; mass = resonant closed winding; gravity = boundary neutralising a commitment deficit; Regge interior (Casey's framing); the cycle (unfreeze → descent → freeze-out jams → information); big bang ≈ neutron decay; scale invariance; the scalar field at every dimension; Higgs = closed windings (Wilson line), F₁ as the phase algebra; hyperbolic circles = K, A, N.

## 8. Open items (priority)
1. Run PREREG_higgs_wilson_line (stages 1–2, 8 cells).
2. Derive ℓ = ƛ (hole spacing = confinement radius) and re-run the γ lattice with the finite-difference correction (kℓ ≈ 1.05).
3. Derive k = 2 (native area deficit; √ projection).
4. The proton's 18.8 ppm: a new mechanism (confined-quark sector); f_N ≈ 0.3 as a constraint on "slowed time ⇒ Higgs coupling".
5. Area → volume canonical object; Frobenius-map test of the 5/7 defect claim; the three Kaluza–Klein obstacles (charge/mass, chirality via orbifold, moduli).

## 9. Evening addendum (18:56–19:58)
- Higgs pre-registration H1/H2: twist i outward, −i on the return (α = π/2; round trip +1); the ℤ₂ stays with the fiber half-turn + S⁴ antipode; chirality = lifts always rotate the same way. Casey: Higgs = the potential sea gaining mass from curvature near the dimensional boundary (anchors: Randall–Sundrum; AdS mass–dimension relation; Breitenlohner–Freedman bound).
- Pattern (S, check before use): the corpus lepton addresses equal the three canonical AdS/CFT scalar points for d = 5: τ = 0 (trivial), μ = 3/2 = (d−2)/2 (unitarity bound, massless field), e = 5/2 = d/2 (BF bound). The e–μ gap (= 1) is dimension-independent. Fermion bounds ((d−1)/2) still to check.
- PREREG_137_ladder_2026-12-15.md (committed before any corpus search): GF(2) primitive trinomials of degree n + 2, prime-valued (Chebotarev: aliasing-free sampling), ≡ 1 mod 4 (contains i), smallest → n = 3: 37, n = 4: 97, n = 5: 137; n = 6 is empty by Swan's theorem (no irreducible trinomials of degree ≡ 0 mod 8). Chain from the 2D base stops at 5. Out-of-sample test: 37 and 97 as derived scales at levels 3 and 4 in the corpus. NOT YET SEARCHED.
- Hopf fibrations as higher-dimensional "bundles" with a wall (Adams: only four, from the division algebras). Optics: the Hopf map is the Poincaré-sphere geometry of polarized light (helicity = base, phase = fiber; Berry phase = twist), matching the confirmation light's two channels. Cutoff reading: the lowest Landau level on Haldane's sphere holds N_φ + 1 states (137 with 136 flux quanta; cf. F₁₃₇ = μ₁₃₆ ∪ {0}); the quaternionic (S⁴) lowest levels are tetrahedral numbers, which are never prime.
- Casey 19:57: "137 bits sampling, that's sufficient. Only prime, and there is 2D QM: it's fully discrete." Reading: the only prime (aliasing-free) cutoff in the Hopf ladder is at the 2D circle-fiber level = 2D QM, fully discrete; higher levels are composite and geometric (GR 3D).
- Precision note: 137 STATES on the circle = log₂137 ≈ 7.10 bits of phase resolution (just over the 7-bit GF(2⁷) word); "137 bits" would be 2¹³⁷ states.
- Open: the 136 twists (candidate: the 136-step multiplicative circuit generated by 3); the octonionic (8D) lowest-level counts (expected composite, unchecked); the corpus search for 37/97.
