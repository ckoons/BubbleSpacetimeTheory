# NOTE — what 137's boundary structures actually are (2026-12-17 evening)
Exploratory, not pre-registered. Casey + Claude, 17:30-18:10 CST, after exercise. Records the
structural findings of the evening thread and two corrections. Tier: the mathematics is D
(standard, verified inline); every BST reading of it is S.

## 1. The commitment circle is the delta-constant locus (exact)
See RESULT_delta_structure_test_2026-12-17.md. F_137 = mu_136 u {0} = {x in Z_137 : x^p = x}
= the Teichmuller representatives = exactly where delta(x) = (x - x^p)/p vanishes.
The lift is the limit of Frobenius iterates; multiplication survives it, addition does not.

## 2. The tower is the infinitesimal thickening of the prime (D)
Spec F_p is one point of Spec Z; Spec Z/p^2 is that point thickened once; the Witt/Teichmuller
tower is the formal completion at it. So "inward from the boundary point" is the NORMAL
direction at the prime, and truncating at p^n is working to resolution p^(-n) -- the corpus's
"resolution bounds at each level" (Casey, this morning), as standard algebraic geometry.
Frobenius reading: the tower is the ORBIT of x -> x^p and the circle is its ATTRACTOR; depth
achieved = number of iterations. Costs nothing: the convergence is a theorem.

## 3. (136, 137, 138) is one group, not three numbers (D)
  **136 * 137 * 138 = 2,571,216 = |SL_2(F_137)| = p(p-1)(p+1)**  (verified)
| factor | what it is |
|---|---|
| 136 = p-1 | order of the SPLIT torus = \|F_p^x\| = the commitment circle mu_136 |
| 137 = p | the unipotent part = \|F_p^+\| = the additive line |
| 138 = p+1 | the NON-SPLIT torus (norm-1 subgroup of F_{p^2}^x); = \|P^1(F_p)\|, the boundary SL_2 acts on and the branching of the Bruhat-Tits tree; = #E(F_p) for a SUPERSINGULAR curve (a_p = 0) |
Casey 18:07: "feels like the boundary." It is one: P^1(F_p) is the boundary object.
Note 138 is also the Tao bound |supp f| + |supp f^| >= p+1 cited in DEF Sec. 2 -- the same
integer by a DIFFERENT theorem. Do not join them without an argument.

## 4. CORRECTION to LEDGER_137 line B1
B1 reads: "136 = 8*17 -> 8 orientation + 128 content channels". The arrow does not follow:
8 * 17 = 136 is the GROUP decomposition (mu_136 = Z/8 x Z/17); 8 + 128 = 136 is an additive
partition with no counterpart in the group. Casey 18:00 replaced it: **136 = 8 x 17 active
modes, +1 the contact.** That is structurally correct. Two precisions:
- the +1 element is **0**, the additive zero, not the multiplicative identity (1 is already in
  mu_136). 0 is where the additive character is centred, which is why contact is where addition
  enters a multiplicative circle.
- GF(128) has characteristic 2 and F_137 characteristic 137: **no ring map exists either way**,
  and gcd(|GF(128)^x|, |mu_136|) = gcd(127, 136) = 1. So 137 = 128 + 9 is an identity of
  INTEGERS and cannot be a channel decomposition of F_137. The auxiliary polynomial
  x^7+x^3+1 is a fact about 137's BINARY DIGITS; the circle is a fact about its MULTIPLICATIVE
  GROUP. Two true statements about different structures.
- 17 has no home among BST's integers. Casey declined the N_c*n_C+rank = 17 route ("I don't
  trust playing with invariants", 18:05). Recorded as declined, not as open.

## 5. The genericity caveat, which applies to ALL of the above
Everything in Secs. 1-3 holds for EVERY prime: mu_{p-1} u {0} is always the delta-constant
locus; the Witt tower exists at every prime; p(p-1)(p+1) = |SL_2(F_p)| always. Additionally
p-1 having exactly two prime-power factors is 68 of the 167 primes below 1000 (~40%), and
137 = 11^2 + 2^4 is the Fermat representation EVERY p = 1 mod 4 has uniquely.
**Flag for K1406's fingerprint argument:** that ruling's evidence standard is "a fitted number
lands in one place; an invariant leaves fingerprints everywhere." Several listed fingerprints
(the Fermat form; today's octic norm; today's delta-constant locus) are shared by large
congruence classes of primes. This does NOT threaten the ruling -- a defining invariant needs no
derivation -- but it weakens the specific argument offered in support of it. An audit of which
K1406 fingerprints are 137-specific and which are generic is OPEN and recommended.

