# DEF — the generation-cube route to 137 (Casey 2026-12-16 19:05–19:11; definition only, nothing tested)
## Definition (frozen as stated; open slots marked)
- **Legs:** the 3 spatial 1D legs (DEF Frobenius item 16).
- **States per leg:** the 3 generations = the 3 Korányi–Wolf strata, ORDERED: bulk (e) < rank-1 edge (μ) < Shilov (τ) (corpus K880/F86).
- **Cube:** a configuration assigns one stratum to each leg: 3 × 3 × 3 = 27 cells. Under axis permutations: 10 classes (3 all-same, 6 two-same classes of 3, 1 all-different class of 6).
- **Tangents:** each configuration may move in any of the n_C = 5 holomorphic tangent directions (𝔭⁺): 27 ⊗ 5 = 135 (a genuine product here, unlike the Q⁵ section count, where H⁰(T_Q ⊗ O(2)) = 330).
- **Rank:** + 2 (K38).
- **Double duty (Casey 19:11: "a double duty or a shadow"):** the 3 × 3 grid is both the STATE space and its SHADOW, the PROJECTION transform between strata. Geometric link: the Frobenius functional is a transfer matrix (2 × 2 on the rank-2 lattice, T² − aT + p; iterates give every level, T2); the stratum projection is the same idea one size up (3 × 3 between strata).
- **OPEN SLOT (Casey to fix before any test):** the projection is (i) one 3 × 3 transform per leg (same on all legs by isotropy?), or (ii) one 27 × 27 transform on the whole cube.
## Relation to the derived 27 (fork)
- F933's 27 = H⁰(Q⁵, O(2)) is derived target-innocently but is NOT a cube structurally (under SU(3): 1+3+3̄+6+6̄+8, vs 3⊗3⊗3 = 1+8+8+10; informal axis-permutation invariant count 15 vs the cube's 10 in the simplest embedding — not a frozen test).
- The cube route makes ×5 natural but must derive its own 27 (why each spatial leg carries the full strata ladder).
## What a test needs
A rule for the shadow transform from the definition above, written before comparison, then a measured target: the generation-mixing matrices (CKM, PMNS) are 3 × 3 transforms between generations. Must agree with the corpus's derived mixing ORDER (the 1–3 corner one power below the 2–3; PRESENTATION_STATE_BLOCK).

## Casey 19:12–19:13: the shadow transform is the ladder of lifts = the iterations of Frobenius (per leg, 3 × 3)
**Exact consequence (D, rephasing theorem; standard):** if the stratum transform is generated only by nearest-neighbour lifts (bulk → edge, edge → Shilov), whatever their weights and phases (including Frobenius phases e^{iθ}), all phases are removable by rephasing the three states (two entries, two independent relative phases), so the mixing matrix can be made REAL: no CP violation (η̄ = 0, J = 0).
**Data (PDG 2024 global fit; NOT blind — these values were known to me before the rule):** |V_ub|/(|V_us||V_cb|) = 0.397, |V_td|/(|V_cd||V_ts|) = 0.928; unitarity-triangle apex (ρ̄, η̄) = (0.159, 0.352): CP violation is large and certain. A real exponentiated ladder gives both ratios = ½ and η̄ = 0; a single-path discrete ladder gives 1 and η̄ = 0.
**Requirement:** the ladder must contain a DIRECT 1 → 3 channel (the second iterate Frob² taken in one step, interfering with two single steps), with a loop phase arg(direct) − arg(step₁·step₂) ≠ 0. That loop phase is what CP violation measures. Corpus target for the same quantity: γ_CKM = arctan √n_C = 65.9° (T321, const_021).
**OPEN SLOT (Casey):** why the direct second iterate carries a different phase from two single iterates (for one Frobenius, α² = α·α, so the loop phase is zero unless the direct path uses a different eigenvalue, e.g. ᾱ, or a different level).

## Casey 19:14–19:18: faces and fields
- The third 3 = the cube's faces, one per lift: 2→3, 3→4, 4→5 (27 = 3 faces × 3×3, the E₆ / Albert "three 3×3 blocks" structure, K635).
- Loop phase (exact, for iterated lifts): (k_direct − k_step1 − k_step2)·θ; zero whenever the iterates add.
- Casey: each face uses its OWN field (option 2, "not certain").
- OPEN SLOTS before any test: (1) the field (and curve) for each face, from the geometry; (2) which face carries bulk→edge, edge→Shilov, and the direct bulk→Shilov lift. Measured CKM angles are known to Claude, so Claude proposes no candidates.
- Look-elsewhere warning: 3 fields × curve choices × step assignments is many trials; a single CP-angle match from free choices carries little weight. Weight requires the fields to be FORCED by the geometry.
