# SPEC v2: records, the band, and the projection triangle
*Casey + Claude, 2026-12-14 12:45 CST. Supersedes SPEC v1 Secs. 4(a) and 7 (2026-12-13). Tier S throughout unless stated.*

## 1. Three zones (Casey)
| zone | arithmetic | what lives there |
|---|---|---|
| inside the INNER boundary (= the 137 cutoff, ρ₁₃₇) | ADDITION | committed records; Bergman structure (fixed curvature, holomorphic sectional −2/7) stops here |
| the BAND between inner and outer | MULTIPLICATION | running (masses, effective curvature, triangle deficit); commitments form; products of records (mixing) |
| the OUTER boundary | realisation | transcendental → real/rational; what is measured. Beyond it: murky, unbound |

## 2. Record coordinate x₄ — UNCHANGED (additive, per sector)
- tan φ = v/a∥ = √(3Q − 2), with Q = Σm/(Σ√m)². Leptons x₄ = 0 (Koide); quarks have imaginary x₄.
- It is a function of the MASSES ONLY. It says nothing about phases (Dec 13 error, withdrawn 2026-12-14).

## 3. CP = loop holonomy (multiplicative, in the band)
- CP is a property of the RELATION between sectors, not of a record: J = Im(V_us V_cb V_ub* V_cs*), the phase of a product around a closed loop.
- Consistent with corpus T2547: up is boundary-born (top saturation), down is bulk-born (FK), plus the quaternionic twist from odd n_C. So the loop product cannot be real.

## 4. THE TRIANGLE IS THE PROJECTION (Casey, 12:38)
The unitarity triangle is the projection drawn as a shape:
- **γ vertex is BOUND to the INNER boundary**: angles of parallelism from Bergman depths (γ = Π_u + Π_d, a mass–angle relation).
- **β vertex is BOUND to the OUTER boundary**: the top at full extension = boundary saturation (const_157); β = 45°/2.
- **α vertex is INSIDE the band, unbound**: the two complex sides meet; the quaternionic twist / i-rotation.
- **Base (the one real side, V_cd V_cb\*)**: runs from the inner binding to the outer binding, straight across the band.
- Area across the band = the holonomy = CP. The band is where things run, so the curved deficit runs (hypothesis H-run).

## 5. Tests (formulas to be FROZEN WITH CASEY before computing)
- T-J (primary): J from the area of the projection triangle with base = the BAND WIDTH in Bergman units (inner boundary at the 137 cutoff → outer boundary), with curvature fixed by the corpus (−2/7).
  - Needed first: the corpus's definition of the band width / the 137 cutoff as a Bergman distance. NOT yet looked up.
  - Target J = 3.08e-5. Corpus magnitude status: OPEN (T2547).
- T-γ: γ = Π_u + Π_d (65.2–65.4°) vs const_021 arctan√5 (65.9°). Data decides ~2030 (LHCb/Belle II, ~1°).
- T-ordering: normal (pred_003; independent of this spec).

## 6. Casey 12:48: thickness vs the precise outer vertex
- The inner→outer length is the THICKNESS: a distance (it may run; its formula is still open; not Aλ³ by assumption).
- The OUTER vertex turns into a REAL whose formula is PRECISE and does NOT run.
- Reading: the outer (β) vertex observable is sin 2β, measured from B → J/ψ K_S, the cleanest and most precise CKM angle.
  - Ours: β = π/8, so 2β = 45° = the light-cone / commitment-circle angle, and **sin 2β = 1/√2 = 0.7071 exactly**, scale-free.
  - Corpus-implied (ρ̄ = 1/(2√10), η̄ = 1/(2√2)): β = 22.78°, sin 2β = 0.7140.
  - Measured: β = 22.6 (+0.5/−0.4)° (HFLAV CKM 2025); sin 2β ≈ 0.708 (LHCb Run 2 era world average).
- FORK: 0.7071 vs 0.7140 (Δ = 0.007). Both within today's error; separable as Belle II / LHCb Upgrade push σ(sin 2β) toward ~0.005.
- Caveat: β = π/8 was chosen post-hoc on Dec 11. What is new here is the CLAIM that it is exact and non-running (the outer vertex is precise).