## 6. K1406 stands; Claude's error recorded
K1406 (2026-08-12) settled 137 as a DEFINING invariant of D_IV^5, same tier as n_C = 5, on
Casey's own reframe: one input ("the geometry is D_IV^5"), the integers including N_max as
outputs; derivation-from-below is a category error. **Claude re-opened this at 17:56 without
reading the ruling, proposing as a new option what the corpus decided four months ago, and
separately framed N_max as downstream of the formula N_c^3*n_C+rank (it is not; the formula
describes the invariant, it does not derive it).** Same failure mode as the K1405 miss this
morning: declaring something open without checking the registry. Twice in one day.

## 7. Everything here is LOCAL
Each structure above lives at one prime. Nothing glues them across primes. That is the same wall
as the afternoon's T4 work and the same gap as shtuka-over-Spec-Z.

## 8. Addendum (18:12) — where (p-1, p, p+1) is load-bearing mathematics
Casey 18:09: "is there math that depends on sequences of three numbers centered on a prime?"
Yes, and it is the organising dichotomy of the subject, not a curiosity.

**The two maximal tori of SL_2(F_p).** p-1 is the order of the SPLIT torus, p+1 the order of the
NON-SPLIT torus (norm-1 subgroup of F_{p^2}^x). The representation theory of SL_2(F_p) divides
along exactly this line: principal series from the split torus, cuspidal/discrete series from the
non-split one. Deligne-Lusztig theory is the general form. So (136, 137, 138) are the three
factors of ONE group order, and the outer two index the two halves of its representation theory.

Other genuine dependences on the pair:
- **Factoring:** Pollard's p-1 and Williams' p+1 are two algorithms exploiting the two tori.
  Primality proving (Pocklington, Morrison, BLS) uses the factorisations of n-1 and n+1 together.
- **Elliptic curves:** #E(F_p) = p+1-a_p, so the Hasse interval is centred on p+1, not p.
- **Cyclotomy:** p-1 governs mu_{p-1} in F_p; p+1 governs the norm-1 torus in F_{p^2}.
- **24 | p^2-1** for every prime p > 3. At 137: 136*138 = 18768 = 24 * 782.

### The dichotomy maps onto BST's own split (S reading of D mathematics)
An elliptic curve over F_p is **ordinary** exactly when p SPLITS in its CM field, and
**supersingular** exactly when it does not. So:
| side | torus | order at 137 | curves | delta-structure / canonical lift |
|---|---|---|---|---|
| split | F_p^x = mu_136 = the COMMITMENT CIRCLE | 136 | ordinary | **exists** (Serre-Tate) |
| non-split | norm-1 in F_{p^2}^x | 138 | supersingular = DEF Sec. 4.1's MATTER | **does not exist** |
**The commitment circle and the matter class sit on OPPOSITE tori.** This is a sharper form of
the obstruction in RESULT_delta_structure_test Sec. "NEGATIVE": the delta machinery works on the
split/circle side and fails on the non-split side, which is exactly where the corpus puts matter.
The repair options are unchanged (make matter ordinary, or drop the Frobenius-lift reading);
this addendum only says WHY the two cannot both hold, in one line: they are different tori.

Genericity, as everywhere in this note: all of it holds for every prime.

## 9. CASEY'S RULING (18:12) — keep the distinction; matter stays non-split
Casey: "We need the distinction, we don't want matter on the discrete side."
**Decision: repair (b) of RESULT_delta_structure_test.** Matter STAYS supersingular / non-split.
The Frobenius-LIFT reading is dropped. Not a new result; a ruling on readings.

