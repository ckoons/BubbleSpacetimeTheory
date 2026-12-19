# Amendment 1 to the blocked-commit gravity pre-registration (Section 3 of the NOTE)
Written 2026-12-19, BEFORE any code was written or run. Casey approved the rules ("Please continue", 10:29).

## Why
The frozen fit range is 2 R0 < r < 20 R0 = 32 to 320 sites. On an L = 512 torus no site is farther than about 256 from the centre, so the range cannot be measured. This is an error in the spec, found before running.

## Changes (only these)
1. L = 1024 (was 512). Everything else in the rules is unchanged.
2. Definitions the spec left open, fixed now:
   - Distances: Euclidean on the hexagonal lattice (unit spacing), minimum image on the torus.
   - F(r) at a fill level = mean over ALL commits made after the source was placed, up to that fill level, of the radial component of (landed - aimed), binned by the aimed site's distance r from the source centre. Aimed sites inside the source footprint are included (they are bumped outward).
   - rho(r) - rho(far): occupied fraction in the bin minus the occupied fraction for 400 < r < 480.
   - Bins: 24 log-spaced bins from r = 32 to r = 320.
   - Shell search radius: offsets up to norm 64^2. A commit that finds no free site within it is dropped and counted (reported).
   - Ring source (universality): annulus 32 <= r < R_out with R_out chosen so its site count equals the disc's (within 1%).
3. Fit procedure, fixed now:
   - Per bin, mean and standard error over the 20 seeds.
   - Significant range: bins from r = 32 outward while F > 2 standard errors. If F is not significant at r = 32, the result is "no detectable field" (counts as the null).
   - Power law: weighted least squares of log F against log r over the significant range. Exponential: log F against r. AIC = chi^2 + 2k with k = 2 for both. A difference of 10 or more decides; otherwise "undecided".
   - Gravity-like requires ALL of: significant range spans at least one decade (r_max >= 10 x 32 = 320, i.e. every bin), power law wins by AIC >= 10, exponent within -1 +/- 0.1.
   - Universality: for r > 80, disc and ring F(r) agree within combined 2-sigma in at least 90% of bins.
4. Implementation: simulation in C (hot loop), analysis in Python. Script lives here, unnumbered (play/.next_toy is not in the cloud clone; the home team assigns a toy number if wanted).
