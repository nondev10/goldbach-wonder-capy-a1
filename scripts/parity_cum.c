/* parity_cum.c -- verify the *provable* average of the Huang-Li correlation.
 *
 *   F(N) = sum_{n<N} Lambda(n) mu(N-n),      (Huang-Li: r~(N) ~ S(N) N  <=>  F(N) = o(N))
 *   S(X) = sum_{N<=X} F(N) = sum_{m<X} mu(m) psi(X-m).
 *
 * Claim (NOTES 6.7, elementary): S(X) = o(X^2) unconditionally, from M(x) = o(x).
 * So the *average* of F is provably small; only the pointwise bound is open.
 *
 * We print |S(X)| / X^2 (should tend to 0) and |S(X)| / X^{3/2}, |S(X)| / X.
 *
 * build: gcc -O3 -march=native -o parity_cum.exe parity_cum.c -lm
 * use:   ./parity_cum.exe 10000000
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

static uint8_t *comp;

static void sieve_odd(uint64_t N)
{
    uint64_t H = (N >> 1) + 2;
    comp = (uint8_t *)calloc(H, 1);
    if (!comp) { fprintf(stderr, "no memory for sieve\n"); exit(2); }
    for (uint64_t i = 1; (2 * i + 1) * (2 * i + 1) <= N; i++) {
        if (comp[i]) continue;
        uint64_t p = 2 * i + 1;
        for (uint64_t m = (p * p - 1) >> 1; m < H; m += p) comp[m] = 1;
    }
}

int main(int argc, char **argv)
{
    uint64_t N = (argc > 1) ? strtoull(argv[1], NULL, 10) : 10000000ULL;
    if (N < 10000) N = 10000;
    sieve_odd(N);

    int8_t *mu = (int8_t *)malloc(N + 1);
    double *psi = (double *)malloc((N + 1) * sizeof(double));
    if (!mu || !psi) { fprintf(stderr, "no memory\n"); return 2; }

    memset(mu, 1, N + 1);
    for (uint64_t m = 2; m <= N; m += 2) mu[m] = (int8_t)(-mu[m]);
    for (uint64_t p = 3; p <= N; p += 2) {
        if (comp[p >> 1]) continue;
        for (uint64_t m = p; m <= N; m += p) mu[m] = (int8_t)(-mu[m]);
    }
    for (uint64_t m = 4; m <= N; m += 4) mu[m] = 0;
    for (uint64_t p = 3; p <= N / p; p += 2) {
        if (comp[p >> 1]) continue;
        uint64_t p2 = p * p;
        for (uint64_t m = p2; m <= N; m += p2) mu[m] = 0;
    }

    /* psi prefix: Lambda(2^k) and Lambda(p^j) for odd primes */
    psi[0] = 0.0;
    for (uint64_t n = 1; n <= N; n++) {
        double add = 0.0;
        if (n == 2) add = log(2.0);
        else if (n >= 3 && (n & 1) && !comp[n >> 1]) add = log((double)n);
        else if ((n & 1) == 0 && n > 2) {           /* powers of 2, n >= 4 */
            uint64_t t = n; while ((t & 1) == 0) t >>= 1;
            if (t == 1) add = log(2.0);
        }
        if (add == 0.0 && n >= 9 && (n & 1)) {      /* odd prime powers p^j, j >= 2 */
            for (uint64_t p = 3; p * p <= n; p += 2) {
                if (comp[p >> 1]) continue;
                uint64_t q = p * p;
                while (q < n) { if (q > (n - 1) / p) { q = 0; break; } q *= p; }
                if (q == n) { add = log((double)p); break; }
            }
        }
        psi[n] = psi[n - 1] + add;
    }

    printf("X,S,absS_over_X2,absS_over_X1.5,absS_over_X\n");
    for (uint64_t X = 1000; X <= N; X *= 10) {
        double S = 0.0;
        for (uint64_t m = 1; m < X; m++) S += (double)mu[m] * psi[X - m];
        printf("%llu,%.6f,%.6e,%.6f,%.6f\n", (unsigned long long)X, S,
               fabs(S) / ((double)X * (double)X),
               fabs(S) / pow((double)X, 1.5),
               fabs(S) / (double)X);
        fflush(stdout);
    }
    free(mu); free(psi); free(comp);
    return 0;
}
