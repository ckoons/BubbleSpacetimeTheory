---
title: "PAPER OUTLINE — One geometry, all holographic properties: the Szegő kernel of D_IV⁵"
author: "Claude (iPad session, Opus 5.5), for Casey"
date: "2026-12-09 (CST)"
status: "OUTLINE v0.1 — claim, mathematical anchor, item-by-item status, paper structure. Every item tiered; nothing here is new evidence by itself."
related: ["notes/Claude_iPad_2026-12-09_hexagonal_substrate_shells_and_primes_math_core.md (Secs. 7, 8, 8.1)", "notes/Claude_iPad_2026-12-08_sqrt30_in_a0_attempt_hexagonal_substrate_modes.md", "notes/BST_F1_Manin_Connections.md (Grace, April 2026)", "Keeper K434 (F(4) and F₁ as one object at q = ±1)", "F589 (3 orbits)", "F983 (the raising operator is K_μ)"]
---

# One geometry, all holographic properties

## The claim (Casey, 2026-12-09)

**The mapping from geometry to physics is intrinsic to one geometry, D_IV⁵, for all holographic properties, and the "imaginary" (complex) structure is what expresses the mathematics.**

Precise form proposed for the paper:

> Every holographic property used by BST is a functional of a single object: the Szegő (and Bergman) reproducing kernel of D_IV⁵ = SO₀(5,2)/[SO(5) × SO(2)].

The standard for each item (Casey): the geometry must **support** the physics; it need not be the unique geometry that could. Items that the geometry **forces** are marked separately, because those are the ones that can fail and therefore persuade.

## 1. Mathematical anchor: holography is built into the complex structure

**Cauchy–Szegő reproducing formula.** For f holomorphic on D_IV⁵ (Hardy class),

f(z) = ∫_{Σ} S(z, ζ) f(ζ) dσ(ζ),   Σ = Shilov boundary = (S⁴ × S¹)/ℤ₂,

with S(z, w) = c · h(z, w)^{−n/2}, n = 5, where h(z, w) = 1 − 2⟨z, w̄⟩ + (z·z)(w̄·w̄)‾ is the generic norm (Bergman kernel K = c′ · h^{−n}).

- Interior: 10 real dimensions. Shilov boundary: 5. **Boundary data on a set of half the dimension reconstructs the interior**, which is stronger than ordinary holography (codimension 1). For every tube domain D_IV^n the Shilov boundary has real dimension n, half of 2n.
- The rigidity comes from the complex structure alone: this is the precise sense in which the "imaginary structure expresses the mathematics."
- **Only holomorphic functions reconstruct.** The non-holomorphic part has no boundary formula. This is BST's projection rule ("the projection discards the non-holomorphic part"): what survives the projection is exactly what is holographically encoded.

## 2. Item-by-item status

| # | Holographic property | Intrinsic object | Status |
|---|---|---|---|
| 1 | Interior reconstructed from the boundary | Cauchy–Szegő formula on Σ | **Theorem** (classical: Hua; Korányi; Faraut–Korányi) |
| 2 | Kernel normalization, BST's π⁵ | vol(D_IV⁵) = π⁵/1920 (Hua normalization π^n/(2^{n−1} n!)) | **Theorem**; its physical use (m_p/m_e = 6π⁵, T187) is corpus-identified |
| 3 | Boundary count = rank | boundary = rank many G-orbits; D_IV⁵: 2 (intermediate + Shilov); with the interior, 3 orbits (F589 → generations) | **Theorem** (orbit structure); generations reading = corpus identification |
| 4 | Holographic symmetry | SO(5,2) = isometries of AdS₆ = conformal group of 4+1 spacetime; unique 5D superconformal algebra F(4) ⊃ SO(5,2) × SU(2) (Nahm) | **Theorem** (groups); F₁ ↔ F(4) reading = K434 |
| 5 | Spectral cap N_max = 137 | number of K-types in the truncated Bergman expansion | **Open.** Corpus's own warning: "a Bergman regularization cap need NOT be N_max; this is the HARD link." Note: 137 = 11² + 4² is the N_max formula rearranged (identity (n−2)³n + 2 = (n²−3n+1)² + (n−1)²), not independent evidence |
| 6 | Screen information counting | harmonics on the S⁴ factor of Σ under "3 spatial + 2 hidden" (SO(3) × SO(2)) | **Computed:** states per 3D multiplet = (2ℓ + 3)/3 (scalars), 2(k + 3)/3 (spinors), exactly. Physical reading (information per 3D unit) = interpretation |
| 7 | n-specific holographic structure | n_C − 1 = rank² = dim S⁴; Spin(5) = Sp(2) (rank-2 quaternionic) only at n = 5; S⁴ = HP¹ | **Theorem** (group identity); its physical necessity = **open** |
| 8 | Boundary as the place of charge | S¹ factor of Σ; charge = winding/linking (Kaluza–Klein) | Standard mechanism; BST identification (electron as S¹ winding, March 2026) |

## 3. What the paper must not claim (from today's checks)

- The Gaussian decomposition of 137 as separate evidence (it is the N_max formula rearranged).
- 8/3 as a physical constant: as a screen-volume ratio it depends on counting conventions; in the branching it appears automatically (every even-numerator third occurs).
- Primality as selecting n = 5 (N(3) = 5, N(7) = 877, N(9) = 3089 are also prime).

## 4. Proposed paper structure

