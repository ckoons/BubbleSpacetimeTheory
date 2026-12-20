# RESULT: information loss in the 136-dimensional affine channel basis (per PREREG_affine_136_channel_loss_2026-12-20)
Run 2026-12-20 ~08:40 CST, after Casey's go (08:38). Code: affine_136_channel_loss.py (mpmath, 30 digits). Output: affine_136_channel_loss_output.txt.

## Checks (all pass)
- 136 Gauss sums computed from the definition, primitive root 3.
- |g_0| = 1; |g_j| = sqrt(137) for all 135 nontrivial channels (max error 3.5e-28).
- Parseval: sum of weights = 1 exactly.

## Numbers
- H(w) = 7.077277 bits (log2 136 = 7.087463).
- R1, per commit: D = 0.010185 bits. Ratio to target 0.1247.
- R2, per three-commit unit: 3D = 0.030556 bits. Ratio to target 0.3740.
- Target 1 - h(1/3) = 0.081704 bits.

## Verdict: FAIL (both readings outside the 1% window). Not rescued; nothing else tried.

## Reading (S)
D (0.0102) lands close to the idle-contact loss log2(137/136) = 0.0106 from the disclosed result. Both are of order 1/136 per commit: they measure the same thing, the cost of the one contact channel among 136, by two routes. So mode counting, simple or through the affine representation, gives a deficit about 8x too small per commit to be the 2-adic W deficit. This is consistent with Casey's expectation (08:37) that the 0.0817 lives in the Frobenius functional horn loss, not in the mode count.

## Next
A horn-loss test needs Casey's definition of which leg of the projection triangle loses what, frozen before any computation.
