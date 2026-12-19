/*
 * goldbach_verify.c — independent (non-Lean) verification ladder.
 *
 * Modes:
 *   goldbach_verify verify N   verify Goldbach for every even n <= N; report
 *                              counts, the record holder of the smallest prime
 *                              in a partition, and a Bertrand cross-check.
 *   goldbach_verify comet  M   dump "n,r,hl" for even n <= M, where r is the
 *                              number of Goldbach partitions and hl the
 *                              Hardy-Littlewood prediction
 *                              S(n) * n / (2 ln^2 n).
 *
 * The odd-only sieve keeps one composite bit per odd number.
 * This program is *evidence*, not proof: the kernel-checked statements live in
 * Goldbach/Verify.lean.  It exists to show how far the computation reaches and
 * to cross-check the Lean checker on overlapping ranges.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>

static uint64_t *bits;
static uint64_t NBITS;

static inline int isprime_odd(uint64_t i) { return i < NBITS && !((bits[i >> 6] >> (i & 63)) & 1ULL); }
static inline void mark_composite(uint64_t i) { if (i < NBITS) bits[i >> 6] |= (1ULL << (i & 63)); }

static inline int isprime(uint64_t n) {
    if (n < 2) return 0;
    if (n == 2) return 1;
    if ((n & 1) == 0) return 0;
    return isprime_odd(n >> 1);
}

static void sieve(uint64_t N) {
    NBITS = (N >> 1) + 1;
    uint64_t words = (NBITS + 63) / 64;
    bits = (uint64_t *)calloc(words, sizeof(uint64_t));
    if (!bits) { fprintf(stderr, "out of memory for sieve (N=%llu)\n", (unsigned long long)N); exit(2); }
    for (uint64_t p = 3; p * p <= N; p += 2)
        if (isprime_odd(p >> 1))
            for (uint64_t m = p * p; m <= N; m += 2 * p) mark_composite(m >> 1);
}

static double now(void) {
    struct timespec ts;
    timespec_get(&ts, TIME_UTC);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}

static const double PI2 = 0.660161815846869573927812110014555778432623360284733413319448423335;

/* Goldbach singular series for even n: 2 * PI2 * prod_{p|n, p>2} (p-1)/(p-2) */
static double singular_series(uint64_t n) {
    double s = 2.0 * PI2;
    uint64_t m = n;
    if (m % 2 == 0) m /= 2;
    for (uint64_t p = 3; p * p <= m; p += 2) {
        if (m % p == 0) {
            s *= (double)(p - 1) / (double)(p - 2);
            while (m % p == 0) m /= p;
        }
    }
    if (m > 2) s *= (double)(m - 1) / (double)(m - 2);
    return s;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s verify N | comet M\n", argv[0]); return 1; }
    uint64_t N = strtoull(argv[2], NULL, 10);
    double t0 = now();
    sieve(N);
    double t1 = now();
    printf("mode=%s N=%llu sieve_seconds=%.2f\n", argv[1], (unsigned long long)N, t1 - t0);

    if (strcmp(argv[1], "verify") == 0) {
        uint64_t checked = 0, maxmin = 0, argmax = 0;
        for (uint64_t n = 4; n <= N; n += 2) {
            uint64_t p;
            if (n == 4) p = 2;
            else {
                p = 3;
                while (p <= n / 2 && !(isprime(p) && isprime(n - p))) p += 2;
                if (p > n / 2) { printf("COUNTEREXAMPLE %llu\n", (unsigned long long)n); return 3; }
            }
            if (p > maxmin) { maxmin = p; argmax = n; }
            checked++;
        }
        double t2 = now();
        printf("verified_even=%llu max_minimal_prime=%llu at_n=%llu verify_seconds=%.2f\n",
               (unsigned long long)checked, (unsigned long long)maxmin,
               (unsigned long long)argmax, t2 - t1);

        uint64_t bmax = 0, barg = 0;
        for (uint64_t n = 2; 2 * n <= N; n++) {
            uint64_t p = (n % 2 == 1) ? n + 2 : n + 1;  /* first odd number > n */
            while (p <= 2 * n && !isprime(p)) p += 2;
            if (p > 2 * n) { printf("BERTRAND_FAIL %llu\n", (unsigned long long)n); return 4; }
            if (p - n > bmax) { bmax = p - n; barg = n; }
        }
        printf("bertrand_checked_up_to=%llu max_gap_to_next_prime=%llu at_n=%llu\n",
               (unsigned long long)(N / 2), (unsigned long long)bmax, (unsigned long long)barg);
    } else if (strcmp(argv[1], "records") == 0) {
        /* record table of the minimal Goldbach summand, cf. Oliveira e Silva et al. */
        printf("n,p_min\n");
        uint64_t maxmin = 0;
        for (uint64_t n = 4; n <= N; n += 2) {
            uint64_t p;
            if (n == 4) p = 2;
            else {
                p = 3;
                while (p <= n / 2 && !(isprime(p) && isprime(n - p))) p += 2;
                if (p > n / 2) { printf("COUNTEREXAMPLE %llu\n", (unsigned long long)n); return 3; }
            }
            if (p > maxmin) {
                maxmin = p;
                printf("%llu,%llu\n", (unsigned long long)n, (unsigned long long)p);
                fflush(stdout);
            }
        }
    } else if (strcmp(argv[1], "sums") == 0) {
        /* exact model sums T_j(X) = sum_{even n<=X} S(n) n/(2 ln^2 n) (1+2/ln n)^{j-1}, j=1,2
           via the identity S(n) = 2*C2 * prod_{p|n, p>2} (p-1)/(p-2). */
        uint64_t H = N >> 1;                     /* index i <-> n = 2(i+1) */
        float *g = (float *)malloc(H * sizeof(float));
        if (!g) { fprintf(stderr, "sums: out of memory\n"); return 2; }
        for (uint64_t i = 0; i < H; i++) g[i] = 1.0f;
        for (uint64_t p = 3; p <= N; p += 2) {
            if (!isprime_odd(p >> 1)) continue;
            float f = (float)(p - 1) / (float)(p - 2);
            for (uint64_t n = p; n <= N; n += 2 * p) g[(n >> 1) - 1] *= f;
        }
        /* 2*C2 as a product over odd primes of p(p-2)/(p-1)^2 */
        double C2x2 = 2.0;   /* S(n) = 2*Pi2 * prod_{p|n,p>2}(p-1)/(p-2) */
        for (uint64_t p = 3; p <= 100000000; p += 2) {
            if (!isprime_odd(p >> 1)) continue;
            C2x2 *= (double)p * (double)(p - 2) / ((double)(p - 1) * (double)(p - 1));
        }
        printf("X,T1,T2,U1,U2,U3,U4,U5\n");   /* U_j = sum_even S(n) n/(2 log^2 n) log^{-j} n */
        double s1 = 0.0, s2 = 0.0, u[7];
        for (int j = 0; j < 7; j++) u[j] = 0.0;
        uint64_t xnext = 100;
        for (uint64_t n = 4; n <= N; n += 2) {
            double l = log((double)n), w = (double)n / (2.0 * l * l);
            double term = C2x2 * (double)g[(n >> 1) - 1] * w;
            s1 += term;
            s2 += term * (1.0 + 2.0 / l);
            double pw = term;
            for (int j = 0; j < 7; j++) { pw /= l; u[j] += pw; }
            if (n == xnext) {
                printf("%llu,%.10e,%.10e,%.10e,%.10e,%.10e,%.10e,%.10e\n",
                       (unsigned long long)n, s1, s2, u[0], u[1], u[2], u[3], u[4]);
                fflush(stdout);
                xnext *= 10;
            }
        }
        free(g);
    } else if (strcmp(argv[1], "rn") == 0) {
        /* rn: for each even target n = 2k given by 10^k (k=2..9) print ordered count r(n) */
        printf("n,r\n");
        for (int k = 2; k <= 9; k++) {
            uint64_t n = 1;
            for (int i = 0; i < k; i++) n *= 10;
            if (n > N) break;
            uint64_t cnt = 0;
            for (uint64_t p = 3; p <= n / 2; p += 2) {
                if (!isprime_odd(p >> 1)) continue;
                uint64_t q = n - p;
                if (q >= 3 && isprime_odd(q >> 1)) cnt += 2;
            }
            printf("%llu,%llu\n", (unsigned long long)n, (unsigned long long)cnt);
            fflush(stdout);
        }
    } else if (strcmp(argv[1], "sumr") == 0) {
        /* A(X) = 1 + #{(p,q) ordered, p,q odd primes, p+q <= X}: prefix-count method */
        uint64_t M = N >> 1;
        uint32_t *pref = (uint32_t *)calloc(M + 2, sizeof(uint32_t));
        if (!pref) { fprintf(stderr, "sumr: out of memory, use N <= 1e8\n"); return 2; }
        uint64_t c = 0;
        for (uint64_t i = 1; i <= M; i++) {
            if (isprime_odd(i)) c++;
            pref[i] = (uint32_t)c;   /* odd primes <= 2i+1 */
        }
        printf("X,A,A_log2_over_X2\n");
        for (uint64_t x = 100; x <= N; x *= 10) {
            unsigned long long total = 1;   /* n = 4 = 2+2 */
            for (uint64_t p = 3; p + 3 <= x; p += 2) {
                if (!isprime_odd(p >> 1)) continue;
                uint64_t lim = x - p;              /* q <= lim */
                if (lim < 3) continue;
                total += pref[(lim - 1) >> 1];
            }
            double lx = log((double)x);
            printf("%llu,%llu,%.6f\n", (unsigned long long)x, total,
                   (double)total * lx * lx / ((double)x * (double)x));
        }
        free(pref);
    } else if (strcmp(argv[1], "comet") == 0) {
        printf("n,r,hl\n");
        for (uint64_t n = 4; n <= N; n += 2) {
            uint64_t r = 0;
            for (uint64_t p = 2; p <= n / 2; p++)
                if (isprime(p) && isprime(n - p)) r++;
            double ln = log((double)n);
            double hl = singular_series(n) * (double)n / (2.0 * ln * ln);
            printf("%llu,%llu,%.3f\n", (unsigned long long)n, (unsigned long long)r, hl);
        }
    } else { fprintf(stderr, "unknown mode\n"); return 1; }
    return 0;
}
