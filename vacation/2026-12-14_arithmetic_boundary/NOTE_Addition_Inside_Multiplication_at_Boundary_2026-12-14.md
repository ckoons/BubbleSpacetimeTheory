# Addition inside, multiplication at the boundary — where incompleteness lives
*Casey + Claude, 2026-12-14. Tier: S (structural picture). Speculative; for Keeper.*

## 0. Casey's framing
> "Basic additive operations can be constructed to show the barriers of every more compressed method. Some are just arithmetic in other clothes, some hide complexities."
> "People like me (non-specialists) let each specialty give its evidence and draw conclusions from the whole. If someone shows our reality is based on a manifold with such clean breaks in mathematics, the conclusion will point at: OK, now prove this is always true."

Arithmetic makes two statements about all other methods:
- it GOVERNS every shadow (Langlands; Q⁵/ℤ with Z = ∏ζ(s−i));
- it LIMITS every method (Gödel).
Casey: both.

## 1. The evidence each specialty gives (standard results, not BST)
| specialty | result | reading |
|---|---|---|
| Logic | Presburger (1929): arithmetic with ADDITION only is complete and decidable | inside: everything settleable |
| Logic | Skolem: MULTIPLICATION only is also decidable | neither operation alone is the problem |
| Logic | Gödel (1931), Church/Tarski: + and × TOGETHER give incompleteness and undecidability | the seam is where undecidability lives |
| Complexity | Fischer–Rabin (1974): deciding Presburger needs 2^(2^(cn)) time in the worst case | completeness has a cost; compressed methods pay it or hide it (e.g. a 17M-line proof) |
| Complexity | ETH (conjecture): 3-SAT needs 2^(Ω(n)); planar TSP runs in 2^(O(√n)) because geometry leaks structure | the hard core is pure combinatorics |
| Number theory | RH is a statement about the interaction of additive counting and multiplicative structure (primes); ζ is the bridge | RH sits ON the seam |
| Analysis/physics | Navier–Stokes is a continuum idealisation; real fluids are finite below molecular scale | infinities as model failure; finite versions ask the physical question |
| Arithmetic geometry | BSD proved for analytic rank 0 and 1 (Gross–Zagier, Kolyvagin); no method for rank ≥ 2 | a bridge waiting for a method |

## 2. The BST reading (Casey 2026-12-13, answer 3 to SPEC v1)
- Inside the 2D substrate the record coordinates obey ADDITION (heights and logs add).
- MULTIPLICATION begins at the boundary (masses multiply; the projection √m = 1/z turns heights into products).
- Put side by side with Sec. 1:
  - **inside** = an additive, finite world: complete and decidable in principle (Presburger), at a possibly very high cost (Fischer–Rabin);
  - **boundary** = where + meets ×: the only place incompleteness can enter (Gödel);
  - **RH** lives on that seam, which may be why it needed 17M lines rather than a short additive argument.
- Conclusion (Casey): if reality is a manifold with clean mathematical breaks, the whole points at one target: prove that the break is always where it is.

## 3. Existing corpus links (READ before extending)
- notes/BST_T1778_Godel_Trichotomy.md: Casey's Gödel Trichotomy (proof extensions are witness-encoding, clause-compressing or source-free) → P ≠ NP (corpus tier D, "PROVED"). Same theme: compressed methods cannot create information. This note's Fischer–Rabin row is the additive-world analogue.
- notes/BST_AC_Dimensional_Onset_Conjecture.md: "Reverse Gödel … why P ≠ NP is geometry".
- AC(0) method (CLAUDE.md): "reduce everything to counting at bounded depth". Presburger arithmetic is exactly the logic of counting by addition.

## 4. Checkable questions (none run)
1. Is every quantity BST computes INSIDE the substrate (commitment counts, windings, heights) expressible in Presburger arithmetic (addition, order, congruences mod n, but no products of variables)? If yes, the substrate is provably decidable.
   - Note: congruences mod 3 and mod 6 (the Z6 lock) ARE Presburger-expressible.
2. Where exactly does multiplication first appear in BST? Candidates: the Q⁵ point count 1 + p + … + p⁵ (polynomial in p); the mass projection; the ladder m_e = 6π⁵α¹²m_Pl. Is it only at the boundary?
3. Does BST's RH material (the corpus Riemann paper) already locate RH at the +/× seam? If not, that is a framing change for outreach: "why", not "proof" (see 2026-12-14 chat; RH formally proved in Lean by Alpöge + Claude, 2026-11-20).
