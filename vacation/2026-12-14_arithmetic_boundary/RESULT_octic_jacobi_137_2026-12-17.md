# RESULT — The octic Jacobi sum at 137 and the 9 + 128 decomposition (2026-12-17)
Exploratory (NOT pre-registered): arose from Casey's question "any other point on the circle?"
at 14:57. Tier S. Code: inline, reproduced below. Verified against corpus T3 for the quartic.

## The circle's 2-power tower at p = 137
136 = 2^3 * 17, so the 2-part of mu_136 is cyclic of order 8. The power-of-two character orders
are exactly 1, 2, 4, 8, and the tower TERMINATES at 8 because 2^3 exactly divides 136.

| order | element of that order | Jacobi sum J(chi,chi) | |J|^2 |
|---|---|---|---|
| 1 | 1 | (trivial) | — |
| 2 | 136 = -1 | -1 | 1 |
| 4 | 100 | 11 + 4i | **137** (= 121 + 16) |
| 8 | 127 | -3 + 8z + 8z^3, z = zeta_8 | **137** |

Quartic reproduces the corpus value (T3, PAPER_B Sec. T3): J = 11 + 4i. Residual 3e-15.

## The octic sum
zeta_8 + zeta_8^3 = i sqrt(2), so
  **J_8 = -3 + 8 i sqrt(2)**,  an element of Z[sqrt(-2)],  and
  **|J_8|^2 = 9 + 128 = 137 = N_c^2 + 2^g.**
Residual 1.4e-14. So the decomposition 137 = 2^g + N_c^2 = 128 + 9, previously a bare numerical
identity sitting beside the Clifford one-point extension (RESULT_clifford_one_point_extension),
is the NORM FORM of the octic Jacobi sum at 137 in Z[sqrt(-2)].

## Honest discount (stated before any use is made of this)
Z[sqrt(-2)] has class number 1, so 137 = a^2 + 2 b^2 has an essentially unique solution
(a, b) = (3, 8). Any octic Jacobi sum at 137 had to land there. **This is therefore NOT
independent evidence for the 128 + 9 reading.** What it supplies is a mechanism rather than a
coincidence: the identity now has a canonical arithmetic home, and the octic character exists at
137 precisely because 8 || 136.

## The three 8's
(i) 2-part of mu_136 is cyclic of order 8; (ii) the character order 8; (iii) the coefficient
b = 8 with 2 b^2 = 128. (i) and (ii) are the same fact. Whether the spinor 8 of the Clifford
one-point extension (137 = dim Cl(V)[S] = 128 + 8 + 1) is the same 8 is UNARGUED and should not
be assumed. Note the two decompositions are different: 128 + 8 + 1 (Clifford) vs 128 + 9 (norm).

## Open, concrete
Is the octic sum's Frobenius reading the analogue of T3's quartic one? T3 proves
a_p(E) = 2 Re(pi_J) for the quartic character and E: y^2 = x^3 - x, for every p = 1 mod 4. The
octic analogue would attach to a curve with CM by Z[sqrt(-2)] (e.g. y^2 = x^3 + 4x^2 + 2x, CM by
sqrt(-2)). Not computed. That, not the norm identity, would be the content.

## Reproduction
p=137; g=3; dl = discrete log table base g.
J(order) = sum over a = 2..p-1 of zeta_order^(dl[a] mod order) * zeta_order^(dl[(1-a) mod p] mod order),
skipping a with (1-a) = 0 mod p. Identify coefficients in the basis {z^0..z^{deg-1}}.
NOTE: an earlier run summed a = 2..p-2 and gave wrong values (quartic 12+4i, |J|^2 = 160);
the range must be a = 2..p-1. Recorded so the error is not repeated.
