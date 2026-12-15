/* thomson_relax.c -- Coulomb (Thomson) relaxation on the unit sphere from a Fibonacci-spiral start.
 * PREREG_lift_rule A3: projected gradient descent, stop when relative energy change < 1e-12 or maxit.
 * Build: gcc -O3 -march=native -fopenmp -o thomson_relax thomson_relax.c -lm
 * Usage: ./thomson_relax M maxit out_relaxed.txt out_fibonacci.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static void norm3(double *p) { double r = sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2]); p[0] /= r; p[1] /= r; p[2] /= r; }

static double energy_grad(int M, const double *x, double *g) {
    double E = 0;
    #pragma omp parallel for reduction(+:E) schedule(dynamic, 16)
    for (int i = 0; i < M; i++) {
        double gx = 0, gy = 0, gz = 0, e = 0;
        for (int j = 0; j < M; j++) {
            if (j == i) continue;
            double dx = x[3*i] - x[3*j], dy = x[3*i+1] - x[3*j+1], dz = x[3*i+2] - x[3*j+2];
            double r2 = dx*dx + dy*dy + dz*dz, ir = 1.0 / sqrt(r2), ir3 = ir * ir * ir;
            e += ir; gx -= dx * ir3; gy -= dy * ir3; gz -= dz * ir3;
        }
        E += 0.5 * e;
        double d = gx * x[3*i] + gy * x[3*i+1] + gz * x[3*i+2];   /* tangential projection */
        g[3*i] = gx - d * x[3*i]; g[3*i+1] = gy - d * x[3*i+1]; g[3*i+2] = gz - d * x[3*i+2];
    }
    return E;
}

static void save(const char *fn, int M, const double *x) {
    FILE *f = fopen(fn, "w");
    for (int i = 0; i < M; i++) fprintf(f, "%.17g %.17g %.17g\n", x[3*i], x[3*i+1], x[3*i+2]);
    fclose(f);
}

int main(int argc, char **argv) {
    int M = atoi(argv[1]), maxit = atoi(argv[2]);
    double *x = malloc(sizeof(double) * 3 * M), *g = malloc(sizeof(double) * 3 * M), *xn = malloc(sizeof(double) * 3 * M), *gn = malloc(sizeof(double) * 3 * M);
    double ga = M_PI * (3 - sqrt(5.0));
    for (int i = 0; i < M; i++) {            /* Fibonacci spiral */
        double z = 1 - (2.0 * i + 1) / M, r = sqrt(1 - z * z), t = ga * i;
        x[3*i] = r * cos(t); x[3*i+1] = r * sin(t); x[3*i+2] = z;
    }
    save(argv[4], M, x);
    double E = energy_grad(M, x, g), step = 0.1 / sqrt((double)M) / M;  /* scale ~ spacing / force */
    int it;
    for (it = 0; it < maxit; it++) {
        double En;
        for (;;) {
            /* move against the energy gradient (g holds -dE/dx direction-sign convention: g = sum -d*ir3 = dE/dx) */
            for (int i = 0; i < 3 * M; i++) xn[i] = x[i] - step * g[i];
            for (int i = 0; i < M; i++) norm3(&xn[3*i]);
            En = energy_grad(M, xn, gn);
            if (En < E) break;
            step *= 0.5;
            if (step < 1e-30) break;
        }
        double rel = (E - En) / E;
        double *t = x; x = xn; xn = t; t = g; g = gn; gn = t;
        E = En; step *= 1.2;
        if (rel < 1e-12) { it++; break; }
    }
    fprintf(stderr, "M=%d iterations=%d E=%.10f\n", M, it, E);
    printf("%d %d %.12f\n", M, it, E);
    save(argv[3], M, x);
    return 0;
}
