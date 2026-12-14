# Session summary: membrane, sampling, and the Frobenius triangle
*Casey + Claude (iPad), 2026-12-14, 17:00–19:45 CST. Tier S throughout unless stated. Start here; the tests are in `PREREG_membrane_and_packing_tests_2026-12-14.md`.*

## 1. The circuit picture (Casey, from exercise)
Frobenius functional geometry as a circuit: small vertex inside the inner boundary at the commitment circle; a tube to a larger vertex on the inner boundary; a bulky tube that takes a hard right, rounds a complex (non-planar) turn and runs straight up to a fuzzy vertex on the outer boundary; a very thin return line ("ground wire") back to the inner vertex carrying only phase / completion. The outer boundary answers with a pulse of circularly polarised light.

Readings recorded (Claude, S):
- Tapered guide = mode filter; only the TE11 degenerate pair survives the taper and combines into the two circular polarisations (the 2 in 137 = 135 + 2).
- The thin return = winding closure. Closure condition: forward phase + geometric (Berry/Rytov) phase of the non-planar turn + membrane reflection phase = 2 pi n.
- The triangle is not flat; its Kähler area is a classical invariant (Domic–Toledo, Clerc–Ørsted). With all vertices on the Shilov boundary it is quantised by the Maslov index, integer in [-rank, rank] = {-2..2}.
- Casey: the triangle trades a third dimension for infinity (hyperboloid model); timelike inside the boundary, fully 3D on it.

## 2. Membrane = mode-by-mode signature switch (S)
- Evanescent (below cutoff) = Euclidean/elliptic; propagating = Lorentzian/hyperbolic. Each mode switches at its own cutoff, so the switch surface is "subjective" (probe-dependent). Precedent: analog-gravity emergent signature change (Barceló–Liberati–Visser; Weinfurtner–White–Visser).
- Guided-mode dispersion omega^2 = k^2 + omega_c^2 is Klein–Gordon with mass = cutoff.
- Substrate permanent because elliptic (nothing propagates); membrane reactive, not lossy; modes below cutoff are totally reflected (|r| = 1), so the return carries phase only.
- Membrane spectrum if the membrane is the Shilov boundary (S^4 x S^1)/Z2 with conformal coupling: omega_l = l + 3/2 exactly; S^4 degeneracies 1, 5, 14, 30, 55. 5 = n_C expected; 6 (running total) and 30 are flagged NUMEROLOGY RISK.
- Correction recorded: (S^4 x S^1)/Z2 is the conformal compactification of 4+1 Minkowski, not 3+1.

## 3. QM pressure points (to answer in the paper)
1. Bell: the membrane must produce the cosine correlation (Tsirelson 2 sqrt 2), and the interior the sawtooth (classical bound 2). Casey: interior rational, boundary violates; correlations by substrate adjacency.
2. No signalling: Alice's marginals independent of Bob's setting; "one commitment at a time" is necessary, not sufficient.
3. Born rule: interference in the membrane gives |sum|^2; Gleason (dim >= 3, three commitments as a unit) is the candidate bridge.
4. Collapse heating (Gran Sasso bounds on Diósi–Penrose): the return must be reactive / off-shell (virtual), no on-shell leakage. Decay inner bremsstrahlung is the broadband "violent" part; any leaked membrane ringing would be weak, low-Q bumps at ratios 3:5:7:9 (thick drum head, Casey).

