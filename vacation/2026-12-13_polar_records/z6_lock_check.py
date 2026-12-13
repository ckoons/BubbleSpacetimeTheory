"""Z6 check (pre-registered 2026-12-13 15:25). Casey's polar/winding records.
R1 colour line winding -1/3 (antiline +1/3) mod 1; R2 left-handed (doublet) record carries a half-turn (Shilov Z2 sign);
R3 hypercharge Y mod 1 = total winding = -t/3 - (1/2 if doublet), t = colour triality (+1 quark line, -1 antiline).
Checks: (A) every SM field obeys R3 with its measured Y (Q = T3 + Y); (B) every colour-singlet composite (up to 6
constituents) has integer electric charge, and every non-singlet has a fractional one; (C) counterfactuals R3 forbids."""
from fractions import Fraction as F
import itertools, json
# (name, triality t, doublet?, Y) with Q = T3 + Y
SM = [('Q_L', 1, True, F(1, 6)), ('u_R', 1, False, F(2, 3)), ('d_R', 1, False, F(-1, 3)),
      ('L_L', 0, True, F(-1, 2)), ('e_R', 0, False, F(-1)), ('H', 0, True, F(1, 2)),
      ('gluon', 0, False, F(0)), ('W', 0, False, F(0)), ('B', 0, False, F(0))]
def predicted_Y_mod1(t, dbl): return (F(-t, 3) - (F(1, 2) if dbl else 0)) % 1
A = [dict(field=n, Y=str(Y), Y_mod1=str(Y % 1), predicted=str(predicted_Y_mod1(t, d)), ok=(Y % 1) == predicted_Y_mod1(t, d)) for n, t, d, Y in SM]
# (B) composites: charge states of the fermions (with antiparticles)
states = []
for n, t, d, Y in SM[:5]:
    for T3 in ([F(1, 2), F(-1, 2)] if d else [F(0)]):
        states.append((n, t, T3 + Y)); states.append(('anti-' + n, -t, -(T3 + Y)))
bad = 0; checked = 0
for k in range(1, 7):
    for combo in itertools.combinations_with_replacement(range(len(states)), k):
        t = sum(states[i][1] for i in combo) % 3; Q = sum(states[i][2] for i in combo)
        checked += 1
        if (t == 0) != (Q.denominator == 1): bad += 1
# (C) counterfactuals
C = [dict(case='free quark with integer charge (t=1, Q=1, singlet)', allowed=(F(1) % 1 == predicted_Y_mod1(1, False))),
     dict(case='colour-singlet with charge 1/3 (t=0)', allowed=(F(1, 3) % 1 == predicted_Y_mod1(0, False))),
     dict(case='leptoquark Q=4/3 (t=1, singlet)', allowed=(F(4, 3) % 1 == predicted_Y_mod1(1, False))),
     dict(case='leptoquark Q=-1/3 (t=1, singlet)', allowed=(F(-1, 3) % 1 == predicted_Y_mod1(1, False)))]
print(json.dumps(dict(A_all_fields_ok=all(a['ok'] for a in A), A=A, B=dict(composites_checked=checked, violations=bad), C=C), indent=1))
