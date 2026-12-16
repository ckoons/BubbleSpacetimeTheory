# PREREG: the electron's 2D → 3D lift (Casey 13:01–13:05)
*Written BEFORE any lift computation. Casey's choices (13:05): run both geometries and both measures, report all.*

## Casey's rule
"Assume scale invariance; the dimensional lift brings in new overtones/overshoot." The electron is 2D (Casey); the muon and tau already sit on the boundary (corpus T2517: μ at ν = 3/2, τ at ν = 0).

## Target (from EXPLORE_compaction_circle Sec. 6, post hoc)
After the circle step (δ = ζ(2)/137² on the Koide radius and phase), the muon and tau remainders are +241.8 and +251.0 ppm: equal within the tau error. Read as one electron-only lift factor F. Target **F = +241.8 ppm** (fixed by the muon). Checks: m_τ/m_e (1σ = 51 ppm) and m_τ/m_μ (electron-independent).
Caveat recorded: the circle step itself was chosen post hoc.

## Correction to a chat claim
At 12:55 Claude called the circle and sphere sums "the same rule". They were not (circle used 1/λ per mode, sphere g/λ²). Below, each measure is ONE rule applied identically to every geometry.

## Objects (137 sites each; scale-free)
- Circle S¹: ring of 137 sites, discrete Laplacian, continuum = circle of the same length.
- Sphere S²: the Thomson configuration of 137 points (minimum Coulomb energy; best of 20 random starts; the spread over distinct local minima reported as an uncertainty), convex-hull triangulation, cotangent Laplace–Beltrami with lumped barycentric masses, total area scaled to 4π; continuum = unit sphere.
- Area → volume: NO canonical 137-point disc/ball (137 is not a centred-hexagonal number, etc.). Cell NOT RUN; needs Casey's definition. Logged as pending.

## Measures (one rule each)
- **Energy (frequency) measure:** fractional deficit of the lowest nonzero mode frequency, d_E = 1 − ω_disc/ω_cont (ω = √λ; for S² the l = 1 triplet is averaged). Control: on the circle this must give exactly 1 − sin(π/N)/(π/N) ≈ ζ(2)/N² = 87.6 ppm (the circle step).
- **Amplitude measure:** fractional deficit of the squared norm of the unit point-source response, A = Σ_{k≠0} 1/λ_k²; d_A = 1 − A_disc/A_cont. Continuum: circle A = N⁴/720 (from 2ζ(4)(N/2π)⁴); sphere A = Σ_{l≥1}(2l+1)/(l(l+1))² = 1 exactly.
- **Lift overshoot:** F = d(S²) − d(S¹), for each measure.

## Readout tiers (fixed now)
- STRONG: |F − 241.8 ppm| < 1 ppm
- CLOSE: < 10 ppm (same physics, small terms missing)
- SIZE: within a factor 2 (right order only)
- FAIL: otherwise, or wrong sign
- Look-elsewhere: 2 cells run now (4 planned); a single CLOSE among them carries a ×2 (×4) trials cost.

## AMENDMENT A2 (13:12, before computing): area → volume as topological charge (Casey 13:11)
Casey: "topological charge. Every lower-dimension object sits on the surface of the current dimension."
- Reading: the 2D electron is the SURFACE (S²) of its 3D cell; its charge is the flux through that surface, i.e. a degree-1 (unit topological charge) map of the surface onto S².
- Continuum: the degree-1 map saturates the topological (Belavin–Polyakov) bound, Dirichlet energy = 8π|Q| = 8π exactly. Its topological charge is an exact integer, so all of the overshoot is ENERGY above the topological minimum.
- Discrete: the 137 commitments at the Thomson-137 sites (best minimum), triangulated. Degree-1 map = the identity on the vertices. Cotangent Dirichlet energy of a piecewise-linear identity = 2 × (mesh area), so d_top(S²) = 1 − A_mesh/(4π).
- Lower-dimension analogue (circle): winding-1 map on the 137-ring; energy Σ|Δz|² vs continuum (2π)²/N, so d_top(S¹) = 1 − (sin(π/N)/(π/N))².
- F_top = d_top(S²) − d_top(S¹). Same tiers as above; target +241.8 ppm.
- Foreseen risk, stated before running: any 137-site discretisation of S² carries ~1/N (≈1%) geometric error, so this cell may fail for the same resolution reason as the first two.

