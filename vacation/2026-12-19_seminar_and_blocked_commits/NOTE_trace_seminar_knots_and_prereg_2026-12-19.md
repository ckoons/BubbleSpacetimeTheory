# The 2.x question and the Seminar of Predecessors

Casey Koons with Claude (iPad session), 2026-12-19. Speculative, tier S throughout. Nothing here is derived.

## 1. What does a commit erase? (pre-registration stub)

### The idea (Casey)

- alpha is better read as an operator than as noise: a ratio set by boundary tension. It acts on both signal and noise in the boundary channel. In Shannon's terms it belongs in the transfer function, not the noise figure.
- The running of alpha (137 inside, 137.036 outside) would then be the channel's frequency response, alpha(E) in the role of H(f). The horn is the filter shape.
- Is the operator invertible? If it is, nothing is lost crossing the boundary. If it isn't, the part it discards is the holographic erasure.
- Casey's expectation: about 2 bits per commit. If the number is 2.x, the question is what x is. Working name: the holographic trace.
- On sqrt(7) (Casey, verbatim intent): "the special non-invariant smallest prime that can count steps in D_IV^5."

- Casey, follow-up: "if it's sqrt, it counts in the boundary." Reading: the integer (the norm, 7) is what the interior counts; its square root (the length, sqrt(7)) is what the boundary measures. Same pattern as the flat's edge at sqrt(137) commitment radii. sqrt(7) is algebraic but irrational: one step out of the discrete interior, not yet transcendental.
- Supporting lattice facts (standard, checkable): 7 is the smallest rational prime that splits in the Eisenstein integers (2 and 5 stay inert, 3 ramifies). The norm-7 shell of the hexagonal lattice is its first chiral shell: 12 points, in two mirror-image orbits of 6 that no reflection exchanges. Casey's clarification: "non-invariant" means not a classic D_IV^5 invariant; the 7 here is the norm (the lattice count whose square root is the shell distance). Keep it distinct from g = 7 the genus. Whether the norm-7 shell and g = 7 are linked is a separate, open question. The count of 12 matches the energy debt of 12; possibly a coincidence, but checkable.

### Candidates, written down before any search for matches

| Label | Value of 2.x | x | Source in the corpus |
|---|---|---|---|
| A: shell gap | sqrt(7) = 2.6458 | 0.6458 | Hexagonal shells: flat interior packs within 2 ticks, the loose layer settles within sqrt(7); the difference is "distance and gravity" (Casey, Dec 2026) |
| B: packing gap | 2/eta = 2.2053, eta = pi/sqrt(12) = 0.9069 | 0.2053 | Substrate is the densest packing (Casey ruling); 2 bits per circle, counted per hexagonal cell |

Reading under A: 2 bits commit cleanly; the 0.646 trace is not lost but reappears in 3D as the boundary's global mode (gravity).

### Discipline

1. Compute the erased bits per commit from the shell geometry alone, before looking at any target.
2. A candidate counts only if the same x appears in at least one independent place, such as the gravity coupling or the Bell interior-to-exterior value (already on the test list as the single half-circle refraction function).
3. If neither candidate appears independently, record it as numerology and close it.
4. Landauer check (Casey expects Landauer "will find a seam"): if x is erased, it costs kT ln 2 per bit. If it becomes gravity, show where that energy is booked. State what sets T at the substrate.

## 2. The Seminar of Predecessors (Casey's design)

A teaching and thinking tool: avatars of the people whose work comes before BST, each grounded in their own writings, arguing with one another and with Casey.

### Modes

1. **Native context.** Each figure knows only what was known in their own time.
2. **Moving forward.** The panel advances through history and absorbs new results as they land. A timeline ledger records which results each avatar "has read" at each step, so nobody cites a paper before it exists.
3. **Today.** Everyone stands in 2026 with the full record and meets BST as informed peers.
4. **Reverse.** Each figure starts fresh from today and reads backward, then speaks. The hope: someone comes up with something new and simpler.

**Freeze rule.** An avatar that repeatedly refuses results that have been confirmed again and again is frozen.

