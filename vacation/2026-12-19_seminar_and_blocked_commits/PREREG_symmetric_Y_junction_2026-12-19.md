# PREREG: the symmetric three-horn (Y, 120-degree) junction (2026-12-19 14:28, before computing)
Casey (14:26): "Try symmetric. Then one to two; it's very small scale, and I'm seeing the 120-degree junction."

## Model (fixed now)
Three identical horns meet at a junction with full permutation symmetry. Scattering matrix S = a I + b (J - I) (J = all-ones), required: LOSSLESS (S unitary) and RECIPROCAL (S symmetric). One excitation enters port 1; the output is sum_k S_k1 |port k>.

## Questions, answered by computation
1. The feasible set of (a, b); the minimum possible reflection |a|. (Three-port theorem predicts it cannot be 0.)
2. Whether an equal three-way split (|a| = |b| = 1/sqrt(3)) is feasible, and what eigenphase difference it requires.
3. The tensor class of the output: if all three amplitudes are nonzero, test whether local diagonal rescalings map it EXACTLY onto the W tensor.

## Rule
The derivation chain counts only if each link is computed or standard: lossless + reciprocal + symmetric -> reflection forced nonzero -> all three ports excited -> W class -> shared-bit content h(1/3) (standard value for W) -> loss 1 - h(1/3) relative to the shared bit. Any link that fails ends the chain, and the failure is reported. The number 0.0817 is not an input anywhere.
