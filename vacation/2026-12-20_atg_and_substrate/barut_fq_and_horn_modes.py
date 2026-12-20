"""Exploratory (not a pre-registered test). (1) Barut's lepton ladder written as an F_q count;
(2) circular-waveguide cutoffs for a horn of proton radius."""
import mpmath as mp
mp.mp.dps = 20
me, mmu, mtau, mp_ = 0.51099895, 105.6583755, 1776.86, 938.27208816   # MeV (PDG)
hbarc = 197.3269804                                                      # MeV fm
print("(1) Barut: m_N/m_e = 1 + (3/2) q * S_N,  S_N = sum_{n<=N} n^4 = sum |A^4(F_n)| (n=1: F_1, n=2: F_2)")
for q, lab in ((mp.mpf('137.035999084'), "q = 1/alpha"), (mp.mpf(137), "q = 137")):
    for N, S, m in ((1, 1, mmu), (2, 17, mtau), (3, 98, None)):
        r = 1 + mp.mpf(3)/2*q*S
        tail = f"  measured {m/me:.3f}  diff {float((r*me-m)/m*100):+.2f}%" if m else f"  -> {float(r*me/1000):.2f} GeV (4th charged lepton; excluded: LEP limit ~100 GeV)"
        print(f"  {lab:12s} N={N}: ratio {float(r):9.3f}{tail}")
print("\n(2) Horn as a circular waveguide of radius a: cutoff E_c = x * hbar c / a")
modes = (("TE11", mp.besseljzero(1, 1, 1)), ("TM01", mp.besseljzero(0, 1)), ("TE21", mp.besseljzero(2, 1, 1)),
         ("TE01/TM11", mp.besseljzero(1, 1)), ("TE31", mp.besseljzero(3, 1, 1)), ("TM21", mp.besseljzero(2, 1)))
for a, lab in ((0.84075, "measured r_p = 0.84075 fm (CODATA 2022)"), (4*hbarc/mp_, "corpus r_p = 4 hbar/(m_p c)")):
    print(f"  a = {a:.5f} fm  ({lab});  hbar c / a = {hbarc/a:.1f} MeV")
    for name, x in modes:
        E = float(x)*hbarc/a
        print(f"    {name:10s} x = {float(x):.4f}  E_c = {E:7.1f} MeV  = {E/mp_:.4f} m_p")