## 7. Why the triangle closes: it lives in a MAXIMAL FLAT (Casey 12:50–12:52)
- Casey: "The boundary is like a functional. The bending flat → not flat looks flat when one plane is measured outside to inner."
- Standard geometry: a rank-r symmetric space contains r-dimensional totally geodesic FLAT subspaces (maximal flats; the A of the Iwasawa decomposition).
  - D_IV⁵ has rank 2, so it has genuinely Euclidean 2-planes inside a negatively curved space.
  - Rank 1 (ordinary hyperbolic space) has NONE.
- Reading (S):
  - the unitarity triangle lies in a maximal flat, so its angles close at exactly 180° and do not run;
  - curvature appears only BETWEEN flats (holonomy = CP);
  - "flat to not flat" = leaving one flat into the curved space around it.
- The boundary as a FUNCTIONAL: the bulk configuration in, precise reals out (Bergman/Szegő kernels; the holographic generating functional). The outer vertex "turning into a real" (sin 2β = 1/√2) is that evaluation.
- Casey's name: **the triangle is the "Frobenius functional" of the projection.** It is the object that turns geometry into exact numbers, as Frobenius turns a variety into point counts. Not a standard term; recorded as his.
- Link to Dec 11 (Casey): "RH at 1D is not provable; only at rank 2 do we have a Frobenius." Rank 2 is exactly the minimum for a flat plane inside the curved geometry. Speculative bridge to 1D RH; note that RH itself now has a formal Lean proof (Alpöge + Claude, 2026-11-20), so any value here is EXPLANATORY.

## 8. Leptons on the projection (Casey 12:54) — CHECKED AGAINST CORPUS
Casey: "Electron, muon, tau. Muon on the inner boundary, electron is the 2D flat vertex, tau is the external boundary."
| lepton | Casey's place | corpus form | type |
|---|---|---|---|
| e | the flat (2D) vertex | m_e = the interior unit every ratio is quoted against (CLAUDE.md, K1953) | reference |
| μ | INNER boundary | m_μ/m_e = (24/π²)⁶ = (N_c·\|W(B₂)\|/π²)^{C₂} (T190, D, 0.003%) | integer through a TRANSCENDENTAL (π) |
| τ | OUTER boundary | m_τ/m_e = 49·71 = g²·(2^{C₂} + g) (T2003, ratified, ~0.05%) | RATIONAL / integer |
- The corpus already records a "tau-RATIONAL vs muon-TRANSCENDENTAL structural distinction" (INV-5224, May/June 2026).
- Casey's rule (12:32/12:44): an integer through a transcendental fixes the inner vertex; transcendental yields to real/rational at the outer boundary. That rule PREDICTS this split, and it was stated today without reference to T190/T2003.
- Caveat: the corpus also carries a transcendental tau alternative (const_039: (24/π²)⁶·(7/3)^{10/3}, tier I). The rational T2003 form is the ratified one per INV-5337. Same placement pattern as the quark triangle (γ inner, transcendental arctan√5 / Π-sum; β outer, sin 2β = 1/√2).
- REFINEMENT (Casey 12:56): "We see the muon smeared because it's not inside or outside and is distorted. The other two are boundaries we measure directly."
  - So: e and τ = the two BOUNDARIES (unit; rational), μ = IN THE BAND (transcendental, π-distorted by the Bergman curvature).
  - Consistent with the corpus split: the transcendental lives in the band, the boundaries return unit/rational values.

## 9. Direction (Casey 12:59–13:02): the lattice IS physics; the triangle should show the lattice and explain it
- The inner boundary (fully packed) = the GROUND STATE (vacuum). The muon g−2 hard part is hadronic VACUUM polarisation, i.e. the ground state's effect on the muon. Lattice QCD computes it directly. The tau route (hadronic τ decays measure the same vacuum spectral function) historically sat closer to experiment and lattice than e⁺e⁻ data did. Casey's chain is μ (band) → τ (outer) → ground (inner).
- Casey: "Here the lattice IS physics. Messy but explanatory. As a Frobenius functional, the triangle will show both the lattice and explain more."
- Open, testable form: (1) a residual tied to the 137 cutoff that SURVIVES the continuum extrapolation; (2) an explanation of why the τ-based vacuum route tracks the lattice. Check the corpus for an existing 137-residual computation first.