## AMENDMENT A3 (13:22, before computing): cutoff scales with the lift (Casey 13:18–13:20)
Casey: "Why wouldn't the cutoff scale with the dimensional lift?" Approved: "compute, safely, with proper prior checks."
- Principle: the fiber resolves 137 positions per direction. Lifting to a surface keeps 137 per direction, so the sphere carries M = 137² = 18,769 sites (also = the number of S² modes with l ≤ 136).
- Measures as before: d_E (lowest-frequency deficit, l = 1 triplet, cotangent Laplacian) and d_A = 1 − A_mesh/4π (area / topological-charge measure). Circle values fixed: 87.639 ppm and 175.270 ppm.

**Prior checks (must pass before the real runs count):**
1. Icosahedron (12 points): mesh-area deficit must equal the analytic 1 − 20·(√3/4)a²/(4π), with a = 4/√(10+2√5).
2. Icosphere family (geodesic subdivisions, 42 … 10,242 vertices): d_E and d_A must → 0 with a clean power law in M. Validates the measures and the scaling law on an independent mesh family.
3. Regression: Thomson-137 must reproduce today's values (d_E = 11,157.7 ppm, d_A = 22,126.4 ppm).

**Objects at each M:** Coulomb (Thomson) relaxation from a Fibonacci-spiral start (C, projected gradient, stop at relative energy change < 1e-12 or 3,000 iterations). The unrelaxed Fibonacci set is reported alongside as a sensitivity check. If the two differ by more than a tier width at M = 137², the verdict is UNDETERMINED.
**Series:** M = 137·k, k = 1, 2, 4, 8, 16, 32, then M = 137² directly. The scaling fit d(M) ≈ C·M^(−p) is reported; the M = 137² values are the COMPUTED ones, not extrapolated.

**Readouts (frozen):**
- PRIMARY: F_E = d_E(137²) − 87.639 ppm; F_A = d_A(137²) − 175.270 ppm. Tiers as before vs +241.8 ppm.
- SECONDARY, flagged in advance: S = d_E(137²) + d_A(137²). WARNING recorded now: this form was chosen AFTER seeing an extrapolation (~243 ppm) at 13:18. Computing it checks the extrapolation; it is NOT an independent test. Even a STRONG hit would count only as "consistent", pending an out-of-sample use (e.g. the proton's 18.8 ppm or quark ratios) with the form frozen.

## AMENDMENT A4 (18:25, before computing): the proton with 3ε (Casey 18:23: "Try the 3 epsilon")
- Electron lift offset: 3ε = d_E + d_A at 137² = 242.87 ppm (A3, computed), applied as m_e(observed) = m_e(interior)·(1 + 3ε). This is the sign that made μ/e and τ/e consistent.
- Target: m_p/m_e observed = 1836.15267343 (CODATA); corpus formula 6π⁵ = 1836.118109 (18.8 ppm low).
- P1 (PRIMARY: corpus, Casey Dec 2026 "the proton rests in 3D"): the proton is already 3D, so it makes no 2D → 3D lift; only the electron carries 3ε. Prediction: m_p/m_e = 6π⁵ / (1 + 3ε).
- P2 (alternative): the proton is lifted with the same 3ε, so the offsets cancel. Prediction: m_p/m_e = 6π⁵ (residual unchanged).
- Tiers on |prediction − observed|: STRONG < 1 ppm; CLOSE < 10 ppm; otherwise FAIL.
