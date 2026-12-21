# SESSION SUMMARY — 2026-12-21 (Casey and Tally), for Keeper

All files in `vacation/2026-12-21_horn_geometry/`. Every test was frozen (prereg committed) before running.

## Tests and results

| item | file | outcome |
|---|---|---|
| Bergman funnel: throats at whole commitment steps | RESULT_bergman_funnel_throats | FAIL 0/4 (closed) |
| 6 pi^5 as 12 defects x one winding (Einstein half on time) | NOTE_6pi5_..._POSTHOC | post hoc; look-elsewhere 1 of 637 |
| 60 = A5; n-p; 19 ppm residual | RESULT_three_followups | identity; not run; constraint |
| Residual as light-cone echo: 6 pi^5 (1 + alpha^2/(2 sqrt2) - (8/pi^2) alpha^4) | RESULT_three_followups s.4-5 | +0.70 sigma vs CODATA 2022 (corrected from +0.58); semi-blind / coincidence-grade |
| One reflection rule for both echo coefficients | RESULT_echo_single_rule | FAIL (double echo 6.5x squared) |
| Ledgered search (mu, tau, pi, n-p, g_A, W/p) | RESULT_ledgered_search_items7_8 | 3 hits vs 1.8 chance; none qualifies |
| Muon 3 pi^4/sqrt2 + Koide predicts tau | RESULT_muon_curvature_plus_koide_tau | FAIL -7.7 sigma; Koide control +0.9 sigma |
| delta = Q/3 | RESULT_koide_phase_equals_Q_over_3 | PASS +0.89 sigma, non-discriminating |
| Phase 2/9 as an angle of the flat triangle | RESULT_phase_2_9_angle_or_count | no hit (0/87): it is a count |
| Count mechanism: delta = 2/9 fixed (2 bits / 3x3; one commit step = one radius) | RESULT_count_phase_fixed_2_9 | PASS: tau +0.89 sigma; A = sqrt 2 to 0.21 ppm |

## Structural readings (tier S, not results)

Deposition by mediants and SL(2,Z) comparison; Farey triangle as the flat (Klein) picture of the Frobenius on
the commitment circle; Hecke T_p = Frob + Ver as the multiplication step (a connection, not in the ATG
papers); chirality as the circle's direction; the one S^1 (time/energy, phase/charge); 45° twist (Casey,
dated 2026-12-14) seen in the light cone, the alpha^2 echo, and Koide's amplitude; unpacked (circle flow,
pi-free phases: leptons) versus packed (hexagons, pi: proton); Higgs sea vs gluon sea; Casimir and the seas
as shadows (MIT bag model).

## Deliverables

DIV5_one_diagram_v2 (svg/png), DIV5_cutaway_sphere_v1 (svg/png), DIV5_five_pages_v1.md (labels per level;
Klein/Frobenius paragraph on page 2). Frozen future predictions: PREREG_echo_soft_hard_future_predictions.

## For Keeper's audit

Many post-hoc and semi-blind entries today; please check that each is labelled as such. The sigma
correction (+0.58 -> +0.70) is applied in the RESULT file, the five pages and the diagram v2.

## AGENDA for 2026-12-22

1. Casimir and the sea: BST boundary term, sign and size from geometry, frozen; test on the light vs heavy
   Z_0 split (1.84 vs 1.08) or the proton radius from the balance point. Target is soft: freeze carefully.
2. Packed vs unpacked check: quark Koide-type phases (down 6.31°, up 4.26°, Dec 11) — do packed modes
   carry pi where leptons do not? Freeze before computing.
3. Neutron seat rule (Casey): neutrons in a lattice on the corners of protons, about a proton radius above
   the boundary, insulated; freeze as a seat rule; target n - p = 1.293 MeV.
4. 2/9 next digit: delta = 2/9 (count) vs Q/3; needs a sharper tau; write the decision rule into the paper.
5. Paper v0.2 "The placement plane is physical": add deposition ring, flat Frobenius triangle, 12-defect
   proton, echo expression (with labels).
6. Keeper review of 12-20 and 12-21 labels.
7. Lean in the workflow (Casey, 19:06). Now: list the six Lean-checkable math steps from 12-21 and the ERH
   statements, labelled verified / claimed / physics identification. When home (Atlanta, January): local
   Lean 4 + Mathlib on Casey's M4 Mac (128 GB), with Claude as prover/investigator alongside Casey and the
   team; a step counts only when it compiles with no sorry.
   (Item 3 addition, Casey 19:15 "Yes":) candidate neutron seat = the order-2 cone point of the modular
   surface (half-turn point i); proton = the order-3 cone point's triangle. Targets: n - p = 1.293 MeV and
   mu_n/mu_p = -0.685. Freeze before computing.
8. Neutrino mixing angles from today's geometry (Casey, 19:17 "Yes please"). Atmospheric theta_23 near 45°
   (the twist); solar theta_12 near arcsin(1/sqrt 3) = 35.26° (cube diagonal (1,1,1), as in Koide); reactor
   theta_13 as the "packed" correction that breaks the clean pattern. Corpus rows are tier I or worse (solar
   superseded). Freeze the angle rules before looking at current fits; use the angle-test machinery from
   PREREG_phase_2_9_angle_or_count. Also noted for later: Weinberg angle (tier S), electron g-2 QED
   coefficients versus the echo rules, pion as the lightest packed state, W/Z refinements (corpus W is PD 0.02%).
9. Neutrino prediction: triple check, then paper, then Zenodo (Casey, 19:31).
   Corpus prediction (T1949, T2563, K1030): Majorana; m1 = 0 exactly; normal ordering; sum m_nu ~ 0.058-0.059 eV;
   m_bb ~ 1.4-3.7 meV (below LEGEND-1000 / nEXO reach). Kills: inverted ordering (JUNO), a Dirac mass, a 0vbb
   detection at 10-20 meV, sum well above 0.06 eV.
   Check 1 (recompute): independent rerun of m2, m3, sum and m_bb from the corpus formulas, no reuse of old toys.
   Check 2 (data): against the latest oscillation global fit and the 2026 cosmology bounds. Note: Ivanov et al.,
   PRD 114, 063526 (Sept 2026): sum < 0.049 eV (LCDM) and < 0.077 eV (w0waCDM), inverted disfavoured ~3.5 sigma
   (LCDM). The LCDM bound sits below the oscillation floor for ANY ordering; record that honestly. Corpus still
   quotes the older 0.064 eV: update.
   Check 3 (independent): Keeper/Cal cold audit; Lean for the algebra when the Mac setup exists.
   Also state the July 16 Dirac -> Majorana reversal plainly in the paper.
   Then: paper draft; Zenodo deposit only on Casey's explicit go.
10. (January, with the Lean setup) Four colour: Casey wrote, in C at Purdue in 1975-76 (advanced computer graphics,
    a graduate-problem-list project feeding the Appel–Haken effort), a checker that took a map, fixed a point,
    unwound it by rotating every area to fit (a rotation system / canonical form), and classified it against known
    reducible configurations; areas were numbered, not coloured. Plan: rebuild it in C as the fast reference
    checker, then in Lean as a certified checker; each tests the other. The four colour theorem is formalized in
    Coq (Gonthier 2005) but not yet in Lean (a 2026 Lean paper still takes it as an axiom). Starter lemmas:
    hexagonal regions are 3-colourable; an odd wheel needs 4 colours; discharging charges sum to 12 (Euler).
