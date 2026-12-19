import Goldbach.Bertrand

/-!
# From Bertrand's postulate to sums of `O(log n)` primes

This is the classical elementary consequence of Bertrand's postulate: *every*
`n ≥ 2` is a sum of at most `2 log₂ n + 4` primes (a baby version of
Schnirelmann's theorem, which replaces `O(log n)` by `O(1)`).

The mathematical content is the greedy argument, and it has one genuine trap:
choosing the prime `p` in `(n/2, n]` supplied by Bertrand can leave the
remainder `n - p = 1` (when `p = n - 1`).  `even_step` deals with this by
applying Bertrand a *second time* one step lower, which either produces a
prime `p` with `n/2 < p ≤ n - 2`, or shows that `n` itself is already a sum of
two primes (in the case where that lower prime is exactly `n/2`).
-/

namespace Goldbach

/-- **Step lemma.**  For even `n ≥ 8`, either `n` is a sum of two primes, or there
is a prime `p` with `2 * p > n` and `p + 2 ≤ n`; in the second case
`r = n - p` satisfies `2 ≤ r` and `2 * r < n`. -/
theorem even_step (hB : BertrandPostulate) {n : Nat} (h8 : 8 ≤ n) (he : IsEven n) :
    IsGoldbach n ∨ ∃ p : Nat, IsPrime p ∧ n < 2 * p ∧ p + 2 ≤ n := by
  have hm2 : 2 ≤ n / 2 := by omega
  obtain ⟨p, hpp, hmp, hpm⟩ := hB (n / 2) hm2
  have hpn : p ≤ n := by omega
  by_cases hcase : p + 2 ≤ n
  · exact Or.inr ⟨p, hpp, by omega, hcase⟩
  · have hpge : n - 1 ≤ p := by omega
    rcases Nat.lt_or_eq_of_le hpge with hlt | heq
    · -- n - 1 < p ≤ n, so p = n; but n is even and at least 8, so not prime
      exfalso
      have hpeq : p = n := by omega
      have h2dvd : 2 ∣ n := ⟨n / 2, by omega⟩
      have hle2 : n ≤ 2 := (isPrime_iff.mp (hpeq ▸ hpp)).2 2 (by decide) h2dvd
      omega
    · -- p = n - 1: apply Bertrand one step lower
      have hm' : 2 ≤ n / 2 - 1 := by omega
      obtain ⟨q, hqq, hmq, hqm⟩ := hB (n / 2 - 1) hm'
      have hqle : q + 2 ≤ n := by omega
      rcases Nat.lt_or_ge n (2 * q) with h2q | h2q
      · exact Or.inr ⟨q, hqq, h2q, hqle⟩
      · -- 2 * q ≤ n and q > n/2 - 1, with n even: hence n = q + q
        have hnear : n - 2 < 2 * q := by omega
        have htwo : 2 * q = n := by omega
        exact Or.inl ⟨q, q, hqq, hqq, by omega⟩

/-- Auxiliary power identity: `2 ^ k = 2 ^ (k - 1) * 2` for `k ≥ 1`. -/
theorem two_pow_eq (k : Nat) (hk : 1 ≤ k) : 2 ^ k = 2 ^ (k - 1) * 2 := by
  have h : k = (k - 1) + 1 := by omega
  rw [h, Nat.pow_succ]

/-- **Every `n ≥ 2` below `2^k` is a sum of at most `2k + 4` primes**, assuming
Bertrand's postulate. -/
theorem decomp_of_bertrand (hB : BertrandPostulate) :
    ∀ n : Nat, 2 ≤ n → ∀ k : Nat, n < 2 ^ k →
      ∃ l : List Nat, (∀ p ∈ l, IsPrime p) ∧ l.sum = n ∧ l.length ≤ 2 * k + 4 := by
  intro n
  refine Nat.strong_induction_on n ?_
  · intro n ih hn k hk
    have hk2 : 2 ≤ k := by
      rcases Nat.lt_or_ge k 2 with h | h
      · have hkle : 2 ^ k ≤ 2 := by
          rcases Nat.lt_or_ge k 1 with h0 | h1
          · have : k = 0 := by omega
            subst this
            decide
          · have : k = 1 := by omega
            subst this
            decide
        omega
      · exact h
    have hpow : 2 ^ k = 2 ^ (k - 1) * 2 := two_pow_eq k (by omega)
    rcases Nat.lt_or_ge n 8 with hsmall | hbig
    · -- small cases, checked by hand
      have hcases : n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 ∨ n = 7 := by omega
      rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl
      · exact ⟨[2], by simp [isPrime_two], by simp, by simp; omega⟩
      · exact ⟨[3], by simp [isPrime_three], by simp, by simp; omega⟩
      · exact ⟨[2, 2], by simp [isPrime_two], by simp, by simp; omega⟩
      · exact ⟨[2, 3], by simp [isPrime_two, isPrime_three], by simp, by simp; omega⟩
      · exact ⟨[3, 3], by simp [isPrime_three], by simp, by simp; omega⟩
      · exact ⟨[2, 2, 3], by simp [isPrime_two, isPrime_three], by simp, by simp; omega⟩
    · by_cases heven : n % 2 = 0
      · -- even case
        rcases even_step hB hbig heven with hg | ⟨p, hpp, h2p, hp2⟩
        · obtain ⟨p, q, hpp, hqq, hsum⟩ := hg
          exact ⟨[p, q], by simp [hpp, hqq], by simp, by simp; omega⟩
        · have hr2 : 2 ≤ n - p := by omega
          have hrlt : n - p < n := by omega
          have hrk : n - p < 2 ^ (k - 1) := by omega
          obtain ⟨l', hl'p, hl'sum, hl'len⟩ := ih (n - p) hrlt hr2 (k - 1) hrk
          refine ⟨p :: l', ?_, ?_, ?_⟩
          · simp [hpp, hl'p]
          · simp only [List.sum_cons, hl'sum]; omega
          · simp only [List.length_cons]; omega
      · -- odd case: peel off 3
        have hodd : n % 2 = 1 := by omega
        rcases Nat.lt_or_ge n 11 with h9 | h11
        · have : n = 9 := by omega
          subst this
          exact ⟨[2, 2, 2, 3], by simp [isPrime_two, isPrime_three], by simp, by simp; omega⟩
        · have hm8 : 8 ≤ n - 3 := by omega
          have hme : IsEven (n - 3) := by show (n - 3) % 2 = 0; omega
          rcases even_step hB hm8 hme with hg | ⟨p, hpp, h2p, hp2⟩
          · obtain ⟨p, q, hpp, hqq, hsum⟩ := hg
            exact ⟨[3, p, q], by simp [isPrime_three, hpp, hqq], by simp, by simp; omega⟩
          · have hr2 : 2 ≤ n - 3 - p := by omega
            have hrlt : n - 3 - p < n := by omega
            have hrk : n - 3 - p < 2 ^ (k - 1) := by omega
            obtain ⟨l', hl'p, hl'sum, hl'len⟩ := ih (n - 3 - p) hrlt hr2 (k - 1) hrk
            refine ⟨3 :: p :: l', ?_, ?_, ?_⟩
            · simp [isPrime_three, hpp, hl'p]
            · simp only [List.sum_cons, hl'sum]; omega
            · simp only [List.length_cons]; omega

/-- Corollary in the form "a sum of `O(log n)` primes", with the logarithm made
explicit through `n < 2 ^ k`. -/
theorem sum_of_primes_log (hB : BertrandPostulate) {n k : Nat} (hn : 2 ≤ n) (hk : n < 2 ^ k) :
    ∃ l : List Nat, (∀ p ∈ l, IsPrime p) ∧ l.sum = n ∧ l.length ≤ 2 * k + 4 :=
  decomp_of_bertrand hB n hn k hk

end Goldbach
