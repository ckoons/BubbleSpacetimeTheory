"""Semi-local Weil form on even test functions supported in [-L/2, L/2] (PREREG_weil_cap_137_2026-12-16)."""
import numpy as np, math
from scipy.special import psi
from scipy.linalg import eigh
from scipy.optimize import brentq

def von_mangoldt_upto(N):
    out = []
    sieve = np.ones(N + 1, bool); sieve[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    for p in np.nonzero(sieve)[0]:
        pk = p
        while pk <= N:
            out.append((pk, math.log(p))); pk *= p
    return sorted(out)

def primes_upto(N):
    sieve = np.ones(N + 1, bool); sieve[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    return [int(p) for p in np.nonzero(sieve)[0]]

class Weil:
    def __init__(self, L, K=None, M=4001, R=2000.0, dr=0.02):
        self.L = L
        self.K = K or math.ceil(60 * L / (2 * math.pi))
        self.w = (2 * np.arange(self.K) + 1) * math.pi / L
        self.x = np.linspace(-L / 2, L / 2, M); self.dx = self.x[1] - self.x[0]
        self.trap = np.full(M, self.dx); self.trap[[0, -1]] *= 0.5
        self.R, self.dr = R, dr
        self.build()

    def fhat(self, r):
        """Fourier transform of each basis function at r (array; may be complex). Shape (len(r), K)."""
        r = np.atleast_1d(r)[:, None]; L = self.L; w = self.w[None, :]
        s = lambda a: (L / 2) * np.sinc(a * L / (2 * math.pi))
        return s(w - r) + s(w + r)

    def basis(self, x):
        v = np.cos(np.outer(x, self.w)); v[np.abs(x) > self.L / 2 + 1e-12] = 0.0
        return v

    def conv_at(self, t):
        """g_ij(t) = ∫ f_i(x) f_j(t - x) dx, K x K."""
        Fi = self.basis(self.x) * self.trap[:, None]
        Fj = self.basis(t - self.x)
        return Fi.T @ Fj

    def build(self):
        K, L = self.K, self.L
        G = self.conv_at(0.0)
        c = (self.basis(self.x) * (np.cosh(self.x / 2) * self.trap)[:, None]).sum(0)
        A = 2 * np.outer(c, c)
        Rm = np.zeros((K, K))
        r = np.arange(0.0, self.R + self.dr / 2, self.dr)
        wts = np.full(r.size, self.dr); wts[[0, -1]] *= 0.5
        for s0 in range(0, r.size, 20000):
            rr = r[s0:s0 + 20000]; F = self.fhat(rr).real
            ww = (wts[s0:s0 + 20000] * psi(0.25 + 0.5j * rr).real)[:, None]
            Rm += F.T @ (F * ww)
        Rm /= math.pi                      # (1/2π)∫_ℝ = (1/π)∫_0^∞ for even integrand
        P = np.zeros((K, K))
        for n, lam in von_mangoldt_upto(int(math.exp(L))):
            P += 2 * lam / math.sqrt(n) * self.conv_at(math.log(n))
        self.G, self.A, self.Rm, self.P = G, A, Rm, P
        self.Q = A - math.log(math.pi) * G + Rm - P
        self.Q = 0.5 * (self.Q + self.Q.T)

    def form(self, v): return v @ self.Q @ v

    def zero_side(self, v, gammas):
        F = self.fhat(gammas).real @ v
        return 2 * np.sum(F ** 2)

    def spectrum(self):
        lam, V = eigh(self.Q, self.G)
        return lam, V

    def recovered_zeros(self, v, rmax=60.0):
        r = np.linspace(0.5, rmax, 20000); F = self.fhat(r).real @ v
        roots = []
        for i in np.nonzero(np.sign(F[:-1]) * np.sign(F[1:]) < 0)[0]:
            g = lambda t: (self.fhat(np.array([t])).real @ v)[0]
            roots.append(brentq(g, r[i], r[i + 1]))
        return np.array(roots)
