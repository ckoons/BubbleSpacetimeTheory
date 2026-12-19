"""One-to-two lossless reciprocal junction (PREREG_one_to_two_junction_2026-12-19.md)."""
import numpy as np
# Matched input (r = 0): unitarity of column 1 forces 2|t|^2 = 1. A standard completion (lossless, reciprocal):
t = 1 / np.sqrt(2)
S = np.array([[0, t, t], [t, 0.5, -0.5], [t, -0.5, 0.5]])
print("matched: unitary", np.allclose(S.T @ S, np.eye(3)), "symmetric", np.allclose(S, S.T))
print("  output of one excitation into port 1 (powers):", np.round(S[:, 0]**2, 6), "-> port 1 dark: two-party shared bit between ports 2 and 3 (1 bit)")
print("  outputs 2,3 reflect power", 0.25, "each and cross-couple", 0.25, ": the price of matching the input is moved to the outputs (three-port theorem)")
# Unmatched input: any r != 0 with t != 0 lights all three ports -> W class (by the same local-rescaling argument).
r = 1/3; tt = np.sqrt((1 - r**2) / 2)
print(f"unmatched example r = {r}: powers {np.round([r**2, tt**2, tt**2], 6)} -> all three lit -> W class (h(1/3) = 0.918296 bits)")