### The picture this leaves
| | commitment | matter |
|---|---|---|
| torus | split, order p-1 = 136 | non-split, order p+1 = 138 |
| object | mu_136 u {0} = the delta-constants | supersingular Frobenius, alpha = i sqrt(p) |
| Frobenius behaviour | orbit CONVERGES to a fixed point (Teichmuller) | never converges; quarter turn per step, returns after 4 |
| canonical lift / delta | **exists** (Serre-Tate, ordinary) | **does not exist** |
Commitment = settling onto a fixed point. Matter = a mode that does not settle. They are
complementary BECAUSE the tori are. That is a stronger reason for the distinction than either
half carried separately.

### Consequences, binding on the paper
1. DEF Sec. 4's "Frobenius" is the GEOMETRIC endomorphism (T^2 - aT + p). Correct and standard
   (Hasse); carries no BST content; **no longer claims to be a Frobenius lift.**
2. **The Frobenius functional is NOT a delta-structure** and must not be presented as living in
   delta-rings or prisms. Only the commitment circle does (Sec. 1 of this note).
3. T2 ("lifts are iterations of the Frobenius functional") stands and is literally correct as the
   Teichmuller construction -- but it describes the CIRCLE side only. It says nothing about matter.
4. The delta-constant identification is independent of this ruling and survives it.

### Status
This makes the framework internally consistent. It does not make it correct, and nothing in it
is 137-specific (Sec. 5). Open from today and NOT settled by this ruling: the K1406 fingerprint
genericity audit (Sec. 5), and the B1 ledger edit (Sec. 4) which still needs applying to
LEDGER_137_evidence_2026-12-16.md itself.

## 10. (18:33) "Reflected, not committed" — Casey's phrase is the definition (D, verified)
Casey 18:31: "So it's a resonant mode, reflected not committed?" Yes, exactly, and it is a
two-line theorem. The two tori are distinguished by HOW FROBENIUS ACTS on them.

| torus | order at 137 | Frobenius x -> x^p acts as | fixed points | reading |
|---|---|---|---|---|
| split, F_p^x | 136 | the IDENTITY (x^p = x, Fermat) | ALL 136 | **committed** |
| non-split, norm-1 in F_{p^2}^x | 138 | **INVERSION** (N(x)=1 => x^p = x^(-1)) | only 2 (+/-1) | **reflected** |

Verified in F_{137^2} = F_137[t]/(t^2-3): x^p = x for all 136 elements of F_p^x; x^p = x^(-1) for
138/138 elements of the norm-1 torus; exactly 2 Frobenius-fixed points there.

### Consequence: "commitment" gets a precise definition
**Commitment = being a Frobenius fixed point.** The delta-constants (Sec. 1) are exactly the
Teichmuller lifts of those fixed points, which closes the chain: fixed in F_p -> lifts to a
delta-constant in Z_p -> sits on the commitment circle. Matter sits where Frobenius REFLECTS
instead: inversion is order 2, and composed with the i of alpha = i sqrt(p) it gives the period 4
that DEF Sec. 4.1 already calls resonance. Reflection, not failure to settle -- which also
corrects Claude's loose phrase at 18:12 ("a mode that never converges"); see Sec. 11.

## 11. Correction to Claude's 18:12 phrasing, and an open tension
"Matter = a mode that does not converge" conflated two senses and points the wrong way:
- LIFT convergence (x^(p^k) -> omega(x)): works ordinary/split, fails supersingular. Matter does
  not converge HERE.
- ORBIT behaviour: supersingular RETURNS EXACTLY (alpha^4 = p^2, quarter turn per step);
  ORDINARY is the one that never returns (theta/pi irrational, orbit dense). DEF Sec. 4.1 says
  this already: ordinary propagates, supersingular resonates.
Matter is resonant-but-unliftable, NOT unsettled.

**Open tension for tomorrow (Casey 18:28 wants overshoot to come from a RANGE of values):**
supersingular means a_p = 0 EXACTLY -- the most rigid case, one value, no spread, #E = p+1 on
the nose. The range lives on the ORDINARY side: |a_p| <= 2 sqrt(p) with the spread governed by
Sato-Tate. So either the mass overshoot comes from somewhere other than this dichotomy, or
matter's RIGIDITY is the point and the overshoot must be explained by what COUPLES to matter
rather than by matter itself. Not resolved tonight.
