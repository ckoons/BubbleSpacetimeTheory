# DEF: the Frobenius functional — definition section (Plan B)
*Casey + Claude, 2026-12-15 09:59–10:22 CST. Feeds the Plan B paper outline (math paper, APG language).*
*Tiers: **D** = exact standard mathematics; **S** = BST reading / hypothesis. Casey on the whole picture (10:22): "probably central to cause/effect in a quantum fashion."*

Corpus read first: SPEC_v2 (Secs. 4, 7, 12, 14), SESSION_SUMMARY_2026-12-14_evening (triangle as circuit; n^(−s) evaluation), Claude_iPad_2026-12-09 hexagonal note Secs. 9–11 (F₁ bridge), BST_F1_Manin_Connections.md (GF(128) Frobenius), BST_CasimirEffect_CommitmentExclusion.md (Haldane cap).

---

## 1. The three vertices (Casey 2026-12-14; refined 10:05–10:08)
| vertex | where | value | F₁ / q reading |
|---|---|---|---|
| interior | a point on an interior commitment circle (an S¹ fiber) | the index n (one integer per commitment) | q = 1: 1^(−s) = 1, the bare commitment, F₁ |
| inner | the **opposite side** of that same commitment circle, where it touches the inner boundary | n under the transcendental operator e^(−s log n) | q = n (prime power: q = p^k); n^(−s) = q^(−s) is where the Frobenius enters an L-function (D) |
| outer | the external (outer) surface of the Shilov boundary, at the particle's contact | s (complex) | q = −1 (Casey 10:08) |

- Evaluation: the triangle gives n^(−s); summed over the log it gives ζ(s) (D, with the π/Γ completion required at the outer side: truncated sums have zeros off the line, Turán/Montgomery).
- The inner boundary (the 137 cutoff, SPEC v2 Sec. 1) is the **ceiling on q**, not the value of q. Each commitment carries its own q. (Dec 9 Sec. 9.1: 137 cannot be an F₁ point count; it belongs on the q side as a field size.)

## 2. The bundle: 137 interior S¹ fibers (Casey 10:11)
- The S¹ of the triangle is an **interior fiber**, not the S¹ factor of the Shilov boundary. All 137 fibers of the bundle map to the modes of committed information.
- Corpus has three phrasings of the 137: positions on one fiber (Dec 9 Sec. 11, F₁₃₇ = μ₁₃₆ ∪ {0}); ≤137 circuits per fiber mode (Casimir note, Haldane cap); 137 fibers = 137 modes (today).
- (D) On ℤ/137 the discrete Fourier transform has exactly 137 modes; positions and modes are conjugate, with |supp f| + |supp f̂| ≥ 138 (Tao 2005; Dec 9 Sec. 10). So "137 positions on a fiber" and "137 modes, one per fiber" are one ℤ/137 read on the two sides of the transform (S, as identification).
- **OPEN (Casey to rule):** one mode per fiber, or every fiber carrying all modes with the Haldane cap limiting occupancy?

## 3. The Shilov boundary's two surfaces and the ℤ₂ split (Casey 10:08, 10:14)
- (D) The Shilov boundary of D_IV⁵ is {e^{iθ}·x : x ∈ S⁴, θ ∈ S¹} = (S⁴ × S¹)/ℤ₂, with (x, θ) ~ (−x, θ + π). S⁴ is the sphere of **directions in ℝ⁵** (5D orientations); θ is a phase.
- (S) The "two surfaces" (inner/outer) are the two sheets of the double cover S⁴ × S¹; the ℤ₂ glues them into one boundary. The gluing map is multiplication by −1, so **q = −1 is the outer surface**: it gives Dec 9's [6]₋₁ = 0 = χ(Shilov) a geometric location.
- (S) The ℤ₂ splits across the triangle:
  - **half-turn on the fiber (θ → θ + π), inside:** interior vertex → its antipode, the inner vertex;
  - **S⁴ antipode (x → −x), outside:** at the particle's contact on the external boundary, where the 5D orientation must fit the hole / commitment circle (Casey 10:14; cf. the Dec 2026 latch picture).
  - Neither half alone is a symmetry; only the pair is. The full −1 is carried by the whole triangle.
