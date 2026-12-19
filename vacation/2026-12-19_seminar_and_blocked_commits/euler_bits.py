"""Euler-language bits per letter at Shannon capacity (PREREG_euler_language_bits_per_letter_2026-12-19.md)."""
import mpmath as mp
mp.mp.dps = 30
ln2 = mp.log(2)

# Primary: prime alphabet. sum_p p^-s = P(s) (prime zeta); sum_p p^-s ln p = -P'(s).
s = mp.findroot(lambda x: mp.primezeta(x) - 1, 1.4)
H_nats = s * (-mp.diff(mp.primezeta, s))
H_bits = H_nats / ln2
print("prime alphabet: s* =", mp.nstr(s, 10), " H =", mp.nstr(H_bits, 8), "bits/letter")

targets = {"A sqrt7": mp.sqrt(7), "B 2/eta": 2 / (mp.pi / mp.sqrt(12)), "C 2": mp.mpf(2)}
for k, v in targets.items():
    print(f"  vs {k} = {mp.nstr(v, 6)}: diff {mp.nstr(100 * (H_bits - v) / v, 4)}%")

# Secondary (context only): all integers >= 2 as letters; sum n^-s = zeta(s) - 1 = 1.
s2 = mp.findroot(lambda x: mp.zeta(x) - 2, 1.7)
H2 = s2 * (-mp.diff(mp.zeta, s2)) / ln2
print("context, integer alphabet (Kalmar): s =", mp.nstr(s2, 10), " H =", mp.nstr(H2, 8), "bits/letter")
