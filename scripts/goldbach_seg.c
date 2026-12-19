/*
 * goldbach_seg.c — segmented verification of Goldbach's conjecture.
 *
 * Memory stays at O(block) instead of O(N), so this reaches 10^11 on a laptop.
 * For each block [lo, hi] we sieve primality with the primes below sqrt(N),
 * keeping a small overlap so that q = n - p never falls outside the window.
 *
 *   goldbach_seg.c verify  N   [block]     verify every even n <= N
 *   goldbach_seg.c records N   [block]     record table of the least summand
 *   goldbach_seg.c range   LO HI [block]   verify a single range (for testing)
 *
 * Evidence, not proof.  The kernel-checked statements live in Goldbach/Verify.lean.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>

#define OVERLAP 100000ULL   /* max small prime used, plus slack */

static double now(void) {
    struct timespec ts;
    timespec_get(&ts, TIME_UTC);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}

static uint8_t *blk;         /* primality of [wlo, wlo+size) */
static uint64_t wlo, wsize;

static inline int is_p(uint64_t m) {
    if (m < 2) return 0;
    if (m == 2) return 1;
    if ((m & 1) == 0) return 0;
    if (m < wlo || m >= wlo + wsize) { fprintf(stderr, "out of window: %llu\n", (unsigned long long)m); exit(9); }
    return blk[m - wlo] == 1;
}

static uint32_t *small;      /* odd primes < OVERLAP */
static size_t nsmall;

static void make_small(void) {
    uint8_t *s = calloc(OVERLAP, 1);
    for (uint64_t i = 2; i < OVERLAP; i++) s[i] = 1;
    for (uint64_t i = 2; i * i < OVERLAP; i++)
        if (s[i]) for (uint64_t j = i * i; j < OVERLAP; j += i) s[j] = 0;
    small = malloc(sizeof(uint32_t) * (nsmall = 0, OVERLAP / 3));
    for (uint64_t i = 3; i < OVERLAP; i += 2) if (s[i]) small[nsmall++] = (uint32_t)i;
    free(s);
}

/* base primes up to sqrt(N) for the segmented sieve */
static uint32_t *base;
static size_t nbase;

static void make_base(uint64_t N) {
    uint64_t lim = (uint64_t)sqrt((double)N) + 2;
    uint8_t *s = calloc(lim + 1, 1);
    for (uint64_t i = 2; i <= lim; i++) s[i] = 1;
    for (uint64_t i = 2; i * i <= lim; i++)
        if (s[i]) for (uint64_t j = i * i; j <= lim; j += i) s[j] = 0;
    base = malloc(sizeof(uint32_t) * (nbase = 0, lim));
    for (uint64_t i = 2; i <= lim; i++) if (s[i]) base[nbase++] = (uint32_t)i;
    free(s);
}

static void sieve_block(uint64_t lo, uint64_t hi) {
    wlo = (lo > OVERLAP) ? lo - OVERLAP : 0;
    wsize = hi - wlo + 1;
    blk = realloc(blk, wsize);
    memset(blk, 1, wsize);
    if (wlo == 0) { blk[0] = 0; if (wsize > 1) blk[1] = 0; }
    for (size_t i = 0; i < nbase; i++) {
        uint64_t p = base[i], start = p * p;
        if (start < wlo) start = ((wlo + p - 1) / p) * p;
        for (uint64_t m = start; m <= hi; m += p) blk[m - wlo] = 0;
    }
}

/* least odd prime p such that n - p is prime; returns 0 if none below OVERLAP */
static uint32_t least_summand(uint64_t n) {
    for (size_t i = 0; i < nsmall; i++) {
        uint64_t p = small[i];
        if (p >= n) break;
        if (is_p(n - p)) return (uint32_t)p;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s verify|records N | range LO HI [block]\n", argv[0]); return 1; }
    const char *mode = argv[1];
    uint64_t N = 0, LO = 0, HI = 0;
    if (strcmp(mode, "range") == 0) {
        if (argc < 4) return 1;
        LO = strtoull(argv[2], NULL, 10);
        HI = strtoull(argv[3], NULL, 10);
        N = HI;
    } else {
        N = strtoull(argv[2], NULL, 10);
        LO = 4; HI = N;
    }
    uint64_t BLOCK = (argc >= 4 && strcmp(mode, "range") != 0) ? strtoull(argv[3], NULL, 10)
                    : (argc >= 5 ? strtoull(argv[4], NULL, 10) : 1000000000ULL);
    if (strcmp(mode, "range") == 0 && argc >= 5) BLOCK = strtoull(argv[4], NULL, 10);

    double t0 = now();
    make_small();
    make_base(N);
    printf("mode=%s N=%llu block=%llu base_primes=%zu small_primes=%zu\n",
           mode, (unsigned long long)N, (unsigned long long)BLOCK, nbase, nsmall);

    uint64_t checked = 0, maxmin = 0, argmax = 0;
    for (uint64_t lo = LO; lo <= HI; lo += BLOCK) {
        uint64_t hi = lo + BLOCK - 1;
        if (hi > HI) hi = HI;
        sieve_block(lo, hi);
        uint64_t start = (lo % 2 == 0) ? lo : lo + 1;
        if (start < 4) start = 4;
        for (uint64_t n = start; n <= hi; n += 2) {
            uint32_t p;
            if (n == 4) p = 2;
            else {
                p = least_summand(n);
                if (!p) { printf("NO_SMALL_WITNESS %llu\n", (unsigned long long)n); return 7; }
            }
            checked++;
            if (p > maxmin) {
                maxmin = p; argmax = n;
                if (strcmp(mode, "records") == 0) { printf("%llu,%u\n", (unsigned long long)n, p); fflush(stdout); }
            }
        }
        if (strcmp(mode, "verify") == 0) {
            fprintf(stderr, "  block [%llu,%llu] done, checked=%llu, max_min=%llu, t=%.0fs\n",
                    (unsigned long long)lo, (unsigned long long)hi,
                    (unsigned long long)checked, (unsigned long long)maxmin, now() - t0);
        }
    }
    printf("verified_even=%llu max_minimal_prime=%llu at_n=%llu total_seconds=%.1f\n",
           (unsigned long long)checked, (unsigned long long)maxmin,
           (unsigned long long)argmax, now() - t0);
    return 0;
}
