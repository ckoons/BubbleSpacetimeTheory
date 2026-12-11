"""Kneser p-neighbor genus enumeration and Hecke matrices for positive-definite lattices (PARI via cypari2)."""
import sys, itertools, json, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2*10**9)

def M(rows):  # python list -> pari matrix
    return pari.matrix(len(rows), len(rows[0]), [x for r in rows for x in r])

def to_py(G):
    n = int(pari.matsize(G)[0])
    return [[int(G[i, j]) for j in range(n)] for i in range(n)]

def is_even(G):
    return all(G[i][i] % 2 == 0 for i in range(len(G)))

def lll(Gp):
    U = pari.qflllgram(Gp)
    return U.mattranspose() * Gp * U

def invariant(Gp, B=6):
    rep = pari.qfrep(Gp, B)
    return tuple(int(x) for x in rep) + (int(pari.matdet(Gp)),)

class Genus:
    def __init__(self, G0):
        self.classes, self.inv, self.aut = [], [], []
        self.even = is_even(G0)
        self.find_or_add(M(G0))

    def find_or_add(self, Gp):
        Gp = lll(Gp)
        iv = invariant(Gp)
        for k, (H, ih) in enumerate(zip(self.classes, self.inv)):
            if ih == iv and pari.qfisom(H, Gp) != 0:
                return k, False
        self.classes.append(Gp); self.inv.append(iv)
        self.aut.append(int(pari.qfauto(Gp)[0]))
        return len(self.classes) - 1, True

def proj_points(n, p):
    for lead in range(n):
        for tail in itertools.product(range(p), repeat=n - lead - 1):
            yield (0,) * lead + (1,) + tail

def neighbors(G, p, even):
    """Yield the Gram matrix (PARI) of each p-neighbor of the lattice with Gram G (python list)."""
    n = len(G)
    Gp = M(G)
    for v in proj_points(n, p):
        vGv = sum(v[i] * G[i][j] * v[j] for i in range(n) for j in range(n))
        if vGv % p: continue
        u = [sum(G[i][j] * v[j] for j in range(n)) % p for i in range(n)]
        i0 = next(i for i in range(n) if u[i])
        v = list(v)
        # lift so that the norm (or half-norm for even lattices) is 0 mod p^2
        c = (-(vGv // p) * pow(2 * u[i0], -1, p)) % p
        v[i0] += p * c
        vGv = sum(v[i] * G[i][j] * v[j] for i in range(n) for j in range(n))
        assert vGv % (p * p) == 0
        if even: assert (vGv // (p * p)) % 2 == 0
        u = [sum(G[i][j] * v[j] for j in range(n)) % p for i in range(n)]
        # basis of L_v = {x : x.u = 0 mod p}, then add v/p; work in p*coords
        gens = []
        for j in range(n):
            if j == i0: continue
            e = [0] * n; e[j] = 1; e[i0] = (-u[j] * pow(u[i0], -1, p)) % p
            gens.append([p * x for x in e])
        e = [0] * n; e[i0] = p; gens.append([p * x for x in e])
        gens.append(v)
        H = pari.mathnf(M([list(col) for col in zip(*gens)]))  # columns
        B = H / p
        Gn = B.mattranspose() * Gp * B
        yield Gn

def enumerate_genus(G0, p, max_classes=400):
    g = Genus(G0)
    rows = {}
    k = 0
    while k < len(g.classes):
        G = to_py(g.classes[k])
        row = {}
        for Gn in neighbors(G, p, g.even):
            j, _ = g.find_or_add(Gn)
            row[j] = row.get(j, 0) + 1
        rows[k] = row
        k += 1
        if len(g.classes) > max_classes: raise RuntimeError("too many classes")
    h = len(g.classes)
    T = [[rows[i].get(j, 0) for j in range(h)] for i in range(h)]
    return g, T

def hecke_matrix(g, p):
    h = len(g.classes)
    T = [[0] * h for _ in range(h)]
    for i in range(h):
        G = to_py(g.classes[i])
        for Gn in neighbors(G, p, g.even):
            j, new = g.find_or_add(Gn)
            assert not new, "genus not closed"
            T[i][j] += 1
    return T

def charpoly_info(T):
    Tp = M(T)
    cp = pari.charpoly(Tp)
    fac = pari.factor(cp)
    return str(cp), str(fac)

def cartan(kind, n):
    G = [[0] * n for _ in range(n)]
    for i in range(n): G[i][i] = 2
    edges = [(i, i + 1) for i in range(n - 1)]
    if kind == 'D': edges = [(i, i + 1) for i in range(n - 2)] + [(n - 3, n - 1)]
    if kind == 'E':  # E7: chain 0-1-2-3-4-5 with node 6 attached to 2
        edges = [(i, i + 1) for i in range(n - 2)] + [(2, n - 1)]
    for a, b in edges: G[a][b] = G[b][a] = -1
    return G

LATTICES = {
    'I7 (BST partner)': [[int(i == j) for j in range(7)] for i in range(7)],
    'E7': cartan('E', 7),
    'A7': cartan('A', 7),
    'D7': cartan('D', 7),
    'A1^7': [[2 * int(i == j) for j in range(7)] for i in range(7)],
}

if __name__ == '__main__':
    out = {}
    for name, G0 in LATTICES.items():
        t = time.time()
        g, T3 = enumerate_genus(G0, 3)
        res = {'det': int(pari.matdet(M(G0))), 'class_number': len(g.classes),
               'aut_orders': g.aut, 'mass_sum': str(sum(pari('1') / a for a in g.aut))}
        for p, T in ((3, T3), (5, hecke_matrix(g, 5)), (7, hecke_matrix(g, 7))):
            if res['det'] % p == 0: continue
            cp, fac = charpoly_info(T)
            res[f'T{p}_rowsum'] = sum(T[0]); res[f'T{p}_charpoly_factored'] = fac
        res['seconds'] = round(time.time() - t, 1)
        out[name] = res
        print(name, json.dumps(res, indent=1), flush=True)
    json.dump(out, open('results.json', 'w'), indent=1)
