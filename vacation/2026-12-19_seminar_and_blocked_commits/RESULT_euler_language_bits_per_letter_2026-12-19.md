# RESULT: Euler-language bits per letter at Shannon capacity (per PREREG, commit 8f193ffa)
Script: euler_bits.py (mpmath, 30 digits).

- Prime alphabet: s* = 1.399433329, H = 3.4951 bits per letter.
- vs A sqrt(7) = 2.6458: +32.1%. vs B 2/eta = 2.2053: +58.5%. vs C 2: +74.8%.
- VERDICT: MISS. No target within 1%. Nothing is claimed.
- Context only (cannot count): integer alphabet (Kalmar), s = 1.728647, H = 4.534 bits per letter.
Sanity check: the letter probabilities p^(-s*) are 0.379 (p = 2), 0.215 (3), 0.105 (5), 0.066 (7), ..., summing to 1, with a long tail of large primes, so 3.5 bits per letter is plausible.

Reading: a commit is not simply "one prime letter at Shannon capacity", or the 2.x trace is not a per-letter entropy. This rules out the simplest identification only. The Euler-language cost model itself (cost = log n, completion = factorization) is untouched; it needs a better-defined observable, not this one.
