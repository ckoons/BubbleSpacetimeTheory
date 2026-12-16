"""Semi-local Weil quadratic form (PREREG_semilocal_weil_137_2026-12-16). Additive variable u = log x.
Q[j,k] = h(i/2)+h(-i/2) - sum_n Lambda(n) n^-1/2 [g(log n)+g(-log n)] + (1/2pi) int h Re psi(1/4+ir/2) dr - g(0) log pi,
with g = phi_k * phi_j~ , h = phihat_k(r) * conj(phihat_j(conj r)).  phi_k = e^{i pi k u/a}/sqrt(2a) on [-a,a]."""
import numpy as np, json, math, sys
from scipy.special import digamma

def mangoldt_table(M):
    lam = np.zeros(M+1)
    sieve = np.ones(M+1, bool); sieve[:2] = False
    for p in range(2, M+1):
        if sieve[p]:
            sieve[p*p::p] = False
            q = p
            while q <= M:
                lam[q] = math.log(p); q *= p
    return lam

def basis(a, Omega=60.0):
    N = int(math.floor(Omega*a/math.pi))
    k = np.arange(-N, N+1)
    return k, math.pi*k/a

def phihat(om, r, a):
    """phihat_k(r) for array om (basis freqs) and array r (real or complex). shape (len(r), len(om))"""
    z = np.asarray(r)[:, None] + om[None, :]
    out = np.empty(z.shape, complex)
    small = np.abs(z) < 1e-12
    zz = np.where(small, 1.0, z)
    out = 2*np.sin(zz*a)/zz
    out = np.where(small, 2*a, out)
    return out/np.sqrt(2*a)

def g_matrix(om, a, t):
    """g_jk(t) = (1/2a) e^{i om_j t} int_{lo}^{hi} e^{i(om_k-om_j)u} du"""
    if abs(t) >= 2*a: return np.zeros((len(om), len(om)), complex)
    lo, hi = max(-a, t-a), min(a, t+a)
    d = om[None, :] - om[:, None]          # [j,k] = om_k - om_j
    with np.errstate(divide='ignore', invalid='ignore'):
        I = np.where(np.abs(d) < 1e-12, hi-lo, (np.exp(1j*d*hi)-np.exp(1j*d*lo))/(1j*np.where(np.abs(d) < 1e-12, 1, d)))
    return np.exp(1j*om[:, None]*t)*I/(2*a)

def weil_matrix(a, lam, Omega=60.0, R=5000.0, dr=0.02, chunk=100000):
    k, om = basis(a, Omega)
    n_b = len(om)
    # pole terms
    Q = np.zeros((n_b, n_b), complex)
    for r in (0.5j, -0.5j):
        pk = phihat(om, np.array([r]), a)[0]
        pj = np.conj(phihat(om, np.array([np.conj(r)]), a)[0])
        Q += pj[:, None]*pk[None, :]
    # prime term
    M = int(math.floor(math.exp(2*a)))
    for n in range(2, M+1):
        if lam[n] > 0:
            t = math.log(n)
            Q -= lam[n]/math.sqrt(n)*(g_matrix(om, a, t) + g_matrix(om, a, -t))
    # g(0) log pi : g_jk(0) = delta_jk
    Q -= math.log(math.pi)*np.eye(n_b)
    # archimedean
    rgrid = np.arange(-R, R+dr/2, dr)
    w = np.full(rgrid.size, dr); w[0] = w[-1] = dr/2
    A = np.zeros((n_b, n_b), complex)
    for s in range(0, rgrid.size, chunk):
        r = rgrid[s:s+chunk]
        P = phihat(om, r, a)                       # (nr, nb)
        wt = (w[s:s+chunk]*np.real(digamma(0.25+0.5j*r)))[:, None]
        A += (np.conj(P)*wt).T @ P                 # [j,k] = sum conj(P_j) P_k wt
    A /= 2*math.pi
    sign = (-1.0)**(k[:, None]+k[None, :])
    A += (1/(2*math.pi))*(2/a)*sign*(math.log(R/2)+1)/R   # tail |r|>R
    Q += A
    return k, om, (Q+Q.conj().T)/2

def nearest_min_abs(F_fun, gammas, halfwin=2.5, step=0.001):
    out = []
    for gm in gammas:
        r = np.arange(gm-halfwin, gm+halfwin, step)
        v = np.abs(F_fun(r))
        i = int(np.argmin(v)); out.append(r[i])
    return np.array(out)
