"""Measures on a point set on the unit sphere (PREREG_lift_rule A3).
d_E: 1 - sqrt(mean of l=1 triplet of cotangent Laplacian, lumped mass, area 4pi) / sqrt(2)
d_A: 1 - (convex-hull mesh area) / (4 pi)
Usage as module: measures(points) -> (d_E, d_A, nfaces, defect_counts)"""
import numpy as np
from scipy.spatial import ConvexHull
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

def measures(p):
    p = p / np.linalg.norm(p, axis=1, keepdims=True)
    n = len(p)
    hull = ConvexHull(p)
    T = hull.simplices
    P0, P1, P2 = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]
    cr = np.cross(P1 - P0, P2 - P0)
    area = 0.5 * np.linalg.norm(cr, axis=1)
    A_mesh = area.sum()
    M = np.zeros(n)
    for j in range(3):
        np.add.at(M, T[:, j], area / 3)
    rows, cols, vals = [], [], []
    for i in range(3):
        a, b, c = T[:, i], T[:, (i + 1) % 3], T[:, (i + 2) % 3]
        u, v = p[b] - p[a], p[c] - p[a]
        cot = np.einsum('ij,ij->i', u, v) / np.linalg.norm(np.cross(u, v), axis=1)
        w = cot / 2
        rows += [b, c, b, c]; cols += [c, b, b, c]; vals += [-w, -w, w, w]
    L = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    M *= 4 * np.pi / M.sum()
    Md = sp.diags(M)
    if n <= 600:
        from scipy.linalg import eigh
        w = np.sort(eigh(L.toarray(), np.diag(M), eigvals_only=True))[1:4]
    else:
        w = np.sort(eigsh(L, k=5, M=Md, sigma=-0.1, which='LM', return_eigenvectors=False))[1:4]
    dE = 1 - np.sqrt(w.mean()) / np.sqrt(2.0)
    dA = 1 - A_mesh / (4 * np.pi)
    deg = np.bincount(np.concatenate([T[:, 0], T[:, 1], T[:, 2]]), minlength=n)  # faces per vertex = degree
    return dE, dA, len(T), {k: int((deg == k).sum()) for k in (4, 5, 6, 7, 8) if (deg == k).sum()}

def icosphere(level):
    t = (1 + 5 ** 0.5) / 2
    V = [[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t],
         [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]]
    F = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8],
         [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]]
    V = [np.array(v, float) / np.linalg.norm(v) for v in V]
    for _ in range(level):
        cache, F2 = {}, []
        def mid(i, j):
            key = (min(i, j), max(i, j))
            if key not in cache:
                m = V[i] + V[j]; V.append(m / np.linalg.norm(m)); cache[key] = len(V) - 1
            return cache[key]
        for a, b, c in F:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            F2 += [[a, ab, ca], [b, bc, ab], [c, ca, bc], [ab, bc, ca]]
        F = F2
    return np.array(V)