## 10. The vacuum: sawtooth, Casimir, and the fuzzy inner boundary (Casey 13:05)
Casey: "Remember the sawtooth action: the little discrete points in curvature between the inside and the inner boundary. I suspect the Casimir is here too, and the fuzzy inner boundary can be explained by points approximating curvature."

Standard mathematics that matches it:
- Casimir energy = (sum over DISCRETE modes) − (integral over the CONTINUUM).
- Euler–Maclaurin writes exactly that difference as boundary terms plus a remainder ∫ f′(x)·P₁(x) dx, where **P₁(x) = {x} − 1/2 is the SAWTOOTH function.** Its Fourier series produces the Bernoulli numbers, and hence ζ(−3) = 1/120 and the plate force π²/240.
- So the vacuum energy is LITERALLY the sawtooth's contribution: discrete points failing to match a smooth continuum.

Corpus anchors (read today):
- BST_CasimirEffect_CommitmentExclusion.md (Mar 29): Casimir = Haldane-cap channel truncation (≤ 137 per mode).
- bst_geometric_invariants: first Euler–Maclaurin correction B₂/2!·Q′(1/2) = −1/720 = −1/C₂! (exact, T186); Casimir 240 = rank⁴·N_c·n_C.
- BST_Mass_is_Confined_Field_Casimir_Energy_Unification_2026-07-03.md: dressed mass = confined-field Casimir energy (quark = boundary condition / plate).

Reading (S):
- Between the inside (packed, discrete) and the inner boundary (where the Bergman curvature takes over), discrete points approximate a curved surface. The misfit is a sawtooth: the Dec 11 layer sawtooth and the Euler–Maclaurin sawtooth would be the same object.
- Its energy is the vacuum (Casimir) energy.
- The inner boundary is FUZZY at the lattice scale, because points cannot draw a curve more sharply than their spacing.

Checkable: is the corpus's −1/C₂! Euler–Maclaurin term the sawtooth remainder for the substrate layering specifically (the Dec 11 three-layer packing)? If the layer spacing sets the sawtooth period, the Casimir coefficient should follow with no new input.
- Casey 13:09: "The 'error' of linear modes approximating curvature might be a NEUTRAL EM-like energy. Ground state, but not zero. Here the commitments are written."
  - Corpus anchor: zero-point energy ħω/rank per mode (T186). The ground state is nonzero by construction; Casimir is its measurable trace.
  - Reading: the sawtooth zone (inside → inner boundary) is the WRITE ZONE. The vacuum energy is the cost of writing discrete records onto a curved geometry.

## 11. What the neutral (sawtooth) energy might explain (13:13, Casey agreed)
1. (D-level mathematics, new reading) ζ is built from the sawtooth: ζ(s) = s/(s−1) − s∫₁^∞ {x} x^(−s−1) dx for Re s > 0, i.e. continuum minus the integers' sawtooth misfit.
   - ζ-regularised values (ζ(−3) = 1/120 in Casimir) are then the PHYSICAL misfit energy, not a trick; "everything is finite" (B12).
2. (C) Dark energy = the cost of writing: a fixed ground energy per unit of built space does not dilute, giving Λ with w = −1. The corpus already ties Λ to the 137 cutoff and the Reality Budget (Λ·N = 9/5); this supplies a mechanism. Check against the Lyra F755 w = −1 note.
3. (S) RH as minimal strain: RH ⇔ prime irregularities balanced at the √x scale, i.e. the sawtooth misfit of the integers is as gentle as possible. RH would be a statement about the integers' ground state.

## 12. Re(s) = 1/2 is the seam (Casey 13:16)
Casey: "Re = 1/2 is the description of the point-like, inner, non-continuous one-dimensional boundary, where commitments are written: where the commitment circle touches the boundary. The inner boundary is points reached by ADDITION; MULTIPLICATION begins immediately after the point-like inner boundary, to carry the projection."

