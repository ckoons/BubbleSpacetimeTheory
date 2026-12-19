# RESULT: Euler-language bits per letter at Shannon capacity (per PREREG, commit 8f193ffa)
Script: euler_bits.py (mpmath, 30 digits).

- Prime alphabet: s* = 1.399433329, H = 3.4951 bits per letter.
- vs A sqrt(7) = 2.6458: +32.1%. vs B 2/eta = 2.2053: +58.5%. vs C 2: +74.8%.
- VERDICT: MISS. No target within 1%. Nothing is claimed.
- Context only (cannot count): integer alphabet (Kalmar), s = 1.728647, H = 4.534 bits per letter.
Sanity check: the letter probabilities p^(-s*) are 0.379 (p = 2), 0.215 (3), 0.105 (5), 0.066 (7), ..., summing to 1, with a long tail of large primes, so 3.5 bits per letter is plausible.

Reading: a commit is not simply "one prime letter at Shannon capacity", or the 2.x trace is not a per-letter entropy. This rules out the simplest identification only. The Euler-language cost model itself (cost = log n, completion = factorization) is untouched; it needs a better-defined observable, not this one.

## Casey (12:33) after the miss
"The miss is informative. I think the commitment is the smallest change comparison you can make." (Also: "trading spatial freedom for cooling.")
Two candidate smallest changes in Euler's language, matching ATG's two error types:
- Additive: n -> n+1. The size changes minimally (log(n+1) - log n ~ 1/n), but n and n+1 are always coprime: they share no prime letters, so the whole factorization is rewritten. The smallest additive step forces a total multiplicative change.
- Multiplicative: n -> p*n (one letter appended). The factorization changes minimally (one letter); the size jumps by log p >= log 2 = 1 bit.
Reading (S): a commitment as the smallest comparison pairs one minimal change with the forced maximal change on the other side, the addition/multiplication tension (Casey, Dec 17) at its smallest scale. Choice owed by Casey: which step is the commitment.

## Casey (12:52): the boundary does both
"Our boundary does both: external boundary to internal boundary (multiplication), and internal boundary to commitment circle (addition)."
Reading: a commitment traverses the projection triangle in two legs: outer -> inner is the multiplicative step (x p; matches the inner vertex q = n), and inner -> commitment circle is the additive step (+1; matches the interior vertex q = 1, F1, counting). So a commitment IS the comparison: one x p and one +1. Two legs = AC depth 2. Speculative (S): if each leg costs at least one bit (x p costs >= log 2; +1 rewrites the letters), a clean commit costs 2 bits, the "2" in 2.x.
Curiosity, not evidence: "x p then +1" with p = 3 is the odd step of the Collatz map (3n + 1).

## Casey (12:55-12:57): location and value; the conformal guess
"Our triangle directs the commitment 'location' and the comparison 'value'." Then: "It looks like the property of the 4D conformal to 3D, but I could be wrong since we suspect the same triangle."
Supporting structure (standard facts; the reading is S):
- The conformal group contains both legs: translations (additive, +b) and dilations (multiplicative, x a). Together they form the affine "ax + b" group, the smallest group that combines the two. "x p then +1" is an element of it (Collatz's 3n + 1 included).
- Conformal maps preserve angles and rescale lengths. So under a conformal projection, angle/position data ("location") passes exactly, while magnitude ("value") arrives as a separate conformal factor. This matches the 2026-12-13 corpus line: angles are geometry and do not run; lengths are energy and do.
Candidate: location = the conformally invariant part (exact), value = the conformal factor (runs).
