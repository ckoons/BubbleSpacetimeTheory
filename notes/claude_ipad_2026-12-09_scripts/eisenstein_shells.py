"""Hexagonal (Eisenstein) substrate shells: numerical checks for the math-core note.
Checks: (1) shell criterion, (2) r(n) = 6*sum_{d|n} chi_{-3}(d), (3) shell density ~ K N/sqrt(ln N),
(4) lattice-count error vs X^{1/4}. Pure Python + numpy. Run: python3 -I eisenstein_shells.py"""
import math, numpy as np
X = 200000
# direct counts r(n): number of (a,b) in Z^2 with a^2+ab+b^2 = n, n <= X
r = np.zeros(X+1, dtype=np.int64)
R = int(math.isqrt(4*X//3)) + 2
for a in range(-R, R+1):
    # a^2+ab+b^2 <= X  ->  b in range via quadratic
    disc = 4*X - 3*a*a
    if disc < 0: continue
    s = math.isqrt(disc)
    blo, bhi = (-a - s)//2 - 1, (-a + s)//2 + 1
    b = np.arange(blo, bhi+1)
    n = a*a + a*b + b*b
    n = n[(n >= 0) & (n <= X)]
    np.add.at(r, n, 1)
# chi_{-3}
chi = lambda d: 0 if d % 3 == 0 else (1 if d % 3 == 1 else -1)
# divisor-sum formula via sieve
ds = np.zeros(X+1, dtype=np.int64)
for d in range(1, X+1):
    c = chi(d)
    if c: ds[d::d] += c
ok2 = np.array_equal(r[1:], 6*ds[1:])
# shell criterion: every prime p ≡ 2 mod 3 to even power
spf = list(range(X+1))
for i in range(2, int(X**0.5)+1):
    if spf[i] == i:
        for j in range(i*i, X+1, i):
            if spf[j] == j: spf[j] = i
def criterion(n):
    while n > 1:
        p = spf[n]; e = 0
        while n % p == 0: n //= p; e += 1
        if p % 3 == 2 and e % 2: return False
    return True
ok1 = all((r[n] > 0) == criterion(n) for n in range(1, X+1))
print(f"(1) shell criterion holds for all 1<=n<={X}: {ok1}")
print(f"(2) r(n) = 6*sum chi_-3(d) for all 1<=n<={X}: {ok2}")
print("    first shells (n: r(n)):", [(n, int(r[n])) for n in range(1, 50) if r[n]])
# (3) density of shells
cnt = np.cumsum(r > 0); cnt[0] = 0
print("(3) shells up to N, and K_est = count*sqrt(ln N)/N:")
for N in (10**3, 10**4, 10**5, 2*10**5):
    print(f"    N={N:>7}: shells={int(cnt[N]):>6}  K_est={cnt[N]*math.sqrt(math.log(N))/N:.4f}")
# (4) lattice count error
tot = np.cumsum(r)
print("(4) total modes T(X) vs area term (2*pi/sqrt3)X; error/X^(1/4):")
for x in (10**3, 10**4, 5*10**4, 10**5, 2*10**5):
    area = 2*math.pi/math.sqrt(3)*x
    err = tot[x] - area
    print(f"    X={x:>7}: T={int(tot[x])}  err={err:9.1f}  err/X^0.25={err/x**0.25:7.3f}")