## 4. Sawtooth and primes (S; one negative result)
- Casey: the sawtooth width is sub-Planck, "not far but smaller"; one side 45 degrees; commitment circles tilted 45 degrees, all leaning the same way; composites form the mass under the circles; the 45 degree slant lets primes hold the edge.
- Fermi GRB 090510: a grain just inside Planck sits at the edge of the linear-dispersion bound; consistent.
- **Packing tests FAILED (recorded, scripts in `scripts/`).** A 45 degree leaning-disc packing on a receding spiral (single line) and on the six-wide 5/6 hex band produced edge sites with prime-hit rate equal to chance, 73–88% odd gaps (primes: 0%), no twins. The band run gave exactly 3 gap sizes: Steinhaus three-distance theorem. Edge density matched 1/ln n only at a tuned contact tolerance (1.10; 1.09 gives +50%, 1.12 gives 0). Conclusion: any purely additive geometric packing is a rotation sequence and is provably blind to primes (Möbius disjointness for rotations, Davenport 1937; Sarnak's conjecture in general). Primes need the multiplicative structure at the boundary.
- The real sawtooth (Casey): n minus the previous prime rises at exactly 45 degrees and drops vertically at each prime; tooth width = height = the gap. Area = (1/2) sum g^2. Measured area/(x ln x) = 0.669, 0.721, 0.761, 0.793 at x = 1e4..1e7 (conjecture: -> 1). Cramér under RH: area << x log^4 x.

## 5. Inside / boundary / RH (S, with standard math attached)
- Inside: points, addition only. Boundary: position log n, multiplication = addition of positions (Mellin; Tate). The seam is n -> n+1 viewed as log n -> log(n+1).
- Explicit formula: the inner-boundary undulations ARE the zero waves x^rho/rho; RH = all at height 1/2. Max gap under RH ~ sqrt(p) log p.
- pi/Gamma completion carries the mirror s <-> 1-s (the "pi-like term", Casey). Symmetry pins the mirror, not the line; positivity (Weil) must force the line. BMP = theta-symmetric (pi term) + Bergman-convex (positivity).
- Finite form (Casey: convex arc supported at both ends by point contacts): support [1/X, X], ends mirrored by x <-> 1/x. Semi-local Weil positivity (Connes–Consani: proved to sqrt 2). Induction by prime skins is the proposed route. NOTE: the Bergman-norm identity proposed in chat is already corpus: `notes/BST_RH_Interior_Positivity_Plan_and_Hostile_Review_2026-11-28.md` (Step 4 open).
- Dense support is not enough: Davenport–Heilbronn has all-integer support and the pi/Gamma symmetry, yet zeros off the line. The Euler product (supports locked to primes) is what matters.
- Sand-pile identity (exact): log n = sum over d | n of Lambda(d). Composites are carried by prime-power columns; primes carry themselves and rest laterally on p-1, p+1. For p > 3 one neighbour is always a multiple of 6 = 2 x 3 (the only adjacent primes); twin primes share their 6k.
- Each commitment is one integer (an index). The triangle evaluates to n^(-s): inner vertex n, transcendental operator e^(-s log n), outer vertex s. Sum over the log = zeta(s). The Mellin pairing is nondegenerate, which earns the name "Frobenius functional" (and p^(-s) is where the Frobenius element enters L-functions). Truncated sums have zeros off the line (Turán, Montgomery): the outer pi/Gamma completion is required.
- Zeros are "exterior points": the sum converges only for Re s > 1; the alternating (paired-neighbour) sum reaches Re s > 0; the mirror reaches the rest.
- Tension: RH lives at the seam where addition and multiplication both act (sum–product: Erdős–Szemerédi; Bourgain–Katz–Tao over F_p).
- Multiplicative resolution (Casey): Mellin uncertainty Delta(log x) Delta t >= 1/2; resolving primes near x needs zeros to height ~ x/log x. Points inside = arithmetic-precision rendering of curves (Bresenham); Gauss circle error exponent 1/2. RH as sampling: Möbius random-walk bound sqrt x; Franel–Landau: RH <=> Farey points (finite-resolution interpolation) equidistributed to n^(1/2+eps).

## 6. Facts checked this session
- Alpöge (2026-11-20): RH and GRH for Dirichlet L-functions, released as Lean (175,187 files, ~17.4M lines); method = Stepanov multiplicity carried to Z by chained theta lifts between unitary groups. Lean FRO + Mathlib Initiative certified the RH statement and proof on 2026-11-21. No human-readable proof yet. Casey's earlier expectation ("projection effect") now looks unlikely. BST's contribution shifts to WHY: a geometric reason for 1/2.
- "Frobenius functional" is an existing term (Frobenius algebras: linear form whose kernel has no nonzero one-sided ideal; Frobenius Lie algebras, Gerstenhaber–Giaquinto). "Frobenius triangle" exists in combinatorics. The paper must define BST's usage and either justify the shared name (nondegenerate pairing, as above) or rename.
- 6 pi^5 = 1836.1181 vs measured 1836.15267: 19 ppm gap. Lenz (1951) priority must be cited. Fermi/Dyson (1953, "fit an elephant") recorded: BST's hidden freedom is formula choice; a look-elsewhere count is proposed (Plan D4).
- Dimension check: Shilov boundary dim 5, pairs dim 10 = dim D_IV^5; SO(5,2) (dim 21) mod stabiliser of a transverse pair (dim 11) = 10.

## 7. Outreach / writing notes
- Small papers, catalog first: "What D_IV^5 contains" citing Cartan (1935) and Hua (1958) for the classical parts, marking what is new.
- Riemann's 1854 Habilitation (discrete manifolds carry their metric by counting; continuous ones need it from outside) and Dedekind cuts ("between") belong in the framing.
