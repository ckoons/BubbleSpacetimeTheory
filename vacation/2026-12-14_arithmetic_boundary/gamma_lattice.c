/* gamma_lattice.c -- PPN gamma from a commitment-hole lattice (H-gamma).
 * Spec: PREREG_gamma_lattice_2026-12-15.md incl. Amendment A1 (frozen before this code).
 *
 * Local/adiabatic method: on a HOMOGENEOUS isotropic ripple field with mean-square slope
 * s^2 = 4*eps (excess area s^2/2 = 2*eps), find the fastest forward path over 4096 cells and
 * split its excess time per unit length into
 *   space half e_s : surface length beyond the straight coordinate distance
 *   clock half e_c : reorientation delay at holes spaced ell along the path
 * Rules: R0 none; R1 delay = ell*|dtheta|; R2 delay = ell*dtheta^2/2.
 * Total C = (e_s + e_c)/eps; PPN gamma = C - 1 (deflection = C * 0.8755 arcsec at the solar limb).
 *
 * Build: gcc -O3 -march=native -fopenmp -o gamma_lattice gamma_lattice.c -lm
 * Run:   ./gamma_lattice [seed]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

#define NX 4096          /* path length in cells */
#define NY 128           /* transverse band */
#define RES 4            /* fine-grid points per cell */
#define FX (NX*RES+1)
#define FY (NY*RES+1)
#define LAMBDA 16.0      /* ripple wavelength, cells */
#define J 48             /* plane waves in the random field */

static float *E, *GX, *GY;   /* unit-slope field (<|grad h|^2> = 1) and its gradient */

static inline double interp(const float *a, double x, double y) {
    double fx = x * RES, fy = y * RES;
    int i = (int)fx, j = (int)fy;
    if (i >= FX - 1) i = FX - 2;
    if (j >= FY - 1) j = FY - 2;
    if (i < 0) i = 0;
    if (j < 0) j = 0;
    double tx = fx - i, ty = fy - j;
    const float *r0 = a + (size_t)j * FX, *r1 = r0 + FX;
    return (1 - ty) * ((1 - tx) * r0[i] + tx * r0[i + 1]) + ty * ((1 - tx) * r1[i] + tx * r1[i + 1]);
}

static void build_field(unsigned seed) {
    double k = 2 * M_PI / LAMBDA, phi[J], psi[J];
    srand(seed);
    for (int j = 0; j < J; j++) {
        phi[j] = 2 * M_PI * (j + (double)rand() / RAND_MAX) / J;   /* jittered, isotropic */
        psi[j] = 2 * M_PI * (double)rand() / RAND_MAX;
    }
    double amp = sqrt(2.0 / J) / k;   /* gives <|grad h|^2> = 1 */
    E = malloc(sizeof(float) * (size_t)FX * FY);
    GX = malloc(sizeof(float) * (size_t)FX * FY);
    GY = malloc(sizeof(float) * (size_t)FX * FY);
    #pragma omp parallel for schedule(static)
    for (int jy = 0; jy < FY; jy++) {
        double y = (double)jy / RES;
        for (int ix = 0; ix < FX; ix++) {
            double x = (double)ix / RES, h = 0, gx = 0, gy = 0;
            for (int j = 0; j < J; j++) {
                double c = cos(phi[j]), s = sin(phi[j]);
                double a = k * (x * c + y * s) + psi[j];
                double sa = sin(a);
                h += cos(a);
                gx -= k * c * sa;
                gy -= k * s * sa;
            }
            size_t idx = (size_t)jy * FX + ix;
            E[idx] = (float)(amp * h);
            GX[idx] = (float)(amp * gx);
            GY[idx] = (float)(amp * gy);
        }
    }
}

/* angle between surface normals at two points, field scaled by slope s */
static inline double dtheta(double s, double x1, double y1, double x2, double y2) {
    double ax = -s * interp(GX, x1, y1), ay = -s * interp(GY, x1, y1), az = 1;
    double bx = -s * interp(GX, x2, y2), by = -s * interp(GY, x2, y2), bz = 1;
    double cx = ay * bz - az * by, cy = az * bx - ax * bz, cz = ax * by - ay * bx;
    return atan2(sqrt(cx * cx + cy * cy + cz * cz), ax * bx + ay * by + az * bz);
}

/* edge from (x0,y0) by (dx,dy): surface length and reorientation delay */
static void edge(double s, int rule, double ell, double x0, double y0, int dx, int dy,
                 double *surf, double *delay) {
    double L = sqrt((double)dx * dx + (double)dy * dy);
    int m = (int)ceil(L * RES);
    double sl = 0, hp = s * interp(E, x0, y0);
    for (int i = 1; i <= m; i++) {
        double t = (double)i / m, x = x0 + t * dx, y = y0 + t * dy;
        double h = s * interp(E, x, y), ds = L / m, dh = h - hp;
        sl += sqrt(ds * ds + dh * dh);
        hp = h;
    }
    *surf = sl;
    double d = 0;
    if (rule) {
        int n = (int)lround(L / ell);
        if (n < 1) n = 1;
        double le = L / n, xp = x0, yp = y0;
        for (int i = 1; i <= n; i++) {
            double t = (double)i / n, x = x0 + t * dx, y = y0 + t * dy;
            double th = dtheta(s, xp, yp, x, y);
            d += (rule == 2) ? le * th * th / 2 : le * th;
            xp = x; yp = y;
        }
    }
    *delay = d;
}

