# PREREG: the Higgs as a Wilson line on the 137-circle (to run next session)
*Casey + Claude, 2026-12-15 18:41–18:56 CST. Written BEFORE any computation. Nothing below has been run.*

## Casey's picture (verbatim)
- 18:41: "Higgs suppresses part of the modes in higher dimensions at least; the top cutoff anomaly where Higgs achieves mass is sort of synthetic closed windings."
- 18:46: "Compactification on the circle. Charge etc., all the components of BST exactly as designed. Higgs is just a higher-dimensional representation of the same commitment process; it sort of leaks downward, or it's simply passing information."
- 18:48: "Higgs closed windings is a big clue: it is sort of our 'scale' all the way down, and again I bet the F₁ algebra explains this."
- 18:50: "Can we have a hyperbolic circle?" 18:52: "All three should be tested." 18:54: "Yes to chirality; I sort of see the flip with the multiply by i."

## Standard anchors (D)
- Gauge–Higgs unification (Manton 1979; Hosotani 1983): the extra-dimensional component of a gauge field is a 4D Higgs; its value is the Wilson line (phase around the compact circle). The one-loop potential comes only from windings around the circle and is finite and cutoff-independent (Hatanaka–Inami–Lim 1998).
- Flat circles typically give m_H too light; warped geometry gives realistic m_H (Agashe–Contino–Pomarol 2005).
- Chirality needs an orbifold (S¹/ℤ₂); the Shilov boundary is (S⁴ × S¹)/ℤ₂.
- Iwasawa decomposition G = KAN of SO(5,2): K (rotations: circles, elliptic), A (boosts: hyperbolas, dim A = rank = 2), N (null translations: horocycles, parabolic).

## BST-specific element (S)
On a circle of 137 discrete positions, a closed winding's phase is a 137th root of unity: θ = 2πk/137 (F_{1^137}-type quantisation; the circle → point limit is F₁). Ordinary gauge–Higgs models allow continuous θ.

## Design (frozen)
- **Field content (Casey 18:54):** only the commitment/EM gauge field winds.
- **Twist per turn:** T = −1 (ℤ₂; PRIMARY) and T = i (ℤ₄ quarter-twist; SECONDARY). Note: i² = −1.
- **Geometries (Casey: all three):**
  - K: geodesic circle in a complex geodesic (Poincaré disc) of D_IV⁵, at BOTH holomorphic-sectional-curvature extremes (ratio 2 = rank);
  - A: boost / rapidity direction, discretised with exponential spacing;
  - N: horocycle tangent to the boundary (modes ∝ e^{2πinx} e^{−2πny}).
- **Stage 1 (quick):** minimise the one-loop potential over the allowed θ = 2πk/137; report k_min and the implied ratio of the electroweak scale to the circle's mode spacing (k_min/137). Compare with the corpus's derived Fermi scale only after k_min is recorded.
- **Stage 2:** m_H/m_W from the curvature of the potential at θ_min. Conventions (couplings, normalisations) taken from Hatanaka–Inami–Lim 1998 (flat) and Agashe–Contino–Pomarol 2005 (warped), written into the code header before the first run.
- **Targets:** m_H/m_W = 125.20/80.37 = 1.558 (PDG); corpus m_H = 125.11 GeV as a second reference.
- **Tiers:** STRONG within 0.1%; CLOSE within 1%; SIZE within a factor 2; FAIL otherwise.
- **Look-elsewhere:** up to 8 cells (K × 2 curvatures, A, N; × 2 twists). A single hit pays ×8; a hit counts only if the PRIMARY twist and the geometry Casey names in advance as preferred agree.
- **Foreseen risk:** flat-like cells give m_H too light; warping (A, N, curved K) is expected to matter.

## AMENDMENT H1 (18:57, still before any computation)
Casey 18:56: "I suspect the latter: the two directions multiplied by i."
- PRIMARY twist is now T = i (ℤ₄ quarter-twist) per winding direction; T = −1 becomes SECONDARY. The swap is legitimate because nothing has been run.
- Reading: each of the two directions picks up i, so the bidirectional (charge) loop as a whole picks up i·i = −1, which is the Shilov ℤ₂. The ℤ₂ is recovered as the product of two quarter-twists.
- Open precision point (to settle before running): does the reversed direction pick up i (product −1, as read here) or its conjugate −i (product +1, no net flip)? The two give different potentials. Default if unanswered: both directions pick up i.
