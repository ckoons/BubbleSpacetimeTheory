"""Test 6 (for fun): p=1 values of the compact duals Q^n of D_IV^n in the tower n = 1, 3, 4, 5.
#Q^n(F_p): odd n -> 1+p+...+p^n ; even n (split form) -> 1+p+...+p^n + p^(n/2). At p=1 this is chi(Q^n)."""
def count(n, p):
    c = sum(p**k for k in range(n+1)); return c + (p**(n//2) if n % 2 == 0 else 0)
for n in (1, 3, 4, 5):
    print('D_IV^%d  compact dual Q^%d  #Q(F_p) at p=1 (= chi) = %d   at p=2: %d  p=3: %d  p=-1: %d' % (n, n, count(n,1), count(n,2), count(n,3), count(n,-1)))
