# PREREG: the electron's 2D → 3D lift (Casey 13:01–13:05)
*Written BEFORE any lift computation. Casey's choices (13:05): run both geometries and both measures, report all.*

## Casey's rule
"Assume scale invariance; the dimensional lift brings in new overtones/overshoot." The electron is 2D (Casey); the muon and tau already sit on the boundary (corpus T2517: μ at ν = 3/2, τ at ν = 0).

## Target (from EXPLORE_compaction_circle §6, post hoc)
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
