# Session summary for Keeper — 2026-12-16 (Casey + Claude)
All tests pre-registered before computing unless marked. All commits local (not pushed): da20aac3 … 3381f331.

## Requests for Keeper (decisions / corpus fixes)
1. **Proton spin: corpus holds two values.** ΔΣ = N_c/(2n_C) = 3/10 (BST_AxialCoupling_gA, BST_Koons_Substrate_Constants) vs Σ = N_c/c₂ = 3/11 (outreach one-page, README). Data cannot separate them (PREREG_proton_spin_2026-12-16: both pass COMPASS 0.32±0.067 and PNDME 0.286±0.095; vs ETMC 0.382±0.030: 3/10 −2.7σ, 3/11 −3.6σ). Please pick one, with its derivation.
2. **Weinberg angle bookkeeping.** 3/13 vs ŝ²_Z = 0.23129 ± 0.00004 is a **13σ** miss on the angle, even though the masses pass (item B). Outreach must not say "3/13 matches the measured angle".
3. **Look-elsewhere (D4) — affects all outreach framing.** Only 6π⁵ has look-elsewhere weight at its complexity (0 other size-≤4 expressions within 18.8 ppm; chance 0.0045). 3/13, Route B, 20, 207, 3479 match at chance level for their size. Their evidence must be the derivation, not the closeness. 6π⁵ is Lenz 1951; BST's claim is the derivation. (RESULT_look_elsewhere_2026-12-16.)
4. **Errata (my chat arithmetic, conclusions unchanged):** 3/13 miss on ŝ² is 13σ (I said ≈110σ, H8 prereg text); 32/137 is ≈58σ (I said ≈600σ).
5. **Four-color:** Casey will submit the surviving lemmas (Middle-Strict, Lemma C) to Lean. Statements to be agreed first.

## A. Failures / unsound constructions (record)
- 137 prime ladder (37→97→137): corpus search FAIL. Supports "one Frobenius, iterated" over "new prime per lift" (open, testable).
- Higgs as continuous Wilson-line potential: Stage 1a (flat SU(2)) unbroken; Stage 1b (Gauss-phase frustration) unbroken and the construction is a lattice artifact. Casey's reading adopted: at contact, arithmetic is sufficient (character orthogonality: no contact ⇒ Σχ = 0; contact ⇒ |g| = √137 every channel; quartic Jacobi sum 11+4i = Frobenius of y²=x³−x over F₁₃₇).
- Contact triangle 11²+4²=137 read as the Weinberg angle: 20.0° vs 28.2°, FAIL. Doubling to 32/137 is post hoc, worse than 3/13, and gives m_W = 79.83 (FAIL). Same asymmetric-doubling trap as K1358.
- "8+2+1 = 11" channel-order reading of 11+4i: fails on p = 41, 73, 89 (coincidence at 137).

## B. Passes (with limits)
- **Electroweak skeleton (H8):** PDG M_W² = ρ̂ ĉ² M_Z² with ŝ² = 3/13 → M_W = 80.382 GeV (+0.97σ vs 80.3692±0.0133); control with measured ŝ² −1.1σ. Route B m_H = 125.34 (+1.3σ). The 3D-running gap (tree 79.98 → 80.37) is closed by ordinary SM loops (ρ̂). Weak pass: M_W far less precise than ŝ².
- **Higgs → ℓℓ with BST masses:** pass, non-discriminating (stated before computing).
- **Octet spin ratios (relativistic legs, MIT bag factors, untuned):** Σ/N 0.935 (+0.1σ), Ξ/N 1.26 (−1.1σ) vs lattice 0.92±0.13, 1.61±0.33. Consistent picture: information baseline 3/10 + kinematic ratios. Ratios cannot test the baseline.

