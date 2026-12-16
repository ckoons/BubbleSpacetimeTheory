/* Semi-local Weil quadratic form in __float128 (PREREG_semilocal_weil_137_2026-12-16).
   Same formula as semilocal_weil.py weil_matrix2 (finite-integral archimedean term).
   usage: weil_quad lambda2 Omega nquad zerosfile   -> prints p-level diagnostics
   build: gcc -O3 -march=native -o weil_quad weil_quad.c -lquadmath -lm */
#include <quadmath.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __float128 R;
typedef __complex128 C;
#define EG 0.577215664901532860606512090082402431Q

static int nb; static R a, *om;
static C *Q;                         /* nb x nb, row j col k */
#define QQ(j,k) Q[(j)*nb+(k)]

static C phihat(int k, C r) {        /* phihat_k(r) */
    C z = r + om[k];
    if (cabsq(z) < 1e-30Q) return 2*a/sqrtq(2*a);
    return 2*csinq(z*a)/z/sqrtq(2*a);
}
static C dphihat(int k, C r) {
    C z = r + om[k];
    if (cabsq(z) < 1e-20Q) return 0;
    return 2*(a*ccosq(z*a)*z - csinq(z*a))/(z*z)/sqrtq(2*a);
}
/* add s * g_jk(t) to Q for all j,k; g_jk(t) = (1/2a) e^{i om_j t} int_lo^hi e^{i(om_k-om_j)u} du */
static C *ehi, *elo, *ej; static int nd;
static void add_g(R t, C s) {
    if (fabsq(t) >= 2*a) return;
    R lo = fmaxq(-a, t-a), hi = fminq(a, t+a);
    int N = (nb-1)/2;
    for (int d = -2*N; d <= 2*N; d++) {   /* om_k - om_j = pi d / a */
        R w = M_PIq*d/a;
        ehi[d+2*N] = cexpq(1.0Qi*w*hi); elo[d+2*N] = cexpq(1.0Qi*w*lo);
    }
    for (int j = 0; j < nb; j++) ej[j] = cexpq(1.0Qi*om[j]*t)/(2*a);
    for (int j = 0; j < nb; j++) for (int k = 0; k < nb; k++) {
        int d = k-j; C I;
        if (d == 0) I = hi-lo;
        else { R w = M_PIq*d/a; I = (ehi[d+2*N]-elo[d+2*N])/(1.0Qi*w); }
        QQ(j,k) += s*ej[j]*I;
    }
}
static void legendre(int n, R *x, R *w) {
    for (int i = 0; i < n; i++) {
        R z = cosq(M_PIq*(i+0.75Q)/(n+0.5Q)), pp = 0;
        for (int it = 0; it < 100; it++) {
            R p1 = 1, p2 = 0;
            for (int j = 1; j <= n; j++) { R p3 = p2; p2 = p1; p1 = ((2*j-1)*z*p2-(j-1)*p3)/j; }
            pp = n*(z*p1-p2)/(z*z-1);
            R z1 = z; z = z1 - p1/pp;
            if (fabsq(z-z1) < 1e-33Q) break;
        }
        x[i] = z; w[i] = 2/((1-z*z)*pp*pp);
    }
}
/* cyclic Jacobi on real symmetric n x n (row-major), eigenvectors in V */
static void jacobi(int n, R *A, R *V, R *ev) {
    for (int i = 0; i < n*n; i++) V[i] = 0;
    for (int i = 0; i < n; i++) V[i*n+i] = 1;
    for (int sweep = 0; sweep < 60; sweep++) {
        R off = 0, tot = 0;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { R v = A[i*n+j]*A[i*n+j]; tot += v; if (i != j) off += v; }
        if (off <= 1e-66Q*tot) break;
        for (int p = 0; p < n-1; p++) for (int q = p+1; q < n; q++) {
            R apq = A[p*n+q]; if (apq == 0) continue;
            R th = (A[q*n+q]-A[p*n+p])/(2*apq);
            R t = (th >= 0 ? 1 : -1)/(fabsq(th)+sqrtq(th*th+1));
            R c = 1/sqrtq(t*t+1), s = t*c;
            for (int k = 0; k < n; k++) { R akp = A[k*n+p], akq = A[k*n+q]; A[k*n+p] = c*akp-s*akq; A[k*n+q] = s*akp+c*akq; }
            for (int k = 0; k < n; k++) { R apk = A[p*n+k], aqk = A[q*n+k]; A[p*n+k] = c*apk-s*aqk; A[q*n+k] = s*apk+c*aqk; }
            for (int k = 0; k < n; k++) { R vkp = V[k*n+p], vkq = V[k*n+q]; V[k*n+p] = c*vkp-s*vkq; V[k*n+q] = s*vkp+c*vkq; }
        }
    }
    for (int i = 0; i < n; i++) ev[i] = A[i*n+i];
}
int main(int argc, char **argv) {
    R lam2 = strtoflt128(argv[1], NULL), Omega = strtoflt128(argv[2], NULL);
    int nq = atoi(argv[3]); const char *zf = argv[4];
    a = logq(lam2)/2;
    int N = (int)floorq(Omega*a/M_PIq); nb = 2*N+1;
    om = malloc(nb*sizeof(R)); for (int k = 0; k < nb; k++) om[k] = M_PIq*(k-N)/a;
    Q = calloc(nb*nb, sizeof(C)); ehi = malloc((4*N+1)*sizeof(C)); elo = malloc((4*N+1)*sizeof(C)); ej = malloc(nb*sizeof(C));
    /* poles */
    C rr[2] = {0.5Qi, -0.5Qi};
    for (int s = 0; s < 2; s++) for (int j = 0; j < nb; j++) for (int k = 0; k < nb; k++)
        QQ(j,k) += conjq(phihat(j, conjq(rr[s])))*phihat(k, rr[s]);
    /* primes: Lambda(n) n^{-1/2} [g(log n)+g(-log n)] */
    long M = (long)floorq(lam2);
    for (long n = 2; n <= M; n++) {
        long m = n, p = 0;
        for (long d = 2; d*d <= m; d++) if (m % d == 0) { p = d; break; }
        if (!p) p = m;
        while (m % p == 0) m /= p;
        if (m != 1) continue;                     /* not a prime power */
        R w = logq((R)p)/sqrtq((R)n), t = logq((R)n);
        add_g(t, -w); add_g(-t, -w);
    }
    /* constants: -log pi - gamma - log(1-e^{-4a}) on the diagonal (g_jk(0) = delta_jk) */
    for (int j = 0; j < nb; j++) QQ(j,j) += -logq(M_PIq) - EG - logq(1-expq(-4*a));
    /* archimedean finite integral on [0,2a] */
    R *x = malloc(nq*sizeof(R)), *w = malloc(nq*sizeof(R)); legendre(nq, x, w);
    for (int i = 0; i < nq; i++) {
        R u = a*(x[i]+1), wt = w[i]*a, fac = 2/(1-expq(-2*u));
        for (int j = 0; j < nb; j++) QQ(j,j) += wt*expq(-2*u)*fac;
        add_g(u, -wt*expq(-u/2)*fac/2); add_g(-u, -wt*expq(-u/2)*fac/2);
    }
    /* hermitize, real embedding [[A,-B],[B,A]] */
    int n2 = 2*nb; R *A = malloc(n2*n2*sizeof(R)), *V = malloc(n2*n2*sizeof(R)), *ev = malloc(n2*sizeof(R));
    for (int j = 0; j < nb; j++) for (int k = 0; k < nb; k++) {
        C h = (QQ(j,k)+conjq(QQ(k,j)))/2; R re = crealq(h), im = cimagq(h);
        A[j*n2+k] = re; A[(j+nb)*n2+(k+nb)] = re; A[j*n2+(k+nb)] = -im; A[(j+nb)*n2+k] = im;
    }
    jacobi(n2, A, V, ev);
    int i0 = 0, i1 = -1; R big = ev[0];
    for (int i = 0; i < n2; i++) { if (ev[i] < ev[i0]) i0 = i; if (ev[i] > big) big = ev[i]; }
    for (int i = 0; i < n2; i++) if (i != i0 && fabsq(ev[i]-ev[i0]) > 1e-40Q*fabsq(big) && (i1 < 0 || ev[i] < ev[i1])) i1 = i;
    C *c = malloc(nb*sizeof(C)); for (int k = 0; k < nb; k++) c[k] = V[k*n2+i0] + 1.0Qi*V[(k+nb)*n2+i0];
    char b1[64], b2[64], b3[64];
    quadmath_snprintf(b1, 64, "%.6Qe", ev[i0]); quadmath_snprintf(b2, 64, "%.6Qe", i1 >= 0 ? ev[i1] : 0); quadmath_snprintf(b3, 64, "%.6Qe", big);
    printf("lam2 %s nb %d lmin %s l2 %s lmax %s\n", argv[1], nb, b1, b2, b3);
    /* zero recovery: Newton on F(r) = sum c_k phihat_k(r), complex r */
    FILE *f = fopen(zf, "r"); char line[128]; R Esum = 0; int nz = 0;
    while (fgets(line, 128, f) && nz < 5) {
        R g = strtoflt128(line, NULL); C r = g;
        for (int it = 0; it < 200; it++) {
            C F = 0, D = 0;
            for (int k = 0; k < nb; k++) { F += c[k]*phihat(k, r); D += c[k]*dphihat(k, r); }
            C dr = F/D; r -= dr; if (cabsq(dr) < 1e-33Q*fabsq(g)) break;
        }
        R err = fabsq(crealq(r)-g); Esum += err; nz++;
        quadmath_snprintf(b1, 64, "%.3Qe", err); quadmath_snprintf(b2, 64, "%.3Qe", cimagq(r));
        printf("  zero %d err %s im %s\n", nz, b1, b2);
    }
    quadmath_snprintf(b1, 64, "%.6Qe", Esum/nz); printf("E %s\n", b1);
    return 0;
}
