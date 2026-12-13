# Session summary — 2026-12-13 (Casey + Claude). Entry point for Keeper. Tomorrow: PLAN_2026-12-14.md

All detail is in SPEC_4coord_Polar_Records_v1_2026-12-13.md (Secs. 1–14), NOTE_Z6_Lock_from_Polar_Windings_2026-12-13.md, and the scripts in this folder. Tiers per CLAUDE.md.

## Results
1. **Z6 colour–charge lock from polar windings: PASS (D-level check; partly built in).**
   - Thirds-of-a-turn = colour; half-turn = sign = chirality.
   - 9 SM fields OK; 38,759 composites, 0 violations.
   - Not built in: the half-turn lands exactly on the left-handed fields.
   - z6_lock_check.py
2. **4-coordinate record spec.**
   - Records are null: tan φ = v/a∥ = √(3Q − 2), with Q = Σm/(Σ√m)².
   - Leptons x₄ = 0 (Koide); quarks have imaginary x₄; composites real.
   - Casey's answers: √m is a projected radius; addition inside, multiplication at the boundary; CP from the imaginary x₄.
3. **PREDICTION, pre-registered (I/C): no leptonic CP violation, δ_PMNS ∈ {0°, 180°}.**
   - Neutrino Q < 2/3 for every allowed mass, so x₄ is real.
   - Implies normal ordering. NuFIT 6.0 NO δ = 212 +26 −41° is consistent.
   - Decisive: DUNE / Hyper-K.
4. **Quark CP angle (I, not blind):**
   - φ₃ = γ = Π_u + Π_d = 65.44° at M_Z, where Π = Lobachevsky's angle of parallelism of each sector record's depth.
   - Measured: world average 65.7 ± 2.5°; LHCb 2026 63.2°.
   - Sum rule from Casey: antirecord = conjugate + half-turn; the two records meet only at the vertex.
   - INPUT CORRECTION logged: the earlier 0.441/0.740 values were from mixed-scale masses.
5. **Slice triangle, FROZEN 16:05 (S/I):**
   - φ₁ = β = 45°/2 = 22.5° (top at full extension; post-hoc Dec 11, now motivated);
   - φ₂ = 92.1° (flat closure);
   - (ρ̄, η̄) = (0.159, 0.348), each ±1.2σ.
6. **T1 scale invariance: PASS, weak** (γ 65.44 / 65.38 / 64.96° at M_Z / M_t / 10⁵ GeV). t1_scale_invariance.py
7. **A = √(Q_null/Q_full) = √(2/3) (I, motivated, not blind).**
   - Zero-parameter CKM: λ −1.3σ, A −1.0σ, |V_td/V_ts| +0.7σ, J = 2.94e-5.
   - a_and_ckm_check.py

## Picture (Casey, S): "flat to not flat"
- Conformal Poincaré projection: angles are kept, lengths scale by 1/z.
- √m = 1/z, so mass = height, mass ratios = vertical distances (η: 1→2 adjacency; 2→3 = √2, 2, √8). Heavier particles mean longer lines to closure.
- The up/down slices are each flat but meet with a phase: CP = SO(2) holonomy (area phase), one traversal order (handedness).
- Bulk = wiring, boundary = realization (holography / Šilov).
- Endpoints close only at infinity.
- Euler aside: the p = 1 point count of Q⁵ is 6 = χ(Q⁵) (true for every odd quadric; identification only).

## Open / next tests (proposed)
- T-PMNS (blind): neutrino mixing angles from the same projection. Freeze the formula first.
- T-Σmν (blind): neutrino heights → absolute mass scale / Σm_ν (cosmology: DESI/Euclid; KATRIN).
- T3-holonomy (blind): J as the SO(2) area phase in D_IV⁵ curvature units, independent of A.
- T1-sharp: compare our γ drift (−0.48° to 10⁵ GeV) with the SM one-loop drift (Luo & Xing 2010).
- T2 (waiting on data): φ₂ = 92.1°.
- C3: meson (contact) vs baryon (completeness) combination rule.
- Tower χ check: p = 1 values across D_IV¹ ⊂ D_IV³ ⊂ D_IV⁴ ⊂ D_IV⁵.
- Read arXiv:2607.27315 ("Very Nearly Right Theory of Flavor": UT angles ≈ simple fractions of π) before any claim.

