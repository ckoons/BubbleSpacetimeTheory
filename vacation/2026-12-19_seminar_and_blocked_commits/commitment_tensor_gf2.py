"""Classify the even-parity commitment tensor over GF(2) (PREREG_commitment_tensor_char2_2026-12-19.md)."""
import itertools, math
import numpy as np

def tensor(entries):
    T = np.zeros((2, 2, 2), dtype=int)
    for e in entries: T[e] = 1
    return T

T = tensor([(a, b, a ^ b) for a in (0, 1) for b in (0, 1)])           # commitment unit
W = tensor([(0, 0, 1), (0, 1, 0), (1, 0, 0)])                          # W tensor
GHZ = tensor([(0, 0, 0), (1, 1, 1)])                                    # shared bit

GL2 = [np.array(m).reshape(2, 2) for m in itertools.product((0, 1), repeat=4)
       if (m[0] * m[3] - m[1] * m[2]) % 2 == 1]
assert len(GL2) == 6

def act(A, B, C, X):
    return np.einsum('ia,jb,kc,abc->ijk', A, B, C, X) % 2

def equivalent(X, Y):
    for A, B, C in itertools.product(GL2, repeat=3):
        if np.array_equal(act(A, B, C, X), Y):
            return (A, B, C)
    return None

for name, Y in (("W", W), ("GHZ (shared bit)", GHZ)):
    m = equivalent(T, Y)
    print(f"T ~ {name} over GF(2): {'YES' if m is not None else 'no'}")
    if m is not None:
        print("  maps:", [x.tolist() for x in m])

h = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
print(f"shared-bit content: char 0 = 1 bit; char 2 (W, cited) = h(1/3) = {h(1/3):.6f} bits; deficit = {1 - h(1/3):.6f} bits")
