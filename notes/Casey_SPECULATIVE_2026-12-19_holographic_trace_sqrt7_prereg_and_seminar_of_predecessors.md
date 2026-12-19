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
