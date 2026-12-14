# Pre-registration DRAFT: membrane quantization and 45-degree packing tests
*Casey + Claude, 2026-12-14. Not frozen: the open definitions (Sec. 5) must be settled with Casey before any comparison with data. Shared draft: https://claude.ai/artifact/9BGNjEbWM2wgmUknbFo72w*

## 1. Working assumptions
- The membrane is the Shilov boundary of D_IV^5, (S^4 x S^1)/Z2 (conformal compactification of 4+1 Minkowski).
- Substrate side effectively Euclidean; 3D side Lorentzian; the membrane switches the effective signature mode by mode at each mode's cutoff.
- Closure: forward phase + geometric (Kähler/Maslov) phase + membrane reflection phase = 2 pi n.

## 2. Test A: evenly spaced membrane spectrum
Prediction: massless conformally coupled modes on R x S^4 (unit radius, D = 5): xi = 3/16, R(S^4) = 12, so omega_l^2 = l(l+3) + 9/4 = (l + 3/2)^2, omega_l = l + 3/2. Z2 keeps l + m even. Degeneracy C(l+4,4) - C(l+2,4): 1, 5, 14, 30, 55.
Procedure: (1) derive, do not assume, the coupling BST's membrane imposes; (2) compute the spectrum on (S^4 x S^1)/Z2 with parity; (3) record surviving (l, m) before comparing with any BST integer.
Pass: even spacing with offset 3/2 under a derived coupling. Fail: different coupling forced, or uneven spacing.

## 3. Test B: guide vs membrane mismatch as the source of running
Prediction: the mismatch between guide cutoffs (Bessel zeros j'_mn, j_mn; TE11 j'_11 ~ 1.8412) and the membrane's integer spectrum reproduces alpha^-1: 137 -> 137.036 with no fitted parameter.
Procedure: (1) fix the guide profile from D_IV^5 (flat-to-semicircle half-waveguide), not by choice; (2) find each mode's cutoff radius along the taper; (3) match guide to membrane modes and compute the mismatch at crossing; (4) sum with closure applied; (5) compare with 0.036 only after (1)-(4) are frozen.
Fail: needs a tuned parameter, misses, or runs the wrong way.

## 4. Test C: 45-degree leaning-disc packing and prime edges (RUN 2026-12-14: FAILED in exploratory form)
Circularity guard: no divisibility or primality anywhere in the rule.
Exploratory runs (`scripts/`, `scripts/results_2026-12-14.txt`), contact tolerance 1.10 fixed from run 1:
| run | edge sites (to 20,000) | distinct gaps | odd gaps | twins | prime hit |
|---|---|---|---|---|---|
| single-line spiral, 45 deg | 2,132 | 63 | 0.88 | 0 | 0.115 |
| 5/6 hex band, 45 deg | 2,456 | 3 | 0.73 | 0 | 0.127 |
| primes | ~2,240 | 22 | 0.00 | 0.15 | (density 0.112) |
Reason it must fail: additive geometric winding produces rotation (three-distance) sequences, which are provably uncorrelated with the Möbius function (Davenport 1937; Sarnak's Möbius disjointness conjecture in general). Kept as a worked negative example.
Successor (not yet run, needs Casey's approval of the rule): support from the hexagonal lattice's own multiplication (Eisenstein integers Z[omega]); test whether irreducible points read along the receding spiral at 45 degrees hold the edge with prime parity and twin structure. Control: the hex lattice's built-in arithmetic gaps (primes = 2 mod 3 have empty shells).

## 5. Open definitions to settle before computing
- Is the outer vertex on the Shilov boundary or the larger topological boundary? (Casey: both boundary vertices on "Shilov surfaces"; inner = integer/index with a transcendental operator, outer = complex curvature. D_IV^5 has one Shilov boundary: define the two surfaces.)
- Which coupling the membrane imposes (conformal, minimal, Bergman-derived).
- The guide profile and where the finite boundary thickness (Bergman cutoff) sits.
- Does Maslov quantization survive a Lorentzian interior?
- The geometric phase of the non-planar turn, from geometry, not fitted.

## 6. Additional tests proposed in chat (not drafted)
- Bell: interior sawtooth (classical, max 2) vs boundary cosine (Tsirelson 2 sqrt 2).
- Reactive-return condition: zero on-shell leakage at keV (collapse-heating bounds).
- Weak membrane lines at ratios 3:5:7:9 over the inner-bremsstrahlung continuum (needs the base scale).
- Inner boundary as a moth-eye surface (teeth 45-60 deg): reflection phase for the TE11 pair.

References to cite: Domic–Toledo; Clerc–Ørsted; Barceló–Liberati–Visser; Weinfurtner–White–Visser; Rytov–Vladimirskii–Berry; Connes–Consani (2021); Connes–Moscovici (PNAS 2022); Steinhaus three-distance; Davenport (1937); Sarnak (Möbius disjointness).
