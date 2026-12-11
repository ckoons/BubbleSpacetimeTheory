# Graph RH on commitment graphs; D_IV^5 as a "shtuka" (Casey + Claude iPad session, 2026-12-11)

**Start with SESSION_SUMMARY_2026-12-11.md.** Speculative work (filed in vacation/ at Casey's request so Keeper can find it; would normally sit in the private notes/maybe/). Not yet reviewed by Keeper. Start with CONCLUSIONS_2026-12-11.md.

| File | What it is |
|---|---|
| CONCLUSIONS_2026-12-11.md | Summary: established mathematics, experimental findings, withdrawals, meaning, next steps |
| SPEC_RH_Demonstration_Commitment_System_2026-12-11.md | Engineer's spec (Casey's method): requirements R1-R6, acceptance tests T1-T7, build paths (A) substrate and (B) BST lattice |
| PREREG_Ihara_Commitment_Graph_2026-12-11.md | Every pre-registration and every result, in order (Sec. 5b to Sec. 5x), including kills and post-hoc labels |
| NOTE_Lie_Contact_Bridge_Substrate_to_SO52_2026-12-11.md | Lie-contact bridge: substrate contact = restriction of 7-coordinate SO(5,2) contact; offset rule; Sp(4,Z) slice |
| PREREG_pneighbor_Hecke_2026-12-11.md | Kneser p-neighbour / Hecke run on I_7 (definite partner of I_5 + (-I_2)) |
| NOTE_Hadrons_as_Lie_Contact_and_Completeness_2026-12-11.md | Mesons = Lie contact (q,q̄ touch; q,q cannot), baryons = 3D completeness; visible particles on the equatorial S^3, i.e. the SO(4,2) / D_IV^4 slice |
| NOTE_Gamma_from_the_Tower_2026-12-11.md | Gamma from the tower D_IV^1 in D_IV^3 in D_IV^4 in D_IV^5: substrate forces (2,3,7) over Q(cos 2pi/7); lifted form (5,2)/(7,0) verified; cocompact Gamma; 'only real terms express' = Galois-fixed, zeta_K = zeta L(chi) L(chibar) verified; QED-lane cusp conflict flagged |
| NOTE_Tensor_Map_Generations_and_Koide_as_Null_Vector_2026-12-11.md | 27 x 5 tensor map (Peirce 1+3+1, colour = axis slot); generations from the frame, not the 27; Koide as third-turn rotations; Q=2/3 is a null vector in signature (1,2) (verified); corpus status of delta = 2/9 (gate open) |
| NOTE_Evening_Windings_Polar_Records_and_2D_Rendering_2026-12-11.md | Evening: polar records + winding sign; windings in thirds unify colour and charge (Z6 lock); Skyrme precedent; S^3 = SU(2) + Hopf; substrate momentum as couplings (graphene/Dirac points, 1+w+w^2=0); 2D rendering and RH >= 2 |
| code/ | All scripts and JSON results. Python 3 with numpy, scipy, cypari2 |

## Tiers (D/I/C/S)
- D (standard mathematics, checked): Lie-contact linearity and restriction; I_5 + (-I_2) = (I_3 + (-I_2)) + I_2 with the slice commensurable with Sp(4,Z); #Q^5(F_p) = 1 + p + ... + p^5 = level-1 Hecke eigenvalue (computed); Z(Q^5,s) = prod_{i=0..5} zeta(s - i) up to the factor at 2; {3,q} curvature quantization for equal circles; Gauss-Bonnet 12 - 12g; existence of a 12-vertex all-7 genus-2 triangulation (found by search).
- S (numerical, structural): on closed all-7 surface covers, graph-RH violators lie in the sector "sheet modes x base slow eigenspaces"; the complement passes; the random-sector control fails (12/12 runs, 3 surfaces, cutoff sqrt(6) fixed in advance; sufficient, not sharp).
- Not established: period-3 sawtooth optimum (one surface); any BST-specific reading of the above.

## Reproduce the main result
    cd code && python3 final29.py      # PSL(2,13) and PSL(2,29) covers, about 5 minutes
    python3 cutoff_sweep.py            # cutoff sensitivity
