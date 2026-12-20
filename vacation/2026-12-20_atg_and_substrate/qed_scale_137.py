"""At what momentum does one-loop QED (electron loop) give 1/alpha = 137 exactly?
Frozen before running (Tally, 2026-12-20 14:35): candidates Q = m_e and Q = 2 m_e, window +/-5%.
Spacelike q^2 = -Q^2: Delta_alpha(Q) = (alpha/pi) * Int_0^1 2x(1-x) ln(1 + x(1-x) Q^2/m^2) dx."""
import mpmath as mp
mp.mp.dps = 30
a0 = 1/mp.mpf('137.035999084')
def dalpha(t):  # t = Q/m_e
    return a0/mp.pi * mp.quad(lambda x: 2*x*(1-x)*mp.log(1 + x*(1-x)*t**2), [0, 1])
need = 1 - mp.mpf(137)*a0          # 1/alpha(Q) = (1/a0)(1 - dalpha) = 137
t = mp.findroot(lambda t: dalpha(t) - need, 2)
print("required Delta_alpha =", mp.nstr(need, 8))
print("Q/m_e where 1/alpha = 137 :", mp.nstr(t, 8), " (Q =", mp.nstr(t*mp.mpf('0.51099895'), 6), "MeV)")
for name, c in (("m_e", 1), ("2 m_e", 2)):
    print(f"candidate {name}: ratio {mp.nstr(t/c, 6)} ->", "PASS" if abs(t/c - 1) <= 0.05 else "FAIL")
print("1/alpha at Q = m_e  :", mp.nstr((1/a0)*(1 - dalpha(1)), 10))
print("1/alpha at Q = 2m_e :", mp.nstr((1/a0)*(1 - dalpha(2)), 10))