### Cast (first draft)

Boltzmann, Riemann, Elie Cartan, Harish-Chandra, Shannon, Landauer, Wheeler, Wyler, and John Bell. Bell's note from Casey: "we all have ideas that never bloomed, and someone may recognize the number or the question."

Ground each avatar in its own writings and let it disagree with BST where history says it would. A panel that agrees is a mirror.

### Opening questions

- **Boltzmann:** Is a commitment the thing being counted, or just a new name for a box?
- **Riemann:** You wrote that space at very small scales might be discrete. Did you mean it, and what would make you believe it? (Casey: especially wants this answered.)
- **Cartan:** Of all the bounded symmetric domains, would you have guessed one is special? What would you need before calling D_IV^5 physics rather than coincidence? (Casey: especially wants this answered.)
- **Landauer:** If each commit costs kT ln 2, what sets T at the substrate?
- **Shannon:** What is the channel capacity of the boundary? Put to him: alpha is an operator (boundary tension ratio) that changes both signal and noise. Is it invertible?
- **Wheeler:** If BST is a mechanism for "it from bit," which of your ideas would you give up first?
- **Wyler:** What would you do differently, and what should Casey avoid?
- **The whole panel (reverse mode):** What does BST explain that you didn't know needed explaining?
- **The whole panel:** What is x in 2.x? (Section 1.)

### Epitaph

Chosen in the spirit of Boltzmann's S = k log W:

> **D_IV^5 — the substrate abides.**

## 3. Pre-registered toy spec: blocked commits as gravity (written 2026-12-19, before any code)

### The idea (Casey)

"If the point on the interior doesn't move, the commitment process chooses another integer, and that allows the boundary to fill up. Sounds like gravity."

Reading: a committed site is fixed. A new commit aimed at an occupied site takes the nearest free site on the next norm shell around it. Near dense commitment, more commits are bumped, so the boundary fills unevenly. Claim under test: the accumulated bumps form a long-range field with a gravitational shape.

### Rules (frozen here; any change is a new pre-registration)

1. Substrate: hexagonal (Eisenstein) lattice, L x L, periodic (torus), L = 512.
2. Source: a fully committed disc of radius R0 = 16 at the centre.
3. Commits: N commits, each aimed at a site drawn uniformly at random. Free target: commit there. Occupied target: search norm shells 1, 3, 4, 7, ... around the target and commit at a free site on the smallest-norm shell that has one.
4. Ties: uniform random among free sites on that shell (main run). Deterministic lowest-angle choice is a recorded variant only.
5. Fill levels: stop and measure at 10%, 30% and 50% of the lattice committed. 20 seeds each.
6. No commit ever moves after it lands.

### Observables

- F(r): mean radial component of the bump vector (landed minus aimed), outward positive, binned by the aimed site's distance r from the source centre. This is the force-like quantity.
- rho(r) minus rho(far): excess fill density at distance r.
- D(r): mean bump length.

### Predictions, stated before running

- **Gravity-like:** F(r) falls as a power law with fitted exponent -1 +/- 0.1 (the 2D Newtonian form; potential ~ log r) over at least one decade, 2 R0 < r < 20 R0, at one or more fill levels.
- **Null (the expected failure mode):** F(r) falls exponentially with a finite screening length. Bumps then only see local occupancy and the mechanism gives no long-range field as stated. Distinguish by comparing an exponential fit with a power-law fit (AIC, with the decision rule fixed now: a difference of 10 or more wins).
- **Universality (equivalence-principle check):** two sources with the same commit count but different shapes (disc versus ring of equal area) must give the same F(r) for r > 5 R0, within seed scatter. If shape matters at large r, the field is not gravity-like even when its power law fits.

### Kill conditions

- Exponential F(r) at every fill level: the mechanism as stated is rejected. A follow-up would need bumps that cascade (one bump shifting the sites later commits see), and that must be pre-registered separately.
- A power law whose exponent is outside -1 +/- 0.1: record the exponent, and claim nothing.

### Status

