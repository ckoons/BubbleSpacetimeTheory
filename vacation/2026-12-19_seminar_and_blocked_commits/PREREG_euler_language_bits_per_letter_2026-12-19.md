# PREREG: bits per letter of Euler's language at Shannon capacity (2026-12-19, before computing)
Tally with Casey ("next step please", 12:29). Zero free parameters.

## Setup
Alphabet: the primes (Casey: primes are the letters, integers the sentences). Letter p costs log p.
Shannon (1948, noiseless channel with symbol costs): at capacity, letter p is used with probability p^(-s*), where s* solves sum_p p^(-s*) = 1. Computed earlier today: s* = 1.39943 (fixed by channel theory, not by BST).
Quantity: entropy per letter at capacity, H = sum_p p^(-s*) * (s* ln p) nats, reported in bits.

## Targets (written this morning in NOTE Section 1, before this idea)
- A: sqrt(7) = 2.6458 bits (shell-gap trace)
- B: 2/eta = 2.2053 bits (packing-gap trace)
- C: 2 bits (clean commit, no trace)

## Rule
- HIT if H is within 1% of exactly one target. Report which.
- MISS otherwise; report H and the nearest target's percent difference. Nothing is claimed on a miss.
- Primary variant only: the prime alphabet. A secondary variant (all integers >= 2 as letters, Kalmar, zeta(s) = 2 at s = 1.72865) is reported for context and CANNOT count as a hit.
- Multiple comparisons: three targets at 1% each; the chance of a random value in [1.5, 3.5] landing within 1% of one of them is about 7%. A hit is therefore weak evidence by itself and needs an independent second appearance.