static int SDX[32], SDY[32], NS = 0;
static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
static void build_stencil(void) {
    for (int dx = 1; dx <= 4; dx++)
        for (int dy = -4; dy <= 4; dy++)
            if (gcd(dx, abs(dy)) == 1) { SDX[NS] = dx; SDY[NS] = dy; NS++; }
}

/* fastest forward path from (0,NY/2) to (NX,NY/2); returns space and clock excess per unit length */
static void fastest(double s, int rule, double ell, double *es, double *ec) {
    size_t N = (size_t)(NX + 1) * (NY + 1);
    double *T = malloc(sizeof(double) * N);
    signed char *P = malloc(N);
    for (size_t i = 0; i < N; i++) { T[i] = INFINITY; P[i] = -1; }
    int y0 = NY / 2;
    T[y0] = 0;
    for (int x = 1; x <= NX; x++) {
        #pragma omp parallel for schedule(dynamic, 8)
        for (int y = 0; y <= NY; y++) {
            double best = INFINITY; int bp = -1;
            for (int e = 0; e < NS; e++) {
                int xs = x - SDX[e], ys = y - SDY[e];
                if (xs < 0 || ys < 0 || ys > NY) continue;
                double Ts = T[(size_t)xs * (NY + 1) + ys];
                if (!isfinite(Ts)) continue;
                double sl, dl;
                edge(s, rule, ell, xs, ys, SDX[e], SDY[e], &sl, &dl);
                if (Ts + sl + dl < best) { best = Ts + sl + dl; bp = e; }
            }
            T[(size_t)x * (NY + 1) + y] = best;
            P[(size_t)x * (NY + 1) + y] = (signed char)bp;
        }
    }
    double S = 0, D = 0;
    int x = NX, y = y0;
    while (x > 0) {
        int e = P[(size_t)x * (NY + 1) + y];
        int xs = x - SDX[e], ys = y - SDY[e];
        double sl, dl;
        edge(s, rule, ell, xs, ys, SDX[e], SDY[e], &sl, &dl);
        S += sl; D += dl;
        x = xs; y = ys;
    }
    *es = (S - NX) / NX;
    *ec = D / NX;
    free(T); free(P);
}

/* straight path along y = NY/2 */
static void straight(double s, int rule, double ell, double *es, double *ec) {
    double S = 0, D = 0;
    for (int x = 0; x < NX; x++) {
        double sl, dl;
        edge(s, rule, ell, x, NY / 2, 1, 0, &sl, &dl);
        S += sl;
    }
    if (rule) {
        int n = (int)lround(NX / ell);
        double le = (double)NX / n, xp = 0;
        for (int i = 1; i <= n; i++) {
            double x = i * le, th = dtheta(s, xp, NY / 2, x, NY / 2);
            D += (rule == 2) ? le * th * th / 2 : le * th;
            xp = x;
        }
    }
    *es = (S - NX) / NX;
    *ec = D / NX;
}

int main(int argc, char **argv) {
    unsigned seed = argc > 1 ? (unsigned)atoi(argv[1]) : 1;
    build_stencil();
    build_field(seed);
    /* check field normalization along the centre line */
    double mx = 0, my = 0; int cnt = 0;
    for (int ix = 0; ix < FX; ix += 3) { double gx = GX[(size_t)(NY / 2 * RES) * FX + ix], gy = GY[(size_t)(NY / 2 * RES) * FX + ix]; mx += gx * gx; my += gy * gy; cnt++; }
    printf("# seed %u  stencil %d dirs  lambda %.0f  <gx^2>=%.3f <gy^2>=%.3f (unit field; expect ~0.5 each)\n", seed, NS, LAMBDA, mx / cnt, my / cnt);
    double eps_list[4] = {0.001, 0.002, 0.004, 0.008};
    if (argc > 2) {   /* check mode: R2 straight-line only, at a given ell (e.g. ell = lambda/2pi) */
        double ell = atof(argv[2]), kk0 = 2 * M_PI / LAMBDA;
        printf("# check: R2 straight line, ell = %.4f, k*ell = %.4f\n", ell, kk0 * ell);
        for (int ie = 0; ie < 4; ie++) {
            double eps = eps_list[ie], s = 2 * sqrt(eps), ss, sc;
            straight(s, 2, ell, &ss, &sc);
            printf("R2 eps %.3f  e_s/eps %.4f  e_c/eps %.4f  C %.4f\n", eps, ss / eps, sc / eps, (ss + sc) / eps);
        }
        return 0;
    }
    double ell_list[3] = {0.5, 1.0, 2.0};
    double kk = 2 * M_PI / LAMBDA;
    printf("# rule ell   k*ell  eps     | fastest: e_s/eps  e_c/eps  C      gamma  | straight: e_s/eps e_c/eps C\n");
    for (int rule = 0; rule <= 2; rule++) {
        int nl = rule ? 3 : 1;
        for (int il = 0; il < nl; il++) {
            double ell = rule ? ell_list[il] : 0;
            for (int ie = 0; ie < 4; ie++) {
                double eps = eps_list[ie], s = 2 * sqrt(eps);
                double fs, fc, ss, sc;
                fastest(s, rule, rule ? ell : 1.0, &fs, &fc);
                straight(s, rule, rule ? ell : 1.0, &ss, &sc);
                printf("R%d   %-4.1f  %-5.3f  %.3f  |  %7.4f  %7.4f  %6.3f  %6.3f |  %7.4f  %7.4f  %6.3f\n",
                       rule, ell, kk * ell, eps, fs / eps, fc / eps, (fs + fc) / eps, (fs + fc) / eps - 1,
                       ss / eps, sc / eps, (ss + sc) / eps);
                fflush(stdout);
            }
        }
    }
    return 0;
}