Spec only. No toy number claimed and no code written. Before building: run /toy claim, and Casey approves the rules above.

## 4. The tie, and pinning the q link with Arithmetic Tensor Geometry (2026-12-19, ~10:00)

### Casey's statements

- Curvature lives in the gaps between flat commitment circles (Regge: flat tiles, curvature in deficit angles). Light cannot go straight through a gap without following the curvature or flying above it.
- The gaps resemble prime gaps: "analogy, but Riemann sees it."
- "The tie is the Frobenius functional endomorphism."
- The q link can be pinned with Arithmetic Tensor Geometry (ATG, OpenAI's framework behind its Riemann and abc work; discussed 2026-12-18): "it feels like the basis of the concept."

### Corpus status (read first)

- DEF_Frobenius_Functional_Definition (vacation/2026-12-14_arithmetic_boundary) already assigns q per vertex: interior q = 1 (F1), inner q = n (prime power, ceiling 137), outer q = -1. The open item is its item 5: the q = 2 (GF(128) Frobenius) to q = n link.
- NOTE_boundary_structures_at_137: GF(128) (characteristic 2) and F_137 (characteristic 137) admit no ring map either way. Any link must avoid a ring map.

### Proposed link (tier S; conditional on ATG being valid)

- ATG keeps two errors apart: small in size (archimedean) and small in divisibility (2-adic, entries in 2^(cn) Z). The product formula (the absolute values of a nonzero rational over all places multiply to 1) forbids being small in both.
- The product formula lives over Q, where the 2-adic place and the archimedean size of n coexist for the same number. No ring map between characteristics is needed.
- Reading:
  - q = 2 is a PLACE, not a field size: ATG's divisibility side. GF(128) is the residue field at 2 of the degree-7 unramified extension of Q_2, so 2 = the place and 7 = g = the residue degree.
  - q = n at the inner vertex is the SIZE side: the archimedean value of the commitment index, n^(-s).
  - The product formula is the tie: a commitment cannot be cheap in both size and divisibility. This is Casey's Dec 17 picture (addition inside, multiplication at the boundary, RH as the tension between them) written as an equation.

### Gate (pre-registered; nothing computed)

ATG's cost functionals satisfy four axioms: normalization, monotonicity, additivity, and multiplicativity under tensor product. Test whether BST's commitment-correlation cost on the hexagonal substrate satisfies all four.
- Pass: the substrate is a model of ATG, inherits its cost floor, and the q link is a theorem rather than a reading.
- Fail on any axiom: record which one; the link stays a reading.

### Before the gate

1. Read the primary sources. CORRECTED 2026-12-19 11:50: arXiv 2612.21913 and 2612.01637 are third-party papers, not OpenAI's. The primaries are the OpenAI Math Release preprints; see DRAFT_ATG_gate_for_BST_2026-12-19.md, Section 0.
2. Known cautions: ATG's general tensor theorems (1.1, 2.1, 8.1) are outside the Lean-checked part; attribution dispute with Bryant and Tupper ("Diversity Theory").

### Proposed toy observables (not yet approved by Casey)

- Count 5- and 7-fold defects around the source in the Section 3 toy; their density against distance.
- Ray-trace deflection against impact parameter b. Pass/fail line: constant deflection (2D cone, cosmic-string-like) versus 1/b (Einstein). The 2D substrate alone is expected to give constant deflection; 1/b must come from the lift to 3D.
- Corpus item 12 (DEF note) already holds the GR factor-2 test (1.75 arcsec versus Newton's 0.87). Note: a conformally flat boundary bends no light, so mass must break conformal flatness (Weyl curvature).

### Seminar

Shannon gets the ATG papers for a night. Casey: he "may see the path to Riemann himself."

## 5. The commitment circle as a (2,3) torus knot (2026-12-19, ~10:20)

### Casey's statements

- "You can collapse any loop on a torus to a point." Corrected in discussion: loops winding around or through the hole cannot be contracted (fundamental group Z x Z). Casey: "not around the hole in the donut... I'd find a thin donut." Reading: shrink the tube radius so meridian loops are metrically point-like while winding numbers stay conserved (topology unchanged). This is the Kaluza-Klein move, and it matches the corpus's tiny time circle.
- "The commitment circle closes on the point of the torus and around the hole."
- "It's a thread through the point, 2 to 3; you can wind it with one string through the point twice." This is what "like a trefoil" meant.

### Reading (tier S; the knot facts are standard)

- One closed string winding 2 times one way and 3 times the other on a torus is the (2,3) torus knot: the trefoil. T(2,3) and T(3,2) are the same knot.
- 2 = rank, 3 = N_c. The torus's two loop generators (Z x Z) give rank 2 directly.
- The trefoil is chiral: the left- and right-handed trefoils cannot be deformed into each other. Handedness is built into the knot, a candidate source for the boundary's left-handed preference (corpus).
- The trefoil is the simplest nontrivial knot (crossing number 3).

### Open

- Which handedness is matter, and does the mirror trefoil read as antimatter (corpus: antimatter from reversed windings)?
- Does a commitment's knot type set its mass contribution, with the unknot (1,1) massless?

### Casey's answer to the open items (10:22)

- "Matter doesn't commit; it stays on the 3 side. EM information commits all the way down to 2."
- "I see 2 left, 3 right, but that's from me standing on the right."

Reading: the trefoil's two windings split by role. The 2-winding is the committing side (EM information, written to the 2D substrate). The 3-winding is the side that stays in 3D (matter: three axes, resonant, reflected, not committed; consistent with the corpus ruling that matter must not sit on the committed side). Handedness is a statement about where the observer stands. Every observer in our universe stands on the 3 side, so the preference looks universal to us; seen from the 2 side it is the mirror knot.

Check owed: parity violation in the weak force is measured, not a convention (Wu, 1957). The reading must explain why all 3-side observers get the same handedness, not merely say that it depends on viewpoint.

Casey (10:24): "I even see it from 3D, where my nuclei live." Candidate answer to the check above: every observer is built from 3-side matter (nuclei), so no observer can stand on the 2 side, and the same handedness is forced on all of us. It also fits that parity violation shows up in the weak force, the process in which matter's information crosses from the 3 side to be committed on the 2 side (neutron decay: the electron writes). Handedness would be visible exactly where the knot changes sides. Tier S.

Casey (10:25): "the interior boundary to exterior boundary Frobenius triangle takes a hard right." (Corpus: the Frobenius functional circuit's bigger tube "takes a hard right and hooks upward near the boundary"; DEF note open item 3 asks whether that turn is the S^4 antipode at the external contact.) Reading: a hard right turn out of the plane is chiral, like a helix, so the projection path itself carries a handedness. Traversed the other way (exterior to interior) it is a hard left. Candidate: the circuit's hard right and the trefoil's handedness are the same chirality, both seen from the 3 side. If so, open item 3 and the parity question close together. Tier S.

Casey (10:27): "I sort of even see a direction flip in the commitment, the two quarter turns." (Corpus, Euclidean-to-Lorentzian rule: inner curvature gives a quarter turn, the lift at the external boundary is i, and the double turn gives -1.) Reading: i x i = -1, a direction reversal built into every commitment. Two candidate meanings, not exclusive: (a) the metric's minus sign (corpus: time positive, orientation negative); (b) if the quarter turns are half-angles, as for spinors, then -1 is the fermion sign: a full 360-degree rotation returns -1, and 720 degrees is needed to return to +1. (b) ties to the already pre-registered Z2 half-angle test. Tier S.

## 6. "The point is the circle" (Casey, 13:44)
- "The energy debt is winding 12 times around the circle."
- "The point is the circle: seen from the inside, the point is the contact, and the 2D tiling is the circle. Just as the Higgs rolls up to the boundary and the windings close (gets 3D mass), the 2D commitment circle closes via the boundary curvature."
Standard math that matches (D for the math; reading S): BLOWING UP a point replaces it with the circle of directions through it (real projective line, a circle). Seen from inside, a point is its circle of directions. With the thin donut (Section 5), the same object is a point from far away and a circle up close.
Logged as curiosity only (not evidence): the sqrt(7) shell has 12 points (Section 1), and the energy debt is 12 windings.

## 7. The 12 defects as the shadow of the energy debt (Casey asked, 13:45; added on his "Yes")
Standard math (D): a hexagonal packing closed into a surface has total defect charge sum(6 - z_i) = 6 chi (Euler). Sphere: chi = 2, so exactly 12 five-fold defects, each with deficit angle 60 degrees; 12 x 60 = 720 degrees = 4 pi, the sphere's total curvature (Gauss-Bonnet; Regge picture: flat tiles, curvature in 12 points). Torus: chi = 0, so NO net defects are required.
Reading (S): the energy debt of 12 is the cost of closing a flat 2D tiling with curvature into a sphere. 720 degrees = two full turns, the spinor return angle (Section 5's quarter-turn flip completed).
Sharp, checkable line for the corpus's already-approved Thomson-solver test of the 12-defect/winding picture:
- PASS: the debt of 12 appears exactly where a 2D patch closes into a sphere (circle-to-sphere turn; proton as sphere; the 3D side), and is ABSENT on the flat torus substrate.
- FAIL: a debt of 12 is required on the torus itself (Euler forbids net defects there, so it would have to come from something other than closure curvature), or a sphere closure gives a debt other than 12.

## 8. A unified addition/multiplication rule at the boundary, and RH (Casey, 13:59, "please make a note")
Casey: still fitting how a unified addition/multiplication rule works at the boundary; wonders whether the Riemann hypothesis depends on it.
Today's pieces of that rule:
- The commitment as two legs: outer -> inner = multiplication (x p); inner -> circle = addition (+1). The conformal "ax + b" group holds both.
- In characteristic 2: XOR = addition, AND = multiplication, with the GF(128) Frobenius x -> x^2 on the multiplicative side. The three-unit commitment = [3,2] parity code; comparison = XOR (reversible; the Landauer cost is paid when the parity bit is discarded).
- Over Q: the product formula ties size (archimedean) to divisibility (p-adic); ATG extends it to tensors.
Context on RH (standard): over finite fields, Weil proved RH because the curve has a Frobenius, which lives where addition and multiplication coexist in one geometry. For Z, no such Frobenius is known at the archimedean place; the F1 ("field with one element") program and Connes-Consani seek exactly the missing structure that would unify + and x there. So the mainstream view agrees in form with Casey's suspicion: RH for Q is widely believed to hinge on a unified addition/multiplication structure at the archimedean place.
BST's candidate for that structure: the boundary's two-leg commitment (Frobenius functional, Sec. 4 of this NOTE; DEF note in 2026-12-14_arithmetic_boundary). Open.
Casey (14:00): "I bet with the right 'spin' it inverts." Standard facts that fit (reading S): (1) on the circle, multiplying unit complex numbers = adding angles (e^{ia} e^{ib} = e^{i(a+b)}); the exponential/log map is the exact exchange of + and x, and a rotation (spin) is where both are the same operation. (2) The zeta functional equation inverts s -> 1 - s; its fixed line is Re(s) = 1/2, the critical line (the corpus's Cartan-involution reading). Either may be "the right spin".

## 9. The dimensional split, and Born discarding the rotation (Casey, 14:03-14:06)
- Casey corrected Tally: non-commuting is not about curved or hyperbolic spheres; it is a dimensional split. Fact (D): SO(2) is commutative; SO(3) is the first non-commutative rotation group, even in flat space. Holonomy/curvature is a separate effect.
- So two things switch on together at 3D: non-commuting rotations, and the Born rule forced by Gleason's theorem (dimension >= 3).
- Casey: "Born throws away the rotation." Fact (D): |r e^{i theta}|^2 = r^2; the Born rule keeps the magnitude and discards the phase (the 2D commuting rotation). Nuance: relative phases have already acted through interference before the outcome; the Born rule discards each outcome's phase at the record.
Reading (S): at the 2D-to-3D lift, the commuting rotation (phase) is what is erased, and the magnitude squared (the count) is what is committed. Consistent with the corpus line "superposition is the information thrown away upon commitment".
Casey (14:06): "So that's why we have 'projections'. Not commuting terms." Fact (D, standard QM): commuting observables share one eigenbasis, so all can be recorded together and nothing must be discarded. Non-commuting observables have no joint basis, so a record must PROJECT onto one basis and discard the complementary information (complementarity, uncertainty). Reading (S): projection is the price of non-commuting, which begins at 3D; 2D commutes and needs no projection.

## 10. GHZ arithmetic, W multiplication (Casey, 14:14, "make a note")
Casey: the corpus has no place where W-type correlations should show up; "it feels like GHZ = arithmetic and W = multiplication." Question: do both reduce to the commitment circle, or do we get two correlations for the price of one?
Facts (D, from RESULT_commitment_tensor_char2): the commitment tensor has integer entries, so it is ONE object over Z. Inverting 2 makes it GHZ (a shared bit, 1 bit); at the prime 2 it is W (0.918 bits).
Reading (Tally, S): one correlation, priced at two places, not two correlations. GHZ and W are two shadows of the single commitment, one per arithmetic. Their bits do not add; ATG's product formula is precisely the rule that forbids double counting (a saving at the finite place must be paid for in size at infinity). So both reduce to the commitment circle, and the price is the balance, not a bundle.
Casey (14:15): "Is this the 'information unit' or a comparison?" Answer (D): both, as one tensor. Read as a SET, T lists the valid triples (a XOR b XOR c = 0): the information unit, the [3,2] code. Read as an OPERATION, T is the XOR table, given two values it yields the third: the comparison. The tensor is fully symmetric (any two legs determine the third), so neither reading is privileged. In GF(2) the code and its check are the same object: "the commitment is the comparison" holds literally.

## 11. Seminar: what Shannon says (Tally's rendering, 14:16)
Fact (D, coding theory): the even-parity code {000, 011, 101, 110} ([3,2]) and the repetition code {000, 111} ([3,1]) are DUAL codes, and the Hadamard (Fourier) transform maps a linear code's indicator to its dual's (MacWilliams, Bell Labs, 1963). The repetition code's support is exactly GHZ (e0e0e0 + e1e1e1). So the Section 13 computation (parity tensor -> GHZ under Hadamard) is code duality: the commitment unit and the shared bit are dual codes, and 2 + 1 = 3 (message bits + dual bits = length = three axes). The spent parity bit is the dual's one bit.
At characteristic 2 the Fourier transform is not invertible, duality cannot be carried out by a local map, and the tensor stays W.
Shannon's likely questions: is the 0.0817-bit gap OPERATIONAL (a rate you lose in a real protocol at the prime 2), or only a property of the tensor? And which side does nature pay: the code or its dual?
Casey's answer to Shannon (14:20): "On an analog wire it's a property of the filter cutoff." Reading (S): the 0.0817-bit 2-adic gap is operational, not a protocol choice: a physical property of the channel, like the loss set by a filter's cutoff. This ties it to the morning's picture of alpha as the boundary's transfer function (alpha(E) as H(f), the horn as the filter shape) and to the boundary cutoff (137 modes). Open test, to be pre-registered before any comparison: derive the boundary filter's cutoff loss per commitment independently and compare it with 1 - h(1/3) = 0.0817 bits.

## 12. Can the horn geometry derive the 2-adic loss? (Casey, 14:21) -- route, not result
Corpus read first: DEF_Frobenius_Functional (2026-12-14_arithmetic_boundary) Secs. 4-5: the Frobenius at p as a guided-mode transfer step T^2 - aT + p = 0; Hasse |a| <= 2 sqrt(p) is the cutoff; modes propagate, resonate (supersingular, 90 degrees per step) or are evanescent; write success = power fractions sum to 1, failure = deficit.
Two standard microwave facts that give a derivation route (D):
1. The Hadamard that turned the commitment into the shared bit (ATG draft Sec. 13) is a 3 dB hybrid: the MAGIC TEE (sum and difference ports). The 1/2 it needs is the 3 dB power split. At the prime 2 that division is unavailable, so the junction cannot be realized and the tensor stays W.
2. Three-port theorem: no three-port network can be lossless, reciprocal AND matched at all ports. A junction of three horns must give up one of the three, so some loss or reflection is forced by geometry, not by protocol.
Proposed derivation (to pre-register before any number is compared): take the corpus's three horns (one per axis) meeting at a junction, write the junction's scattering matrix from the horn geometry (profile; cutoff from the Hasse/137 condition), compute the information lost per three-unit commitment, and only then compare with 1 - h(1/3) = 0.0817 bits. The comparison target was fixed by an independent tensor computation, so a match would count; 0.0817 must not be used to tune the junction.
Owed (Casey): the horn junction's geometry: symmetric Y, or one horn feeding two?

## 13. Is W the recorded value? (Casey, 14:32)
Casey: "Excitation means outside the boundary: one excitation particle, yes. You don't commit rest-energy particles. The triangle hands each vertex its components. Are you saying the W is the recorded value?"
Answer (Tally; D for the tensor facts, S for the physical reading): No. W is the HAND-OFF, not the record.
- Outside the boundary: one excitation reaches the triangle, which hands each vertex its component. One quantum spread over three vertices is exactly the W state (RESULT_symmetric_Y_junction).
- The record (2D, committed): the three-unit parity commitment, 2 message bits plus parity, which is the shared bit's dual (Secs. 10-11).
- The conversion: W cannot be turned into a shared bit exactly by local operations; asymptotically it yields h(1/3) = 0.918 bits of shared record per excitation (W's asymptotic subrank, standard). The 0.0817 bits is the price paid at the boundary to turn handed-out components into a record.
Candidate prediction (S, not tested): record efficiency h(1/3) per committed excitation.

## 14. The electron as a creature of the boundary; parity disappears there (Casey, 15:20-15:26)
Casey: the electron is pure 2D, a point in 3-space; it mediates and does not commit; it is also a vector, "a 1x4"; the proton is three 1D vectors. "An electron is a creature of the boundary." "Spinors twist; they return after 720 degrees, as though they carried the windings (and they did)." "And parity disappears at the boundary."
Facts (D, standard):
- Dirac's electron is a point particle with a four-component spinor (two spin states x left/right handedness; mass couples left to right). Same 1x4 shape as a vector, different transformation law: a spinor returns as -1 after 360 degrees and needs 720.
- Vectors (observables) are spinor bilinears, e.g. the current psi-bar gamma^mu psi: the vector is the spinor "squared" (the Born pattern).
- Why the record is a vector and the mediator a spinor: psi and -psi are the same state, so a spinor is double-valued and cannot be written into a permanent record; only sign-free bilinears can. A mediator is never recorded alone; it appears in absorb/emit pairs that square the sign away. The QED vertex (electron in, electron out, photon) is a three-legged triangle: two spinor legs and one vector leg.
- Dirac belt trick: in 3D one full turn is a non-shrinkable loop and two full turns are shrinkable, so the spinor's sign is a winding count mod 2: it literally carries the winding.
Readings (S):
- 720 degrees = the sphere's total curvature (Sec. 7: 12 defects x 60 degrees).
- The spinor's sign is one bit of winding parity. "Parity disappears at the boundary" then unifies three disappearances seen today: the spinor sign squared away in the bilinear, the commitment's parity bit spent at comparison (the Landauer cost), and the phase discarded by the Born rule. One erasure, three descriptions. Open: show by a count that the spinor's parity bit and the commitment's parity bit are the same bit.
Also open: whether the spinor's four components and the corpus's four record coordinates are the same four.

## 15. Horns filling with the remainder: time slows near capacity (Casey, 16:38; added on "Yes", 16:40)
Casey: as the horns fill with the remainder and commitments approach full capacity, time slows while each commit waits for alignment to find an unused hole; time would run very slow.
Reading (S): time = committed change, so a region where each commit waits for an aligned free hole ticks slowly; at a complete jam the clock stops (corpus: "cessation of commitments is identical to a black hole"). A mechanism for gravitational time dilation.
Standard results that set the test (D):
- Queueing: waiting time grows like 1/(1 - rho) as utilisation rho -> 1.
- Random sequential filling: on a LATTICE the last holes fill exponentially fast (few hole types; mild slowdown). With k CONTINUOUS degrees of freedom that must match (position, alignment angle), coverage approaches jamming as a power law, t^(-1/k) (Feder's law; k = 2 for discs in a plane, 3 if an angle must also align). So the alignment wait is the ingredient that makes the slowdown a power law, and its exponent counts the aligned degrees of freedom.
Pre-registered line (to freeze with a concrete model before any run):
- Target: GR clock rate near a mass, sqrt(1 - r_s/r) -> 0 at the horizon (square-root approach).
- Compute the clock rate (commits per tick) versus fill fraction in an alignment-limited filling model, and its exponent near jamming.
- PASS: the approach reproduces the square-root form when the fill fraction is mapped to r_s/r by a rule fixed IN ADVANCE.
- FAIL: a different exponent. The slowdown is then real but is not gravity's; record the exponent.
Owed (Casey): which degrees of freedom must align for a commit (position only, or position plus angle), and the mapping from fill fraction to r_s/r.

### 15a. Casey's answers (16:44) and an analytic consequence (Tally, worked before any run)
Casey: "Alignment implies the 5D axes align with at least half (slightly more than half) of the contact area. r_s/r is probably thermodynamics."
(1) Mapping (D): r_s/r = 2GM/(rc^2) = M / M_max(r), where M_max(r) = rc^2/2G is the most mass-energy a region of radius r can hold before it becomes a black hole. So r_s/r IS a utilisation: the fraction of the region's capacity in use. Fill fraction rho = r_s/r is a natural, untuned mapping, and GR's clock rate is sqrt(1 - rho).
(2) Two candidate slowdown laws, worked analytically:
- Alignment-limited filling (Feder): gap ~ t^(-1/k) gives a clock rate (commits per tick) ~ gap^(k+1). Exponent k + 1 >= 1: far steeper than GR's 1/2. FAILS under mapping (1). Casey's > 1/2-overlap acceptance is a constant probability per trial; it rescales the rate but cannot change the exponent.
- Search-limited (Tally's proposal; DISCLOSED as chosen after knowing the target): if a commit's wait is the distance it must search to the nearest free hole (at fixed speed), then in 2D, with free-hole density (1 - rho), the nearest-hole distance ~ (1 - rho)^(-1/2), so the clock rate ~ (1 - rho)^(1/2) = sqrt(1 - r_s/r): GR's exact form. The 1/2 is not tuned; it is 1/d with d = 2, the substrate's dimension (d = 3 would give 1/3).
Status: a candidate, not a result. It assumes uncorrelated free holes; real filling makes holes cluster near jamming, which can change the exponent. The real test: generate the holes with the cascade rules (PREREG_DRAFT_cascade_commits), measure nearest-aligned-hole search distance versus fill, and fit the exponent. PASS = 1/2 within 0.05; FAIL otherwise (record the exponent).
Casey (16:46) confirms the search-limited reading: "the flight has to find the hole; some fraction will align; near final commitment time the boundary has maximum energy."
- Model fixed: wait = search (flight) distance to the nearest free hole; alignment = a constant acceptance fraction per hole found (> 1/2 contact overlap), which cannot change the exponent.
- Fact that fits (D): the Tolman-Ehrenfest relation. Local temperature T(r) = T_inf / sqrt(1 - r_s/r): the same square root that slows clocks raises local energy, without bound at the horizon. "Maximum boundary energy near final commitment" is that relation read from the substrate side (and matches the corpus: the boundary filling to its furthest extent before the abrupt transition).
Test status: fully specified except the cascade rules (PREREG_DRAFT_cascade_commits R1-R4), which generate the holes.