## C. Interpretation recorded (DEF Sec. 7 items 15–17; nothing derived)
- 15: leptons commit to both boundaries (full flow); KW strata e/μ/τ = stages of one flow (reconciles K880); quarks = inner-stage carriers (confinement = incomplete flow).
- 16: spin = lift coefficient; quantized exactly at the 2D→3D lift (π₁(SO(2)) = ℤ vs π₁(SO(n≥3)) = ℤ₂); ΔΣ = 3/10 read as 3 legs / 10 real directions. Guard: F808 — do not equate spin-½ with the Shilov ℤ₂.
- 17: a point = 2 radii + 8 orientation (generic stabilizer SO(3)); 2D 1×4 = Hopf (phase × Bloch direction); no preferred frame ⇒ Noether.
- Channel table of F₁₃₇^×: orders | 136 = 8·17; 8 orientation (2-power) + 128 content channels; Parseval 135·137 + 1 = 136².

## D. Leads worth a derivation
- d/10 equipartition (3/10): K irreducible on p (10 real dims) ⇒ Schur ⇒ any 3-dim slice gets 3/10; equivalently max-entropy + additivity. Sketch: DERIV_sketch_d_over_10 (this session). Open links: spin as the K-invariant quadratic on p; identification of the 3 legs.
- Extra symmetry 21 − 10 = 11 (5 conformal + 6 fifth-dimension) enters as broken symmetries whose breaking is mass (trace anomaly). Testable via the proton's trace-anomaly share.
- Lift = iterated Frobenius (F₁₃₇ → F₁₃₇^k): needs a rule naming the power per dimension.

## Evening addendum (18:13–18:45)
- D3 (semi-local Weil, 137 cap): validated machinery; Connes–Consani replicated (primes ≤ 7 → first 10 zeros); quad-precision C version (weil_quad.c) recovers zero 1 to 1e-31. Tests (a),(b) UNDETERMINED: precision floor reached by p ≈ 29 (double and quad). Multi-precision run set aside.
- **Decision (Casey 18:45): 137 is a FIELD LIMIT** — a ceiling on q (field size), not a cutoff on which primes enter ζ. ζ over ℚ has no field-size parameter, so a ζ-side 137 test is nearly uninformative when null. Arithmetic gives the exact MECHANISM at the field size (Gauss/Jacobi = Frobenius, count positivity, iterated lifts) for every prime of the right type; the CHOICE of 137 must come from the geometry (D_IV⁵), via the evidence ledger.
- Function fields (curves over F_q) kept as an exact testbed for the mechanism (count form, lifts as iterations).
- Paper draft: T5 prime side as a count of commitments (dictionary).

## Late addendum (19:05–19:56): the 137 thread
- A3 (×n_C): literal reading H⁰(Q⁵, T_Q ⊗ O(2)) = 330 — duplicates K1405 (missed by Claude when writing ledger v0.1; corrected v0.2).
- Generation-cube route recorded (DEF_generation_cube_route): faces = lifts 2→3, 3→4, 4→5; rephasing theorem: a nearest-neighbour Frobenius ladder gives NO CP violation (needs a direct Frob² channel). Parked: fields per face not forced.
- 137 as one fact: x⁷ + x³ + 1 (T1384) = information form 2^g + N_c² = F₁₃₇ channel split; Mihăilescu forces the middle exponent given an independent 9. The 18 degree-7 irreducibles give equivalent codes; 10 give primes at x = 2.
- Option (b): Λ•V ⊕ S ⊕ 1, each term natural for Spin(7) (PASS); 137 not an irreducible Spin(7) dimension (FAIL as one irreducible).
- **Best position tonight:** 137 = dim of the one-point extension Cl(V)[S] (V = degree-1 sections of Q⁵, S one spinor chirality). One algebra; requires one chirality (corpus-derived) and one adjoined point — Casey: the contact point of the commitment circle, also the vacuum. Look-elsewhere: 137 is 1 of ~7 natural Clifford constructions; the one-point rule must be derived. Keeper: please rule on tier and on retiring 27×5 in favour of this framing.