Exact mathematics that matches:
- Additive measure dx (Lebesgue) vs multiplicative measure dx/x (Haar on ℝ₊).
- ∫|f|² dx = ∫|x^(1/2) f|² dx/x.
- The multiplicative "plane waves" that are unitary for the ADDITIVE measure are x^(−1/2+it): exactly Re(s) = 1/2 (Mellin–Plancherel).
- So the critical line is literally the seam where the additive structure meets the multiplicative one, which is where Casey puts the inner boundary.
- The weight x^(1/2) is a SQUARE ROOT (area → length): compare √m = projected radius (SPEC v1, Casey answer 1).
- Status: the identity is standard (D); the reading "critical line = inner boundary where commitments are written" is S.
- Casey 13:18: "There is no 'pattern' to primes. They pack as smooth as possible; the gap appears in the boundary, and from counting they are as smooth as possible."
  - = an informal statement of RH: |π(x) − Li(x)| ≲ √x·log x (the smoothest deviation allowed).
  - Supporting fact: zeta zeros show GUE spectral rigidity (Montgomery–Dyson), i.e. repulsion that spaces them more evenly than random: "packing as smooth as possible".
  - Nuance: primes do carry local structure (Hardy–Littlewood k-tuple densities, Chebyshev's bias), so "no pattern" should read "no pattern beyond what counting forces".
- Casey 13:20–13:22: "A prime just doesn't have as many composites supporting the packing. Arithmetic reaches primes, it just has no support, so the distance / effort / work is maximum: the depth of the sawtooth."
  - Exact counterpart: Chebyshev's ψ(x) = Σ_{n≤x} Λ(n), with Λ(n) = log p at prime powers and 0 elsewhere. A staircase whose ONLY steps are at primes (and their powers), each of height log p.
  - Composites add nothing to ψ: they are fully supported, log n = Σ_{d|n} Λ(d).
  - The explicit formula ψ(x) = x − Σ_ρ x^ρ/ρ − log 2π − ½log(1 − x⁻²): the misfit of the staircase against the smooth line x is a sum of waves, one per zeta zero.
  - RH ⇔ |ψ(x) − x| ≲ √x·log²x.
  - Reading: the "work" to write a prime = log p = its vertical (log) height in the projection; primes are fresh commitments, composites are combinations; the sawtooth depth at each prime is its log.

## 13. RH synthesis and the next target (13:25–13:28, Casey agreed)
- One-sentence synthesis: RH says the strain of writing discrete commitments onto a curved geometry sits entirely on the seam where addition becomes multiplication (Re = ½).
- It unifies: von Koch counting / explicit formula; the functional-equation symmetry; Hilbert–Pólya and Berry–Keating (H = xp is the scaling generator, the vertical energy direction); Montgomery–Dyson rigidity; Weil/Deligne (1D solved by a 2D object plus positivity = the rank-2 flat); Casimir / ζ-regularisation (the neutral energy).
- Value: explanatory ("why"), not a proof. Candidate for the five-page "why" doc (outreach + Keeper).
- NEXT TARGET (Casey: "soon quantify or relate Casimir to positivity"): identify the substrate's neutral (sawtooth/Casimir) energy with the positive form in Weil's criterion.
  - First hurdle: the plate Casimir energy is NEGATIVE (attractive), while Weil's form must be NON-NEGATIVE. The identification must specify which energy (the misfit itself, its complement, or the energy relative to the unwritten continuum) is the positive one.
- Casey: "human insight and CI capability"; also material for a "true" sci-fi story.
- Casey 13:29 resolves the sign framing: "It's the excess on the OUTSIDE of the plates that forces the plates together. Just counting."
  - Standard reading: between the plates only discrete modes fit; outside, the continuum offers more. The outside excess pushes inward.
  - The positive quantity is the EXCESS COUNT (continuum − discrete ≥ 0); the negative interior energy is the same fact seen from inside.
  - Candidate positivity statement: the regularised excess of unwritten (continuum) over written (discrete) modes is non-negative, and this is the form to match against Weil's criterion.
  - Caveat: the raw excess is infinite; the physical value is its finite (ζ-regularised) part.
- Casey 13:31: "It's not 'negative' energy, it's LESS energy. Interesting: positivity is saying it's more than zero."
  - "Negative" Casimir energy is relative to a subtraction point (the outside continuum). With BST's finite cutoff every absolute energy is finite, and the interior is LESS, still > 0.
  - This links positivity to 13:09 ("ground state, but not zero"): the candidate Weil-positivity statement becomes "the substrate's ground (written) energy, measured from true zero, is strictly positive".

## 14. Program: show Weil, then reprove finite positivity (Casey 13:33–13:35)
Casey: "Show Weil, then reprove finite positivity." "Show why Frobenius is pure 2D boundary. The Frobenius functional maps every flat point to inner and outer 2D boundary pairs."

Exact mathematics that matches (elliptic curve E/F_p as the first case):
- Frobenius π and ℤ generate a RANK-2 lattice {m + nπ}. deg(m + nπ) = #kernel (a COUNT) = m² + a·mn + p·n² ≥ 0. Positive definite ⇒ a² ≤ 4p (Hasse = RH for E).
- The eigenvalues of Frobenius: α, ᾱ = (a ± i√(4p − a²))/2, with αᾱ = p.
- The functional equation pairs α ↔ p/α: INVERSION in the circle |z| = √p, which swaps INSIDE and OUTSIDE.
- RH ⇔ every inversion pair coincides up to conjugation ⇔ |α| = √p: the inner and outer partners MEET ON THE CIRCLE (the seam; |α| = p^{1/2} ⇔ Re(s) = ½).
- The circle radius is a SQUARE ROOT (compare √m = projected radius).

Reading (S): the Frobenius functional sends each flat point to an (inner, outer) pair related by inversion; RH says the pair lands on the boundary circle itself. "Frobenius is pure 2D boundary": its spectrum lives ON the circle in the 2D plane, rank 2.

Demonstration plan (approach to be agreed before code):
1. For p ≤ 137 and a family of curves y² = x³ + Ax + B: count points directly → a_p.
2. Verify the degree form is positive on the lattice; Hasse; |α| = √p; inversion pairs (α, p/α) coincide with (ᾱ, α).
3. (NEW, form to agree with Casey) re-express the count as continuum-minus-discrete excess and test against the substrate's neutral energy on a rank-2 flat.
4. Template for general curves: the Stepanov–Bombieri elementary counting proof.

### Steps 1–2 RESULT (13:42): PASS (calibration, as expected). weil_step1_2.py / .json
- 172,768 nonsingular curves y² = x³ + Ax + B, all A, B, all 31 primes 5 ≤ p ≤ 137. Point counts taken directly.
- Hasse violations: 0. Worst |a|/(2√p) = 0.995 (close to the circle, never past it).
- For every prime: the degree form m² + a·mn + p·n² is positive on the lattice box (min nonzero value 1); |α| = √p exactly; the inversion partner p/α equals conj(α), i.e. the inner/outer pair coincides on the circle.
- Extension check: #E(F_{p²}) predicted from the eigenvalue pair (p² + 1 − (a² − 2p)) matches brute force 33/33.
- Teaching counterexample (impossible case): a = 24 at p = 137 (just past 2√137 = 23.41) would give REAL roots 14.65 (outside) and 9.35 (inside the circle of radius 11.70), and deg(−12 + π) = −7, a NEGATIVE COUNT. RH fails exactly when a count would have to be negative.
- Next: step 3 (substrate reading). Form to agree with Casey first.

### 137 on the complex lattice (13:46). Casey: "137 as the field size ('bits') and the complex lattice."
- 137 = 11² + 4², so in the Gaussian lattice ℤ[i], 137 = (11 + 4i)(11 − 4i).
- The CM curves y² = x³ ± x over F₁₃₇ have a = −22 and Frobenius α = −11 + 4i: an EXACT LATTICE POINT lying on the circle |z| = √137. A precise vertex location, no approximation.
- 137 ≡ 2 mod 3, so 137 is inert in the Eisenstein lattice ℤ[ω]. The curves y² = x³ + B are SUPERSINGULAR: a = 0, α = i√137, at exactly 90° on the circle (the pure i-rotation).
- HONESTY for a reviewer: this does NOT show WHY 137 is the cutoff. Every prime p ≡ 5 (mod 12) (5, 17, 29, 41, 53, 89, 101, 113, 137, …) is split in ℤ[i] and inert in ℤ[ω] in the same way. What it shows is the MECHANISM: at the field size, Frobenius vertices are exact lattice points on the boundary circle. "Why 137" must come from BST (N_max = N_c³·n_C + rank), not from this property.