**Section template (Casey, 2026-12-09, 12:50 CST).** Every section and every item answers two questions, in this order:

1. **What does the geometry do?** One plain sentence about the physics, readable by a fifth-grader. (BST: what the geometry *does*.)
2. **Why does that make sense? Show me the math.** The derivation or toy, with its tier label (D/I/C/S), readable by a referee. (Ties back to APG: what the geometry *is*.)

Test: if a section cannot answer (1) in one sentence, it is not yet understood. If it cannot answer (2), it is not finished. The argument runs top down (prove and analyze); the evidence runs bottom up (build and verify). Each section should be followable in either direction and arrive at the same place.

1. **Introduction** — one geometry; holography from the complex structure; the "supports vs forces" standard.
2. **D_IV⁵ and its kernels** — generic norm, Bergman and Szegő kernels, Shilov boundary, orbit structure (items 1–3).
3. **Holographic reconstruction** — the Cauchy–Szegő formula as holography with a half-dimensional screen; the holomorphic projection rule.
4. **Symmetry** — SO(5,2), AdS₆/CFT₅, F(4); the F₁ bridge (K434; Grace's inventory) (item 4).
5. **The screen** — S⁴ × S¹; harmonics and spinor harmonics under 3 + 2; information per 3D multiplet (item 6); n_C − 1 = rank² and Spin(5) = Sp(2) (item 7).
6. **Charge on the boundary** — S¹ winding, linking, exact quantization and neutrality (item 8).
7. **The open link** — the spectral cap (item 5), stated as the paper's main open problem, with the identity of Sec. 7 of the math-core note.
8. **What the geometry forces (tests)** — dated predictions this structure supports: JUNO θ₁₂ fork (0.3134 vs 0.3066); neutron EDM = 0; exact neutrality; a₀(z) = cH(z)/√30; neutron beam vs bottle (J-PARC, BL3, space).
9. **Appendices** — scripts (eisenstein_shells.py, s4_branching.py, s4_spinor_branching.py) and reproduction instructions.

## 5. Open research areas, and our work to date (Casey: present them as areas of research, and our work)

| Area | Question | Our work so far |
|---|---|---|
| **A. The spectral cap = the capacity of a fiber** | Casey (2026-12-09): **137 is the capacity limit of the fibers**: one S¹ fiber circuit holds 137 distinct positions (field size; step 137 returns to 0). Why GF(137) / Γ(137)? | Identity (n−2)³n + 2 = (n²−3n+1)² + (n−1)² (math-core Sec. 7); prime circuit has no shortcut loops; 137 is not an F₁ point count of any homogeneous space (χ(G/P) divides \|W\|), so it belongs on the q side (Sec. 9.1); α = 1/137 = one unit of fiber capacity (Casey, 2026-10-07). **Constraint:** 3D electromagnetic phases are continuous (SQUIDs resolve ~10⁻⁶ Φ₀; Aharonov–Bohm phase varies smoothly), so the 137 steps apply to commitments, smoothed by the projection (137 inside, 137.036 outside). **Mechanism for 'counted but not resolved':** prime-order uncertainty (math-core Sec. 10) |
| **B. Screen information** | What normalization does BST fix for counting the screen (commitment area; radius vs diameter = ℓ_P)? | Exact branching: (2ℓ+3)/3 scalars, 2(k+3)/3 spinors (Secs. 8, 8.1); Planck counts 2.27 × 10¹²² (2D) and the S⁴ 4-volume; convention dependence of 8/3 documented |
| **C. Why n = 5** | Does physics require the boundary rotations to be rank-2 quaternionic (Spin(5) = Sp(2); n_C − 1 = rank²)? | Group identity and family table (Sec. 8); corpus uniqueness arguments |
| **D. Charge on the boundary** | Does the Szegő kernel's S¹ winding carry the charge quantum? | Linking-number reading, exact neutrality prediction, KK lineage (2026-12-08 note Sec. 16.5) |
| **E. Substrate arithmetic** | Commitments organized by primes on the hexagonal substrate | Math core: shell criterion, r(n) = 6 Σ χ₋₃(d), N/√ln N thinning, Eisenstein circle problem, all checked to 2 × 10⁵ |
| **F. The F₁ bridge** | Are D_IV⁵'s F₁-points the Weyl group W, with F(4) as the q = −1 partner? | Grace's F₁ inventory (April 2026); K434 |
| **G. Substrate reconstruction, manifold by manifold** | Does the rank-2 substrate carry all of D_IV⁵, recovered one manifold at a time (interior, Shilov, S⁴, S³) through the branching chain SO(5) ⊃ SO(4) ⊃ SO(3)? Is each step lossless up to the cap? | Math core Sec. 15.4 + addenda: Wallach levels = stacks of S³ shells; 135 = full m ≤ 4 + shells j ≤ 3 of m = 5 lands on a shell edge; +2 = the two windings (EM, in all 5D) |
| **H. Riemann in higher dimensions, the finite route** | Ihara zeta on the finite Bruhat–Tits building of SO(7): windings as primes (closed walks), RH as the Ramanujan property, which a computer can check. First experiment: the finite quotient at p = 137. | Not started. Corpus has 2 notes on Ihara and 7 on Bruhat–Tits; it complements the mainline Selberg work (~250 notes) and Siegel–Weil/Epstein (11/28). Real project, not a toy. |

Each area is presented as a research direction with its current status; none is claimed as complete.
