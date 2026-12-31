# NOTE: the thermodynamic (state-counting) part of neutron decay
(2026-12-31 19:5x by the clock, Tally. Output: state_count_neutron_decay_output.txt.
Groundwork: textbook counting reproduced, nothing frozen, no new claim. Inputs: the
neutron-proton mass difference 1.29333 MeV, the electron mass, the axial strength
1.2754, and the universal constant 3072.08 s of the no-axis decays (looked up 13:00).)

## Casey 19:49 (verbatim)
"Ok, we can look at thermodynamics. Also perhaps the lattice isn't 'regular' simply
using the two strong & weak bonds."

## What the count gives (the "one sum" left open at 14:51)
- Number of final states (electron and neutrino momenta that fit the energy), in
  electron-mass units: f = 1.636 bare, 1.692 with the electric pull of the proton on
  the electron. Textbook value with all refinements: 1.6887 (from memory).
- Sharing of the 0.782 MeV: electron 0.301 MeV (38.5%), neutrino 0.481 MeV (61.5%), on
  average. The proton's share is under 0.001 MeV.
- How fast the count grows with the energy available: exponent 3.94 for the neutron;
  it tends to 5 at high energy (checked: 4.61, 4.88, 4.98 at 5, 20, 100 MeV).
  Source of the 5: 3 (electron momentum) + 3 (neutrino momentum) - 1 (energy fixed).
  This 5 is NOT the object's 5; recorded so nobody matches them by accident.
- A temperature in Boltzmann's sense, energy per unit of ln(count): 0.198 MeV, about
  2.3e9 K. It is a property of the decay, not of any surroundings.
- Lifetime = 2 x 3072.08 s / (ln 2 x f x (1 + 3 lam^2)):
  891 s with my simple f; 880.4 s with the textbook f and its 1.4% correction (both
  from memory). Measured: about 878-880 s (seen before; this is a reproduction).
  So: one matrix (14:51), two inputs (lam and the overall strength), one count.

## The ledger so far (energy / information)
| Item | Energy | Information |
|---|---|---|
| Kind change n -> p | 1.293 MeV released | 1 label changed |
| Electron made | 0.511 MeV as mass | charge record, 1 unit |
| Motion shared out | 0.782 MeV: 38.5% electron, 61.5% neutrino | ln f states |
| Route taken | none | 1.9733 bits over the four routes (step O) |
| Handedness | none | carried off by the neutrino |
NOT in the ledger yet: a single entropy figure for the whole decay. That needs a unit
for counting momenta (the cell size), which is the open question N of the QM document.

## The lattice remark
- Agrees with standard physics: a nucleus has no crystal order; it behaves as a liquid
  of roughly constant density. And with W6: two bond strengths in ratio about 0.4.
- Limit of pure counting: with two bond strengths and nothing else, binding is a
  straight-line function of the two numbers. The measured binding curves (that
  curvature is what W6 measured). So a third ingredient is needed: bonds must weaken
  with crowding. Casey already named candidates (12:20 minimum and maximum distances;
  12:59 the electric field limiting a bond's reach). Standard physics uses Pauli here.

## Proposed next check (not started; needs Casey's go)
Rate against counted states across nuclei: for decays of one kind, rate x (count of
states) should be one constant. Known to hold for the no-axis decays (that is the
3072 s). The can-fail version for us: the AXIS decays of mirror pairs, where the bonds
shift the strength (13:00 note). Frozen prediction would be the size of that shift
from the two-bond picture.
