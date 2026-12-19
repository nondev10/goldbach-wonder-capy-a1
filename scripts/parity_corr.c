/* parity_corr.c — measure the Mobius-twisted correlation that Huang-Li (arXiv:2005.03811)
 * show to be equivalent to the Hardy-Littlewood asymptotic for even N:
 *
 *     F(N) = sum_{n<N} Lambda(n) mu(N-n)   and   r~(N) ~ S(N) N  <=>  F(N) = o(N).
 *
 * We compute F(N) exactly for N = 10^k and report F(N)/N and |F(N)|/sqrt(N).
 * mu is built by the standard sign-flip sieve (mu[n] in {-1,0,1}); primes come from a
 * compact odd-only sieve so the same binary can go to 1e9.
 *
 * build: gcc -O3 -march=native -o parity_corr.exe parity_corr.c -lm
 * use:   ./parity_corr.exe 1000000000
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

static uint8_t *comp;   /* comp[i] refers to odd number 2i+1 */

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
    uint64_t N = (argc > 1) ? strtoull(argv[1], NULL, 10) : 100000000ULL;
    if (N < 1000) N = 1000;
    sieve_odd(N);
    int8_t *mu = (int8_t *)malloc(N + 1);
    if (!mu) { fprintf(stderr, "no memory for mu\n"); return 2; }
    memset(mu, 1, N + 1);          /* mu[m] = 1 provisionally for all m >= 1 */
    for (uint64_t m = 2; m <= N; m += 2) mu[m] = (int8_t)(-mu[m]);      /* p = 2 */
    for (uint64_t p = 3; p <= N; p += 2) {
        if (comp[p >> 1]) continue;
        for (uint64_t m = p; m <= N; m += p) mu[m] = (int8_t)(-mu[m]);
    }
    for (uint64_t m = 4; m <= N; m += 4) mu[m] = 0;                     /* 2^2 | m */
    for (uint64_t p = 3; p <= N / p; p += 2) {
        if (comp[p >> 1]) continue;
        uint64_t p2 = p * p;
        for (uint64_t m = p2; m <= N; m += p2) mu[m] = 0;
    }

    printf("N,F,absF_over_N,absF_over_sqrtN\n");
    for (uint64_t X = 1000; X <= N; X *= 10) {
        double F = 0.0;
        F += log(2.0) * (double)mu[X - 2];                 /* n = 2 */
        for (uint64_t p = 3; p < X; p += 2) {              /* n = odd prime powers */
            if (comp[p >> 1]) continue;
            double lp = log((double)p);
            uint64_t q = p;
            while (q < X) {
                F += lp * (double)mu[X - q];
                if (q > (X - 1) / p) break;
                q *= p;
            }
        }
        printf("%llu,%.6f,%.6e,%.6f\n", (unsigned long long)X, F,
               fabs(F) / (double)X, fabs(F) / sqrt((double)X));
        fflush(stdout);
    }
    free(mu); free(comp);
    return 0;
}