- (S, Claude's extrapolation, not corpus) Consequence: a particle can latch with orientation x or −x, if the phase shifts by π. This is the two-to-one structure of a spinor double cover, a candidate entry point for spin into the latch.

## 4. The Frobenius as a guided mode (Casey 10:19: "the Frobenius links the 2D and 3D surface vertices via a tubular waveguide")
**(D) The identity.** At a prime p the Frobenius satisfies T² − a·T + p = 0: a second-order recurrence, the transfer step of a mode in a guide.
- **Propagating** iff a² < 4p: complex roots on the circle |α| = √p, advancing by a fixed phase θ per step, cos θ = a/(2√p) (the Sato–Tate angle).
- **Evanescent** iff a² > 4p: real roots, one growing, one decaying.
- (a² = 4p cannot occur for prime p and integer a.)
- **Hasse |a| ≤ 2√p is the cutoff condition: RH for the curve ⇔ every mode propagates.**
- Worked case (SPEC v2 Sec. 14): a = 24 at p = 137 would give real roots 14.65 and 9.35 (an evanescent pair), exactly where deg(−12 + π) = −7 is a negative count. Calibration run: 172,768 curves, 31 primes ≤ 137, zero evanescent modes.

**(S) The tuning.** The two Euclidean/Lorentzian dimensions tune one fiber of the interior bundle so that it commits the information permanently: "it's waveguide physics" (Casey).
- The tuning 2 is read as the **2 of SO(5,2)**: the negative signature = the rank-2 flat = the TE₁₁ degenerate pair (two circular polarizations), the 2 in 137 = 135 + 2 (evening summary, 2026-12-14). One 2, three views.
- "Committed permanently" = a mode that is trapped and closed: a standing wave (corpus: mass as trapped flow); the thin return wire = the winding closure.
- Casey marked this "not certain": hypothesis, not claim.

### 4.1 Three mode classes; resonance as mass, inertia and gravity (Casey 10:48–11:04)
**Casey 10:48:** "the waveguide may dissolve but the mode transfer may resonate and just not propagate."

**(D) The third class.** For an elliptic curve over F_p (p ≥ 5), the Frobenius phase per step θ (cos θ = a/(2√p)):
- **ordinary:** θ/π is irrational; α/ᾱ is never a root of unity (p splits into distinct primes in ℚ(α), so α and ᾱ can have no equal powers). The mode never returns to itself: **propagating**.
- **supersingular (a = 0):** θ = 90°, α⁴ = p², real. The mode returns to itself every four steps: **resonant**.
- **a² > 4p:** forbidden by Hasse: **evanescent**.
- At 137 (SPEC v2 Sec. 14): y² = x³ + B over F₁₃₇ is supersingular, α = i√137 at exactly 90°, the pure i-rotation: a resonant mode at the boundary field. Caveat: every p ≡ 2 mod 3 has this; it does not single out 137.
- Waveguide counterpart (D): a guide tapering to a closed tip reflects each mode at its cutoff radius, so the taper becomes a resonant cavity; modes coupled to a radiating continuum that still do not radiate are "bound states in the continuum" (von Neumann–Wigner 1929; standard in photonics).

**(S) The three outcomes of a write (Casey 10:57 question; resolved with corpus):**
| outcome | winding | what holds it | mode class | result |
|---|---|---|---|---|
| clean write | closed | nothing (EM release) | propagating | light moves on, contact freed |
| **matter** | **closed** | **resonance: the mode returns to itself** | **resonant** | **standing wave = mass, retained** |
| failed write | open | magnetic residue at the open end (Sec. 5.2) | evanescent | sticks, then radiates away |
- Matter is "light stuck to the boundary" (Casey) by RESONANCE, not by an open end: it has nothing to release because it never leaves the loop. Corpus (Casey, Dec 2026): closed windings make standing waves; partial windings radiate and are ephemeral. A closed winding carries no magnetic charge: no monopoles in matter.
- Hasse forbidding evanescent modes ↔ the permanent record holds no lasting incomplete windings; they decay out. The neutrino ("uncommittable tail") is the shed residue at decay, not part of stable matter.
- Casey 11:00: "if a mode only has a real component, we see it; it behaves like matter."

**(D) Mass and inertia from propagation (Casey 11:00: "why does matter couple to gravity/inertia? the wave propagation is likely the reason").**
1. A standing wave = two counter-propagating waves at c; momenta cancel, energies add: invariant mass m = E/c² (light in a mirrored box).
2. Inertia: accelerating the resonance Doppler-shifts the two components oppositely; the work required gives exactly m = E/c². Freeze the internal propagation and the inertia vanishes.
3. Dirac electron: the mass term couples left- and right-handed Weyl components; the electron zig-zags at c, flipping handedness at ~ the Compton frequency (Penrose's zig-zag). Mass = coupling of two counter-moving, opposite-handed waves. (S) Ties to the two circular polarizations, the boundary's handedness, and the Compton oscillation as the time circle (Casey).
4. Weight: a resonance's energy ħω is redshifted lower in a potential, E(h) = E₀(1 + gh/c²); F = −dE/dh = −mg. **Weight is the gradient of the resonance's redshifted frequency.** All resonances are made of the same light, so all fall alike: the equivalence principle is automatic.

**Sourcing (Casey 11:04): "Energy curves spacetime. The standing wave shifts the boundary potential and the boundary responds to neutralize the distortion; in 3D it looks like extra curvature."**
- (D anchor) Sakharov induced gravity (1967): gravity as the vacuum's elastic response to matter; 1/G ~ the stiffness of that response. Here the boundary plays the vacuum's role. Corpus: G = the membrane's full 3D transition; standing-wave resistance (membrane stiffness) related but distinct (Casey, Dec 2026).
- (S) Loop: source (standing wave shifts boundary potential) → response (restoring field, Poisson-type ∇²Φ = 4πGρ, the generic stiff-medium response) → effect (boundary tick rate slowed nearby; other resonances slide toward slower ticks; in 3D, extra curvature).
- (S) Explains two features EM lacks: **only attractive** (every standing wave carries positive energy and loads the boundary the same way; EM charge, the membrane's ± stickiness, has two signs) and **unscreenable** (a conductor screens charge by responding; here the neutralizing response IS gravity, so nothing is left to screen).
- (S) Gravitational waves (Casey 10:57): spacetime oscillations = the boundary ringing; local, with an epicenter: "shake two large masses and the space between them flexes." Static gravity = near field (no carrier, consistent with no graviton); waves = boundary oscillation.
- Open: derive G (and its relation to membrane stiffness) from the boundary's response coefficient.

### 4.2 The matter chain (Casey 11:10, verbatim then structured)
> "A closed winding commit that has at least one mode that reflects/resonates forms a standing wave; its real component is non-zero and its complex component is zero; in 3D this is matter. Matter shifts the boundary potential because commitments are reduced; the boundary responds to cancel the potential deficit; there is added curvature local to the standing wave; matter remains stuck; and the standing-wave propagation obeys GR."

1. Closed winding + ≥ 1 resonant mode → standing wave; net phase over a cycle = 0 (real) → matter in 3D.
   - Precision: the supersingular mode α = i√p is purely imaginary per step; it is real only over the full cycle (α⁴ = p²). "Complex component zero" = zero NET phase per cycle.
2. The site holds its mode instead of releasing → fewer commitments locally → potential DEFICIT.
3. The boundary responds to cancel the deficit → added curvature local to the standing wave (Sakharov anchor, Sec. 4.1).
4. Other standing waves move along that curvature (redshift gradient, Sec. 4.1); matter stays stuck (held by resonance).
- **Not circular:** each step uses only earlier inputs; steps 3–4 feed back into step 2 as matter moves. It is a closed-loop (feedback) system, the same coupling as GR ("matter tells spacetime how to curve; spacetime tells matter how to move").
- **(S) One source for matter and dark matter:** the source is a commitment DEFICIT. Corpus (Casey, Nov 2026): "only the unwritten has attractive energy"; "uncommitted regions also gravitate"; dark matter = uncommitted regions (committed:uncommitted 1:5.33). Matter makes a deficit by holding a resonance; dark matter IS deficit. Same sign → gravity only attracts. Cf. SPEC v2 Sec. 13: "less, not negative".
- **Test (pre-register before computing):** a Poisson-type boundary response gives Newtonian gravity only. "Obeys GR" needs the spatial-curvature part too: light bending 1.75″ at the solar limb (Newtonian 0.87″, factor 2) and Mercury's perihelion advance (~43″/century; note the registry's Mercury 42″ integer entry was ruled incorrect). PASS = the boundary's neutralizing response gives the factor 2; otherwise it is Newton only.

### 4.3 FROZEN (Casey 11:13–11:27): PPN γ test, step 1 — the response model
Builds on the Dec 8 pre-registration (notes/Claude_iPad_2026-12-08_retire_Mercury_42_and_deflection_7_4_preregister_PPN_gamma_beta.md): targets γ = 1, β = 1; no importing Schwarzschild; no parameter chosen because it reproduces GR.

**Why γ needs more than the clock (D).** Newton fixes only the clock (g_tt). Light bending is (1 + γ)/2 × 1.75″:
- clock only → γ = 0 → 0.875″;
- clock and ruler changing in the SAME direction (conformal, Nordström 1913) → γ = −1 → 0″;
- clock slows AND space stretches, equal and opposite (g_tt·g_rr = −1) → γ = 1 → 1.75″. Measured: Cassini, γ − 1 = (2.1 ± 2.3)×10⁻⁵.

**Casey's model (verbatim, 11:22–11:25):**
- "The surface of the boundary needs to expand, and partly the matter particle sees the height of the commitment circle rise, reducing freedom of the matter particle."
- "If a region of the boundary becomes saturated by matter, the boundary increases the height to the degree where the standing wave cannot escape: its wavelength does not span the cavity. The set of standing waves form a lattice."
- "Height increases to allow more commitment area. Assume the boundary at this scale looks like waves."
- "Time slows more in the cavities binding matter."

**Structure (D for the mathematics, S for the reading):**
- Expansion = space stretching: the GR direction. Picture anchor: Flamm's paraboloid (1916), GR's spatial geometry drawn as a surface rising toward the mass.
- Trap avoided: a single loaded membrane (∇²h ∝ ρ) gives height ∝ 1/r and a slope stretch ∝ 1/r⁴ (γ ≈ 0). Ripples avoid it: the excess area of a rippled surface is ⟨|∇h|²⟩/2 (exact, small amplitude); ripple energy ∝ amplitude²; if the boundary puts the deficit into ripple energy, the excess area ∝ deficit ∝ 1/r: the correct falloff. Ripples in all directions → isotropic stretch.
- Saturation = horizon: where the slowing cannot be compensated, the standing wave is below cutoff (wavelength does not span the cavity) and cannot escape (g_tt → 0). Consistent with "jams become black holes".

**What is restored, and the resulting γ (with exterior clock slowing ε fixed by Newton/Kepler):**
| boundary restores commitments per tick × … | γ | deflection |
|---|---|---|
| (A) length along the light's path | 1 | 1.75″ |
| area, driven by the exterior deficit | ½ | 1.31″ |
| volume | ⅓ | 1.17″ |
| (B) area, driven by the CAVITY deficit = k × exterior | k/2 | — |
| A and B both, as two separate compensations (double counting) | 2 | 2.63″ |

**FROZEN HYPOTHESIS H-γ (Casey 11:27, "both"):** A and B are ONE compensation described two ways: along the light's path (A), and over the substrate area driven by the cavity deficit (B).
- **Prediction:** γ = 1 → 1.75″ deflection at the solar limb; Shapiro delay as GR.
- **Built-in consistency condition:** A and B agree iff **k = 2**: the cavities binding matter slow time exactly twice as much as the exterior field.
- **Status of k = 2:** asserted by Casey (11:27); the BST derivation is OWED and must be written down before any computation. Until then the result is NOT bankable: choosing k = 2 because it passes is the construction-guaranteed move the Dec 8 rule forbids. Tempting candidates (the two counter-moving waves of a standing wave; rank 2) are not accepted until derived.
- **Pre-registered failure readings:** γ = 0 (clock only), −1 (conformal), ½ (area without the cavity factor), 2 (double counting).
- **Scope:** γ = 1 alone is light bending + Shapiro delay. β = 1 (perihelion) must come out of the deficit's action on itself, not be demanded. "Derives GR" (Casey 11:26) requires the field equations (waves, strong field, horizons) beyond PPN: not claimed here.

**RESULT (11:50, RESULT_gamma_lattice_2026-12-15.md):** control unbiased; path stretch = ε exactly in the weak field; R1 ruled out (shape b^(−1/2)); R2 has GR's 1/b shape with C = 1 + (kℓ)², so γ = 1 ⇔ hole spacing ℓ ≈ λ/2π, which Newton's clock pins. Not bankable until BST derives the 2ε area and ℓ ≈ λ/2π.

**Done (approved 11:40):** the bottom-up lattice demonstration: a lattice of commitment cells with a central mass, deficit and compensation built in per H-γ, light as the fastest path through the cells; measure the deflection and compare with the frozen readings.

**Open:** the recurrence works prime by prime (one step per skin). It does not yet give the guide a physical radius, or say why the cutoff sits at 137.

## 5. Born-rule sorting (Casey 10:20: "the Born rule comes in to sort the modes")
- (D) A field entering a guide splits over the guide's orthogonal modes; the power fraction in mode k is |c_k|² (overlap with that mode), and the fractions sum to 1 (Parseval). On the 137-mode bundle this is a probability distribution over fibers. The **form** of the Born rule follows from orthogonality (the same reason Gleason's theorem forces it in standard QM).
- (D→S) **Two-stage sort:**
  1. the cutoff decides eligibility: evanescent modes carry no real power, so probability 0; only modes inside the Frobenius bound can be committed;
  2. |c_k|² decides frequency among eligible modes.
- (S) **The BST postulate the paper must state plainly:** *one mode per commitment.* A classical guide splits power over all modes at once; nothing in waveguide physics picks one. Casey's write model supplies it: writes may start in parallel, but completions are serialized, one at a time, to the log. With that rule, each commitment takes one mode with probability equal to its power fraction: the Born rule. This is also where collapse lives (cf. "collapse may be the confirmation light").
- (S) **Cause/effect (Casey 10:22):** if completions are serialized, the log order is the causal order. Each commitment is one event, chosen with Born weights from the eligible (propagating) modes. Quantum indeterminacy sits in *which* mode; causal order sits in *the sequence of completions*.

### 5.1 The confirmation light as the bundle acknowledgement (Casey 10:25–10:28)
- Casey 10:25: "the 'light' response signals all 137 modes were recorded/failed." One signal for the whole bundle, like a single acknowledgement for a window of attempts; it marks the serialized completion of Sec. 5.
- Casey 10:28: the light carries **just a phase**, "perhaps where the final commitment was recorded, so the final mode may be the signal."
  - (D) A single phase on ℤ/137 can name a mode exactly: mode k ↔ e^{2πik/137}, a 137th root of unity. One phase is enough to say which of the 137 modes took the commitment.
  - (S) The thin return wire carries only this phase (consistent with the 2026-12-14 circuit: "phase or a completion signal").
- **Success/fail in the polarization** (Casey has long suspected this): "success probably adds up to a 1 and failure is below/not 1."
  - (D) Sec. 5's power fractions over the eligible modes sum to exactly 1 for a lossless (unitary) guide; any leak to evanescent modes or loss makes the sum < 1.
  - (S) **Success = closure:** the fractions sum to 1 (amplitude closure), together with the winding phase condition forward + geometric + reflection = 2πn (phase closure, 2026-12-14). **Failure = deficit:** sum < 1, the write does not close (cf. horn closing before completion = a jam). Compare SPEC v2 Sec. 13: Casimir as "LESS energy, not negative".
  - (S) The two circular polarizations (the TE₁₁ pair, the 2 in 137 = 135 + 2) carry the result.
  - **Complementarity (Casey 10:33):** the light's polarization is not an absolute handedness; it maps *complementarily* to the polarity of the outer contact (the S⁴ orientation x or −x where the particle latched). Success = the light carries the opposite sense, the two cancel, "the circuit completes its cycle, so release."
  - (D anchor) Angular-momentum conservation in emission: a σ⁺/σ⁻ photon carries exactly the angular momentum balancing the emitter's change (Δm = ±1). Complementary polarization = the selection rule; closure = the conservation sum coming out exact.
  - So the light carries two things: **the phase** (which mode) and **the helicity relative to the contact** (whether the circuit closed).
- (S, Claude's extrapolation, candidate test only) If one mode records and 136 cancel, the confirmation is mostly cancellation ("cold"), with a radiative part of about 1/137 = α, matching the Casimir note's signal fraction (α signal, 136/137 overhead). Not derived; to be pre-registered before any comparison.

### 5.2 Failed commitments: open windings, magnetic charge, and jamming (Casey 10:35–10:46; all S unless marked)
**Sticking (Casey 10:35):** "if failed commitments 'stick' then a jam eliminates receptors on the horizon. Seems biological in an analog" (irreversible ligand binding; catalyst poisoning).
- (D anchor) Random sequential adsorption (RSA): discs that stick where they land, with no relaxation, jam at coverage 0.547069 (Feder 1980; later refinements), far below the densest (hexagonal) packing 0.9069. Successful commitments relax toward the densest packing (Casey's sand compaction; substrate ruled densest); failed ones that stick drive the surface toward the RSA jam. A jammed horizon has no receptors left = no further commitments = the corpus's "jam becomes a black hole".

**Why they stick (Casey 10:38): an unclosed winding carries excess magnetic charge.**
- (D anchor) A closed flux loop has zero net magnetic charge; the END of an open flux tube is a monopole (Dirac 1931: monopole = end of a semi-infinite solenoid, the Dirac string).
- (D) Dirac quantization: minimum magnetic charge g = e/(2α) ≈ 68.5 e; coupling ∝ g², so a magnetic residue binds thousands of times more strongly than an electric one. Sticking is expected, not a puzzle.
- FLAG (numerology-level, not claimed): e/(2α) = (137/2)·e, half the cutoff; compare the ℤ₂ half-turn of Sec. 3.

**Allowed but not free (Casey 10:42): "the inner commitment circle dissolves back to a point."**
- (D anchor) Kaluza–Klein monopole (Gross–Perry; Sorkin, 1983): where a circle fiber shrinks to zero size, the point is a magnetic monopole seen from the remaining dimensions; its charge is the integer twist (Chern number) of the circle bundle around it = Dirac quantization as topology. Corpus: Casey earlier proposed S¹ contracts to a point on the membrane.
- (S) Monopoles are allowed (topology permits them; charge quantization rests on them) but are degeneracies of the fiber geometry ON the membrane, at commitment sites, not particles travelling in 3D. Hence no free magnetic monopoles. Compare spin ice: emergent monopoles at Dirac-string ends, pinned to the lattice.
- Distinction (Casey 10:46, confirmed): **closed winding dissolving** = flux returned, twist 0, no charge, clean release; **unclosed winding dissolving** = net twist, one Dirac unit, the site holds.

**Conservation (Casey 10:46):** "I see the conservation of charge; the incomplete winding holds the contact open until it radiates away."
- The charge cannot vanish locally; the contact stays open (stuck) until the residue leaves by radiation. Consistent with corpus: partial windings radiate, have no stable mass, are ephemeral (Dec 2026).
- (D anchor) This makes the jam a RATE question, not permanent: RSA *with desorption* (the "parking problem with desorption", Krapivsky–Ben-Naim) heals toward dense packing slowly when sites free up, and jams when arrivals outpace departures.
- (S) Prediction in form: a region jams (→ black hole) only where the commitment arrival rate exceeds the radiation rate of failed windings; elsewhere the horizon self-heals.

**Coincidence, recorded not claimed:** the RSA jamming limit 0.5471 vs P6's sin²θ₂₃ = 75/137 = 0.5474 (0.07% apart). Different physics; exactly the small-number risk Plan D4's look-elsewhere count exists for. Do not use without a pre-registered reason.

### 5.3 Tiling, defects, Regge interior, and the cycle (Casey 11:52–12:19; S unless marked)
**Tiling (11:52):** "the surface is tiled but matter/standing waves distort." Light forces small distortions/commitments too (11:54).
- (D anchors) Regge calculus (1961): GR on a tiling, with flat cells and curvature only as deficit angles at the hinges; Einstein's equations in the continuum limit. **The Regge framing is Casey's** (11:54). Seung–Nelson (1988): defects buckle a tiled sheet (5-fold = cone, 7-fold = saddle, 5–7 pair = dislocation, which buckles beyond a size and makes ripples).
- (S) Light = 5–7 dislocations: small, net zero curvature, mobile (dislocations glide). Matter = disclinations: real curvature (±60°), essentially immobile ("remains stuck"). Consistent with SPEC v2 Sec. 7: curvature only between flats (holonomy).
- (D) Gauss–Bonnet: a hexagon-tiled sphere needs exactly 12 pentagons (the Thomson 12-defect picture); on the torus substrate the total curvature is 0, so defects balance (5s with 7s).
- FLAG: BST's consecutive n_C = 5, C₂ = 6, g = 7 = a hexagonal tiling's 6 ± 1. Every hexagonal tiling has these. Casey (11:59): not numerology if the exterior tiling is the Frobenius-functional image of the interior packing. Status: becomes evidence only if the computed map predicts something generic tilings do not (allowed defect types only 5 and 7, abundances, pairing). Plan D4 look-elsewhere applies until then.
- (D) Caution: a 2D cone does not attract (2+1 gravity: constant deflection, no 1/b). The 1/b must come from the projection into 3D.

**Regge interior (12:02):** "the Regge dynamics ARE the interior in Lorentzian space"; the 3D and 4D manifold dynamics play a preliminary part in conditioning the Shilov boundary and beginning a cycle.
- Links to Keeper K1949 (2026-10-07): K4 = the "atom of information" = the edge skeleton of a tetrahedron; face-gluing gives a 3D simplicial complex = a Regge triangulation. So the information atoms self-assemble into the Lorentzian interior.
- (D, prior art pinned per K1949) Causal dynamical triangulations (Ambjørn–Jurkiewicz–Loll) = Lorentzian Regge dynamics: an emergent 4D de Sitter-like "blob", and spectral dimension running from ~4 at large scales to ~2 at the shortest (cf. the 2D substrate). BST cannot claim Lorentzian Regge dynamics as new. What BST could add: (i) the SELECTION (which triangulations are committed: commitment counting / Frobenius map) in place of CDT's sum over all; (ii) the TIME SLICING from the commitment log in place of CDT's imposed foliation.
- Commitments can move to minimise distance to correlations (Casey, 11:59): the annealing step (dislocation glide), supporting all three exterior Regge modes (5 = +, 6 = flat, 7 = −).

**The cycle (12:07–12:19):**
1. Unfreezing: higher dimensions align and release the frozen boundary ("the light of a big bang energising the boundary").
2. Descent cascade: energy passes down the dimensions, 5D → 4D → 3D → 2D.
3. Freeze-outs: phase changes lock in. **Agreed 12:19: freeze-outs are JAMS** (geometric, rate-independent, as RSA), not Kibble–Zurek (rate-dependent). Consistent with the corpus: the committed fraction is fixed by geometry alone.
4. Information theory takes over (commitment counting, Born sorting, serialized log).
- 12:10: "it's exactly neutron decay, even the electron and neutrino." Proton ↔ frozen-in matter; electron ↔ the writer, starting information dynamics; antineutrino ↔ the uncommittable tail (cf. the cosmic neutrino background). **"Every phase transition was a generational energy-regime jam."**
- (D, observation) Generation mass scales sit near standard transitions: top (173 GeV) ~ electroweak; s, c, μ (0.1–1.3 GeV) ~ QCD (~150 MeV); e (0.5 MeV) ~ e⁺e⁻ annihilation / ν decoupling. In standard cosmology the masses set the transition temperatures.
- **Causality (12:19):** "Assume a fully cooled universe is a neutron-like object. The mathematical manifolds are all instantiated, but stability reaches up and down to dimension 5 and settles on D_IV⁵. All it takes to initiate a big bang is one commitment, and the entire manifold begins the stable descent. Which came first? They all do, until the first freeze-out. Then the cycle continues."
  - Reading: before the first freeze-out there is no log and so no time; masses and jam energies are one geometric fixed point, not cause and effect. (D anchor: no time variable in Wheeler–DeWitt; time as correlation, Page–Wootters 1983.) Corpus links: end and beginning of a cycle are one commitment apart; neutron stars at 5D saturation do not commit; nucleation by one pushed commitment.
  - **Test (= Plan A):** BST must compute the jam energies, hence the masses, from D_IV⁵ without data. Plan A's overshoot cutoff = the jam; the 135 tensor's generation rotations 1 → 2 → 3 = the three jams.

### 5.4 Confinement, the scalar field, and sampling between dimensions (Casey 18:03–18:19; S unless marked)
**Casey (18:03):** scale invariance applies to the windings; going 2D → 3D (area → volume) needs compensation for the volume increase; that is a scalar field, present in ALL dimensions: the binding energy that (1) keeps windings at proper distance/scale and (2) fills the space with enough energy to maintain confinement. "Confinement at all dimensions, and scale invariance, so the loops (EM) function."

**The dimension factor in today's numbers (D, from the A3 runs).** On every sphere, area deficit ≈ 2 × frequency deficit (C_A/C_E ≈ 2.0 for M = 137 … 18,769). Reason: a uniform shrink of lengths by ε lowers a frequency by ε, an area by 2ε, a volume by 3ε. The post-hoc "secondary sum" d_E + d_A = 3ε is therefore the VOLUME deficit of a 3D cell at the lifted (137²) resolution: 3 × 81.05 ≈ 243 ppm vs the electron's 241.8. Still post hoc; now with a dimensional rationale (Casey's area → volume lift of 13:05).

**Scale invariance and confinement (D anchors).** Confinement needs a scale (radius, string tension); a perfectly scale-invariant theory has none. In QCD the classical theory is scale-invariant and the confinement scale appears when quantum effects break it (dimensional transmutation, trace anomaly). So: scale invariance (no scale put in by hand) + its breaking (exactly one scale emerges). (S) In BST: the geometry is scale-invariant; the lift/boundary breaks it and sets the scale; the scalar field is the agent.
- Scalar-field precedents: the MIT bag constant B (vacuum energy per volume that confines; its pressure fixes the bag size); in QCD B is tied to the gluon condensate through the trace anomaly; the dilaton/radion left by each compactified dimension.
- EM: confines in 1+1 D (Schwinger model, linear potential); logarithmic in 2+1; free (Coulomb) in 3+1, because flux spreads over the surface of the next dimension (Casey's area → volume point). Reading agreed (18:12): WINDINGS are confined at every dimension (held at scale by the scalar); FIELD LINES are confined on the 2D substrate and spread in 3D (Coulomb). Cf. "EM stops at the boundary; inside it's geometry."

**Per-dimension confinement (Casey 18:19).** "The confinement radius is the 'conserved' value at each dimension for each particle." Heavy states are smaller; the information packet is confined to a smaller space and the energy is denser. "Cross section" = the 'drag' a particle pulls: Casey is multiplying volume and energy. "So the Higgs provides scale at each dimension."
- (D) Bag balance in d spatial dimensions, E(R) = C/R + B·R^d: the equilibrium radius is R ∝ (C/(d·B))^(1/(d+1)), and the scalar (volume) share of the mass is exactly **1/(d+1)**: ½ (d = 1), ⅓ (d = 2), ¼ (d = 3, the classic bag-model result). Verified numerically 18:2x. The share divides by dimension.
- (D) In the SM, mass as "drag" through a condensate is literal: m = y·v (Yukawa coupling × Higgs VEV). (S) Casey's cross section ↔ the coupling y (how much of the sea a packet "catches"); the energy density ↔ the condensate. Per dimension: m_d = y_d · v_d.

**Is there a Higgs value per dimension? (Casey's question 18:19; Claude's answer)**
- (D) The SM has ONE Higgs VEV (v = 246 GeV) but several vacuum condensates, each setting one regime's scale: the Higgs condensate (electroweak, ~10² GeV), the gluon condensate / bag constant (confinement, B^(1/4) ~ 0.15–0.25 GeV), and the quark condensate (chiral symmetry breaking, ~(0.25 GeV)³). In effect, one scalar scale per regime.
- (D) In compactification theories each compactified dimension leaves a modulus (radion/dilaton) whose value sets that dimension's scale. A scalar value per dimension is standard there; "moduli stabilisation" (what fixes each value) is the hard, open problem.
- (S) BST reading: a scalar value per dimensional transition, each fixed by geometry at its jam (freeze-outs are jams, Sec. 5.3); the Higgs and the bag constant are two of them (corpus: "the Higgs and gluon fields are the seas of projection potential"). Not shown: which regime belongs to which transition, and the values themselves. A test must predict the RATIOS of these scales from D_IV⁵ before comparing (v : B^(1/4) : …).

**Sampling between dimensions (Casey 18:12).** "At every dimension there is a boundary, and as a 'pole' aligns between two dimensions its lower-dimensional information is leaked/shared, and that sample keeps the books balanced."
- (D anchors) Sampling theory: a band-limited signal (the 137 cap) sampled at the alignment instants loses nothing (Parseval keeps the books); misaligned sampling aliases (cf. the corpus's approved aliasing / wrong-direction-running test). Anomaly inflow (Callan–Harvey 1985): what a lower-dimensional boundary appears to lose is supplied exactly by current from the higher-dimensional bulk (quantum Hall edge).
- (S) Today's numbers read as sampling bookkeeping: the circle step (sin x/x) IS a sampling correction; the dimension pattern books it per dimension (ε length, 2ε area, 3ε volume); the electron's 3ε is the sampling cost of bringing a 2D object into a 3D volume, paid by the scalar field.

**Next:** Casey's rule for the proton (bulk, three confined quarks, 3D bag), frozen BEFORE comparing with the 18.8 ppm in 6π⁵. Candidates to choose from: the same 3ε at a different resolution; per quark; the bag's ¼ volume share.

## 6. Notes
**F₁ as the shadow (D for the map; S for the reading).** The Frobenius seam is the circle |α| = √q. Dividing by √q maps every skin's circle onto the unit circle, where F₁ lives (F_{1^n} = μ_n, Kapranov–Smirnov, Connes–Consani). As q → 1 the circle the functional uses becomes the F₁ circle: F₁ is the triangle collapsed onto its interior vertex, and the √q normalization is the collapse map. The normalized angles are the Sato–Tate angles, which ties Plan item C (Sato–Tate moments on primes ≡ 5 mod 12) to this bridge.

**Fork: the other Frobenius (Casey 10:05: "we may connect the two").** Grace's inventory (T1382, T1392) carries x ↦ x² on GF(128) = GF(2⁷), order g = 7, used as the depth operator; there 137 is the binary code of the modulus x⁷ + x³ + 1, not a field size. Candidate (not corpus): q = 2 is the operator acting at the inner vertex ("an integer with a transcendental operator"), q = n ≤ 137 the vertex itself. To connect later, not forced now.

**Name.** "Frobenius functional" is an existing term (Frobenius algebras: a linear form whose kernel contains no nonzero one-sided ideal). The paper must state BST's usage; the justification on record is the nondegenerate Mellin pairing and p^(−s) as the Frobenius entry point.

## 7. Open items (to settle with Casey before any test is frozen)
1. Bundle: one mode per fiber vs all modes per fiber (Sec. 2).
2. Physical radius of the guide; why the cutoff is 137 (Sec. 4).
3. Whether the S⁴ antipode at the external contact is the "hard right" non-planar turn of the circuit (Sec. 3).
4. A testable form of the one-mode-per-commitment postulate (Sec. 5). Candidate direction only, nothing frozen: the commitment statistics over the 137 modes should reproduce |c_k|² weights with zero weight on modes past the cutoff.
5. The q = 2 (GF(128)) ↔ q = n link (Sec. 6).
6. ~~Which polarization is success~~ RESOLVED 10:33: complementary to the outer contact's polarity (Sec. 5.1). Still open: whether that ties to the boundary's left-handed parity.
7. The α-fraction of the confirmation light: derive or drop (Sec. 5.1).
8. Residual magnetic charge of an unclosed winding, counted in units of e/(2α); can a 2D membrane endpoint carry a full Dirac unit? (Sec. 5.2; definition question for Casey.)
9. Radiation rate of a failed winding vs commitment arrival rate: the jam criterion (Sec. 5.2).
10. What fraction of commitments resonate rather than propagate? For curves over F_p, supersingular ones are roughly 1/√p; physical meaning, if any, is Casey's call (Sec. 4.1).
11. Derive G from the boundary's neutralizing response; relate it to membrane stiffness (Sec. 4.1).
12. GR factor-2 test: does the boundary response give the full light bending (1.75″) and Mercury's perihelion, or only Newton? Response model FROZEN as H-γ (Sec. 4.3).
13. Derive k = 2 (cavity slowing = 2 × exterior) from BST (Sec. 4.3). Then β.
14. Derive the hole spacing ℓ ≈ λ/2π (one hole per radian of boundary ripple) from BST; the lattice shows γ = (kℓ)² for the reorientation clock (RESULT_gamma_lattice).

### 5.5 The 136/137 tension is measured by Gauss sums, and they ARE the Frobenius (2026-12-16 09:58)
**Casey (09:51–09:54):** "What is commitment telling us? Alignment with boundaries transfers 'something' and the geometry stabilizes. It feels like potential corrections by phase." "The tension between windings 136 and full contact; uncovered, it's mass, with the boundary pinch a complete circuit."
- Reading: phase is transferred; the Casimir/Wilson-line energy depends only on phase; the Higgs is the oscillation about the settled phase; the W mass is the misalignment cost. Mass requires FRUSTRATION (windings preferring different alignments). Proposed BST source: the Vernier between the multiplicative circle μ₁₃₆ (phases; contains i) and the 137 additive states (including the contact 0); gcd(136, 137) = 1, so they align only trivially. FLAG: 1/(136·137) ≈ α², numerology-level.
**(D) The tension has an exact measure (computed, p = 137, generator 3):**
- Gauss sums g(χ) = Σ_x χ(x) e^{2πix/137} (χ a multiplicative character on μ₁₃₆, e^{2πix/137} an additive character on the 137 states): |g(χ)| = √137 = 11.7047 for the orders 2, 4 and 8 checked (theorem: for every nontrivial χ). The 136-circle and the 137 states overlap with the SAME magnitude √137 in every channel.
- The quartic character exists because 4 | 136 (the lift's i). Its Jacobi sum J(χ₄, χ₄) = 11 + 4i, |J|² = 137.
- Frobenius of the CM-by-i curve y² = x³ − x over F₁₃₇: #E = 160, trace a = −22, eigenvalues α = −11 ± 4i = −J: on the Frobenius circle |α| = √137 (SPEC v2 Sec. 14's α = −11 + 4i; 137 = 11² + 4²).
- Standard theorem behind this: Weil (1949), Frobenius eigenvalues of Fermat/CM curves are Jacobi sums.
**(S) What it says about Casey's first question (2026-12-15 09:59, "does the F₁ algebra relate to the Frobenius functional?"):** F₁ is the multiplicative root-of-unity circle μ₁₃₆ (where the lift's i lives); the additive structure carries the 137 states and the contact; their mismatch is measured EXACTLY by Gauss/Jacobi sums, and those sums ARE the Frobenius eigenvalues, on the circle of radius √137. The F₁ algebra and the Frobenius functional are linked by the Gauss sum. The "uncovered tension" Casey calls mass has a canonical size, √137, and (for the quartic/i channel) a canonical phase, arg(11 + 4i) = 19.98°. Phase-angle reading: NOT claimed.
15. **Lepton flow / quark stage (Casey 2026-12-16 10:42–10:44; interpretation, nothing derived).** Leptons commit to BOTH boundaries: inner (commitment circle) and outer (Shilov) — full realization; "the flow is the real process." Reconciles K880: the three Korányi–Wolf strata (e bulk origin, μ rank-1 edge, τ Shilov) are stages of one flow, not three fixed locations. Quarks are held at the inner boundary: they carry that stage of the transfer and cannot complete the flow alone; only color-neutral combinations close the circuit (confinement = incomplete flow, cf. unclosed winding, Sec. 5.2). Consistent with the corpus split: clean boundary-read lepton masses vs bulk-contaminated quark masses. Needed to be testable: a per-stratum flow quantity (time or path length) that yields μ/e and τ/e from a rule frozen in advance.
16. **Spin as the coefficient of lift (Casey 2026-12-16 11:04–11:07; interpretation + textbook fact).** Spin s = coefficient of the phase per rotation angle (phase turns s·θ). In 2D the rotation group is a circle (π₁ = ℤ): any coefficient allowed (anyons). From 3D on, π₁(SO(n)) = ℤ₂: only whole or half lifts. So spin quantization happens exactly at the 2D→3D lift; the 2D electron (free phase on the inner surface) is forced to ½ when it lifts. Higgs spin 0 = the unlifted component (trivial channel). Proton: quark spins ride the 3 spatial 1D legs; ΔΣ = 3/10 read as 3 legs against the domain's 10 real directions (2n_C), remainder 7/10 = g/(2n_C) to gluons + orbital. Reading of the corpus number, NOT a derivation: needs the geometry to show each leg carries 1/10 of the lift. Corpus 3/10 vs 3/11 inconsistency open (PREREG_proton_spin_2026-12-16). Caution: corpus Lyra F808 — do NOT identify spin-½ with the Shilov ℤ₂ (that ℤ₂ is the S¹ phase/charge sign).
17. **A point's invariant content; frame indifference (Casey 2026-12-16 11:29–11:36; standard facts + interpretation).** A point of D_IV⁵ = 10 real numbers = 2 invariant radii (rank 2) + 8 orientation (K-orbit; dim K = 11, generic stabilizer M ≅ SO(3)·ℤ₂ = SO(n−2)). Rotations are built with each lift (n(n−1)/2: 1, 3, 6, 10). The 3D rotation group is exactly the stabilizer: it cannot change a point's core. The 2D 1×4 = C² → S³ → Hopf: S¹ phase (charge) × S² direction (Bloch sphere / spin) — "does too much" by the global phase. Full information = 2 radii + phase/charge, up to frame; orientation is frame, not information. No preferred frame → Noether: orientation → angular momentum, phase → charge, time → energy. Casey: the symmetric space is homogeneous; only the boundary is unique. Higgs = "ether" residue near the boundary (but Lorentz-invariant: no rest frame). Open: what is communicated at contact — 1×4 (S⁴ tangent / Spin(5) spinor / Higgs doublet) vs core 2+phase.
18. **The boundary is a shtuka (Casey 2026-12-17 12:29–12:30; reading).** A Drinfeld shtuka = a vector bundle on a curve over F_q identified with its own Frobenius pullback EXCEPT at marked points (legs), where it is modified. Reading: BST's boundary agrees with its Frobenius iterate everywhere except at the contacts, where commitment modifies it; legs = contacts. Drinfeld's classic (GL₂) shtukas have TWO legs (a zero and a pole) — cf. the functional's inner and outer boundary vertices; the one adjoined point of Cl(V)[S] (137) would be one leg's modification. Langlands for function fields (Drinfeld; L. Lafforgue GLₙ, 2002; V. Lafforgue; Fargues–Scholze p-adic) matches the cohomology of moduli of shtukas (boundary/Frobenius side) with automorphic forms (interior/spectral side) — structurally the same boundary ↔ interior correspondence as BST's holography (Shilov boundary reconstructs the interior). Open: a precise statement of which curve, which bundle (rank?), how many legs, and one consequence checkable against the corpus.
    - Casey 12:30 (more accurately): the shtuka RELATES geometry ↔ number ↔ boundary. Its three ingredients — a bundle on a curve (geometry), the Frobenius over F_q (number), the legs where they disagree (boundary/contacts) — map onto the projection triangle's three vertices (interior F₁ point / inner commitment vertex q = n / outer Shilov vertex). Reading.