## Addendum 16:30 — Test 6 (Euler tower, for fun). euler_tower_check.py
| | compact dual | χ (p = 1) | p = 2 | p = 3 |
|---|---|---|---|---|
| D_IV¹ | Q¹ = P¹ | 2 | 3 | 4 |
| D_IV³ | Q³ | 4 | 15 | 40 |
| D_IV⁴ | Q⁴ (Klein quadric) | 6 | 35 | 130 |
| D_IV⁵ | Q⁵ | 6 | 63 | 364 |
- Verdict: NO new information. χ(Qⁿ) = n + 1 (n odd) or n + 2 (n even) for any quadric. That 2 = rank at the bottom and 6 = C₂ at the top is identification only. The p = 2 column (3, 15, 35, 63) is exactly the small-number trap; do not use it.
- One structural (standard-math) observation worth keeping:
  - χ does NOT grow from D_IV⁴ to D_IV⁵ (6 → 6).
  - Q⁴ is the Klein quadric, whose middle cohomology has TWO classes (the α- and β-planes of twistor theory, i.e. self-dual / anti-self-dual, the two handednesses of 4D).
  - In Q⁵ they fuse into ONE class.
  - Reading (S, speculative): the visible slice (D_IV⁴, SO(4,2)) carries both handednesses; the full D_IV⁵ admits only one. Compare Casey's "only one traversal order".

## Addendum 16:40 — Tests 1 + 2 (neutrinos). Formula fixed by Casey BEFORE computing. neutrino_overshoot.py
Casey (16:31):
- Neutrinos are bookkeeping: the real-number residue that cannot commit.
- The angle is how far the lines diverge on the other side of the boundary (the "overshoot").
- Guess: the angle is 45° (commitment circle / light cone).
- Lightest mass "probably 0.1" (eV assumed by Claude; unit to confirm).
- (Also a 3/5 vs 5/3 small/big intuition, not used.)

Frozen rule: real x₄ → real rotation, tan φ_ν = √(2 − 3Q_ν), compared with the atmospheric angle θ₂₃. Splittings from NuFIT 6.0 NO.

Results:
| m₁ (eV) | φ_ν | Σm (eV) |
|---|---|---|
| 0 | 26.25° | 0.059 |
| 0.005 | 40.76° | 0.066 |
| 0.0233 | 44.36° | 0.104 |
| 0.1 | 44.99° | 0.312 |

- Casey's two guesses are mutually CONSISTENT: 45° ⇔ quasi-degenerate ⇔ m₁ ≈ 0.1 eV gives 44.99°.
- But Σ ≈ 0.31 eV is EXCLUDED by cosmology in ΛCDM (DESI DR2 + CMB: < 0.064 eV, < 0.112 eV with NuFIT); KATRIN (< 1.35 eV) allows it. Verdict for "m₁ = 0.1 eV": disfavoured.
- Inverting with the measured θ₂₃ = 43.28° (sin² = 0.470):
  - m = (0.0126, 0.0153, 0.0519) eV, Σm = 0.080 eV;
  - ±1° in θ₂₃ gives Σ 0.072–0.100 eV.
- PREDICTION (I/C): Σm_ν ≈ 0.08 eV (0.07–0.10), normal ordering, m₁ ≈ 0.013 eV.
  - Above DESI's ΛCDM baseline (< 0.064), which itself sits below the oscillation minimum (0.059) in tension.
  - Inside DESI+CMB+NuFIT (< 0.112) and DESI's m_l < 0.023 eV.
  - Decisive: next DESI / Euclid / CMB-S4 releases; Project 8 (long-term).

## Addendum 16:45 — Are the neutrino overshoots related to √2? (Casey)
- FIRM: neutrinos CANNOT share the charged-lepton step η₂₃ ≈ √2. Oscillation data cap η₂₃(ν) ≤ 0.880 (reached at m₁ = 0).
- The inverted point (Σ 0.080 eV) has η₂₃(ν) = 0.611 and √(m₃/m₁) = 2.03. Within ±1° of θ₂₃ the ratios span m₃/m₁ ≈ 2.5–6, so ANY small number fits. No claim.
- Allowed √2 candidate: half the charged-lepton step, η₂₃(ν) = √2/2 = 1/√2 (overshoot = half step).
  - Gives m = (0.0089, 0.0124, 0.0511) eV, Σ = 0.0725 eV, φ_ν = 42.42° vs θ₂₃ best fit 43.28° (≈ −1° , within the current error).
  - NOT blind: Claude estimated it before writing the rule down.
  - Two predictions from one rule: Σ ≈ 0.073 eV AND θ₂₃ ≈ 42.4° (lower octant). Both testable: DESI/Euclid; DUNE/JUNO/Hyper-K on θ₂₃.

## Addendum 16:50 — Mass as overshoot (Casey, S)
"A radius error. Maybe this overshoot is why mass exists; if they resolve to points, no mass."
- Massless = the record closes exactly to a point on the light cone (45°): pure null, one traversal order, a single handedness.
- Mass = residual radius (√m = radius) = failure to close exactly. An overshoot lets the line come back around, which couples the two handednesses.
- Matches standard physics: a mass term is exactly a left–right (chirality) coupling, and massless fermions have fixed handedness.
- Consequence (I/C): every non-committing record overshoots, so the LIGHTEST NEUTRINO IS NOT MASSLESS (m₁ ≈ 0.009–0.013 eV in today's candidates).
  - Observable via Σm_ν > 0.059 eV (the normal-ordering floor with m₁ = 0); today's candidates give 0.073–0.080 eV.

## Addendum 16:55 — CORPUS CHECK (should have been done before the neutrino tests). FLAG FOR KEEPER.
Claude did not read data/bst_predictions.json before the afternoon neutrino work, against Casey's standing order. Findings:
1. pred_017 (tier ABSOLUTE, K1700): proton exactly stable, τ_p = ∞, by EXACT INTEGER BARYON WINDING (T1922/T296).
   - Casey's "protons don't decay" is the corpus position.
   - Claude's "open, not shown" in chat was wrong about the corpus. Its "three-record completeness as an unbreakable winding" is the corpus mechanism.
2. pred_003 (tier S, untested): m_ν1 = 0 EXACTLY, normal ordering, Σ = 0.0588–0.0590 eV.
   - **CONFLICT:** today's 16:40–16:50 neutrino results (m₁ ≈ 0.009–0.013 eV, Σ ≈ 0.073–0.080 eV, "lightest neutrino is massive") contradict pred_003.
   - Per the corpus record (2026-11-07): DESI DR2 + Lyα FS + CMB (ΛCDM) gives Σ < 0.0592 eV (arXiv:2607.27410), which FAVOURS pred_003 and DISFAVOURS today's 0.073–0.080 (ΛCDM-conditional; relaxes to ~0.16 eV under dynamical DE, per K1032).
   - Verdict: the 45°-overshoot neutrino mass rule and the "mass = overshoot ⇒ m₁ ≠ 0" consequence are currently disfavoured AND conflict with a banked corpus prediction. Treat as WITHDRAWN pending Keeper. Keep only as a falsifiable alternative if wanted.
3. δ_CP (PMNS): the corpus notes say δ near 180° matches NuFIT (NO), with δ formula rows unresolved.
   - Today's "no leptonic CP, δ ∈ {0, π}" is CONSISTENT with that, and adds a mechanism (real x₄ ⇒ no phase).
   - Normal ordering agrees with pred_003.
4. The corpus already has PMNS forms (sin²θ₁₂ = 42/137, sin²θ₁₃ = 1/45 or 3/137) and m_ν3 = (10/3)α²m_e²/m_p at −3.8σ. Any future PMNS work from the projection must be compared with these FIRST.

## Addendum 17:00 — corpus items for Keeper + n/p (Casey: "the proton/neutron ratio was the inverse of committed/uncommitted")
- K1797 (2026-08-22): Wolfenstein A is OPEN in the corpus. The open CKM sector = the un-committed fraction ‖(1−P)χ‖² ≈ 0.0017 (≈ V_cb²); smallness derived via λ² = 1/20.
  - Today's A = √(2/3) (Sec. 14 of the SPEC) is a CANDIDATE for that open slot. Keeper to adjudicate against the P-projection route.
  - Note: today used λ = √(m_d/m_s) = 0.2241; the corpus uses λ² = 1/20 (λ = 0.2236).
- n/p vs the fill fraction f = N_c/(n_C π) = 3/(5π) = 0.1910 (committed share; RealityBudget note):
  - n/p = f ⇔ p/n = 5π/3 = 5.24 ⇔ equilibrium freeze-out e^{−Q/T} at T = 0.781 MeV (Q = 1.2933 MeV). Textbook freeze-out is ~0.7–0.8 MeV.
  - Alternative n/p = f/(1−f) = 0.236 gives T = 0.895 MeV.
  - Caveat: freeze-out is gradual. The full-calculation frozen ratio is lower (~0.15–0.16 before decay; ~1/7 at BBN after decay). Which "moment of commitment" is meant decides the match. NOT a result; S-tier observation.

## Addendum 17:05 — Neutrino "rest angle" (Casey, S)
"A neutrino in its rest angle has 0 mass. They oscillate, show different faces, and hence shift mass."
- This agrees with pred_003 (m₁ = 0) and reconciles the overshoot picture: the rest angle is the one record that closes exactly, so it is massless.
- Standard-physics precision: the mass values (m₁ = 0, m₂, m₃) are fixed; the FACES are the flavour states (ν_e, ν_μ, ν_τ), each a mixture of them. What "shifts" is the effective mass a face shows.
- In the projection picture, the real x₄ rotation (Sec. 7 / tests 1–2) IS this face rotation: the PMNS mixing.
- Effective masses with m₁ = 0 and corpus PMNS (sin²θ₁₂ = 42/137, sin²θ₁₃ = 1/45):
  - β-decay face m_β = 8.9 meV (not found as a corpus row; candidate to file);
  - 0νββ m_ββ ∈ [1.52, 3.70] meV is already pred_127.
