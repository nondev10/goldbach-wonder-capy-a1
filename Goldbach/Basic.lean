import Goldbach.Util

/-!
# Goldbach's conjecture: statements and elementary reductions

This file fixes notation and proves the standard logical reductions between
the strong (binary), the ternary (weak), and the "few primes" formulations of
Goldbach's problem.  Everything is stated for `Nat` with no analytic input.

Nothing here decides the conjecture: the content is (i) the precise statements,
(ii) equivalences that are used later by the verified computation, and
(iii) consequences such as *binary Goldbach implies ternary Goldbach*.
-/

namespace Goldbach

/-! ## Definitions -/

/-- `IsPrime p` : the only divisors of `p` are `1` and `p`, and `p ≥ 2`. -/
def IsPrime (p : Nat) : Prop := 2 ≤ p ∧ ∀ m : Nat, m ∣ p → m = 1 ∨ m = p

/-- `IsEven n` : `n` is divisible by `2`. -/
def IsEven (n : Nat) : Prop := n % 2 = 0

/-- `IsGoldbach n` : `n` is a sum of two primes. -/
def IsGoldbach (n : Nat) : Prop := ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ p + q = n

/-- `IsThreePrimes n` : `n` is a sum of three primes. -/
def IsThreePrimes (n : Nat) : Prop :=
  ∃ p q r : Nat, IsPrime p ∧ IsPrime q ∧ IsPrime r ∧ p + q + r = n

/-- **Strong (binary) Goldbach conjecture**: every even `n ≥ 4` is a sum of two primes. -/
def Conjecture : Prop := ∀ n : Nat, IsEven n → 4 ≤ n → IsGoldbach n

/-- **Ternary (weak, odd) Goldbach conjecture**: every odd `n ≥ 7` is a sum of three primes. -/
def TernaryConjecture : Prop := ∀ n : Nat, 7 ≤ n → n % 2 = 1 → IsThreePrimes n

/-! ## Elementary facts about primality -/

/-- Reformulation of primality that is convenient for computation-oriented proofs. -/
theorem isPrime_iff {p : Nat} :
    IsPrime p ↔ 2 ≤ p ∧ ∀ m : Nat, 2 ≤ m → m ∣ p → p ≤ m := by
  constructor
  · rintro ⟨h2, h⟩ m hm2 hdvd
    rcases h m hdvd with h1 | hp
    · omega
    · omega
  · rintro ⟨h2, h⟩
    refine ⟨h2, ?_⟩
    intro m hdvd
    by_cases hm2 : 2 ≤ m
    · have hmle : m ≤ p := Nat.le_of_dvd (by omega) hdvd
      have := h m hm2 hdvd
      omega
    · omega

theorem isPrime_two : IsPrime 2 := by
  rw [isPrime_iff]
  refine ⟨by decide, ?_⟩
  intro m hm2 hdvd
  have := Nat.le_of_dvd (by decide) hdvd
  omega

theorem isPrime_three : IsPrime 3 := by
  rw [isPrime_iff]
  refine ⟨by decide, ?_⟩
  intro m hm2 hdvd
  have := Nat.le_of_dvd (by decide) hdvd
  omega

theorem isPrime_five : IsPrime 5 := by
  rw [isPrime_iff]
  refine ⟨by decide, ?_⟩
  intro m hm2 hdvd
  have := Nat.le_of_dvd (by decide) hdvd
  omega

theorem isPrime_seven : IsPrime 7 := by
  rw [isPrime_iff]
  refine ⟨by decide, ?_⟩
  intro m hm2 hdvd
  have := Nat.le_of_dvd (by decide) hdvd
  omega

/-- A prime is at least `2`. -/
theorem IsPrime.two_le {p : Nat} (h : IsPrime p) : 2 ≤ p := h.1

/-- A sum of two primes is at least `4`. -/
theorem IsGoldbach.ge {n : Nat} (h : IsGoldbach n) : 4 ≤ n := by
  obtain ⟨p, q, hp, hq, rfl⟩ := h
  have h1 := hp.1
  have h2 := hq.1
  omega

/-! ## Symmetries of the partition predicate -/

/-- A Goldbach partition can always be written in sorted order. -/
theorem isGoldbach_iff_ordered (n : Nat) :
    IsGoldbach n ↔ ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ p ≤ q ∧ p + q = n := by
  constructor
  · rintro ⟨p, q, hp, hq, hsum⟩
    rcases Nat.le_total p q with hle | hle
    · exact ⟨p, q, hp, hq, hle, hsum⟩
    · exact ⟨q, p, hq, hp, hle, by omega⟩
  · rintro ⟨p, q, hp, hq, _, hsum⟩
    exact ⟨p, q, hp, hq, hsum⟩

/-- A Goldbach partition can always be chosen with the smaller prime at most `n / 2`. -/
theorem isGoldbach_iff_half (n : Nat) :
    IsGoldbach n ↔ ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ 2 * p ≤ n ∧ p + q = n := by
  constructor
  · rintro ⟨p, q, hp, hq, hsum⟩
    rcases Nat.le_total p q with hle | hle
    · exact ⟨p, q, hp, hq, by omega, hsum⟩
    · exact ⟨q, p, hq, hp, by omega, by omega⟩
  · rintro ⟨p, q, hp, hq, _, hsum⟩
    exact ⟨p, q, hp, hq, hsum⟩

/-! ## Reductions between the formulations -/

/-- Strong Goldbach, indexed by half the even number. -/
theorem conjecture_iff_two_mul :
    Conjecture ↔ ∀ m : Nat, 2 ≤ m → IsGoldbach (2 * m) := by
  constructor
  · intro h m hm
    have he : IsEven (2 * m) := by show (2 * m) % 2 = 0; omega
    exact h (2 * m) he (by omega)
  · intro h n hn h4
    have hn' : n = 2 * (n / 2) := by omega
    rw [hn']
    exact h (n / 2) (by omega)

/-- **Binary Goldbach implies ternary Goldbach**: `n` odd, `n ≥ 7`, so `n - 3` is even
and at least `4`, and `n = 3 + p + q`. -/
theorem conjecture_imp_ternary (h : Conjecture) : TernaryConjecture := by
  intro n hn7 hodd
  have he : IsEven (n - 3) := by show (n - 3) % 2 = 0; omega
  have h4 : 4 ≤ n - 3 := by omega
  obtain ⟨p, q, hp, hq, hsum⟩ := h (n - 3) he h4
  exact ⟨3, p, q, isPrime_three, hp, hq, by omega⟩

/-- Goldbach's conjecture implies that every `n ≥ 2` is a sum of at most three primes. -/
theorem conjecture_imp_atMostThree (h : Conjecture) (n : Nat) (hn : 2 ≤ n) :
    ∃ l : List Nat, (∀ p ∈ l, IsPrime p) ∧ l.length ≤ 3 ∧ l.sum = n := by
  rcases Nat.lt_or_ge n 4 with hlt | hge
  · rcases Nat.lt_or_ge n 3 with h2 | h3
    · have : n = 2 := by omega
      subst this
      exact ⟨[2], by simp [isPrime_two], by simp, by simp⟩
    · have : n = 3 := by omega
      subst this
      exact ⟨[3], by simp [isPrime_three], by simp, by simp⟩
  · by_cases heven : IsEven n
    · obtain ⟨p, q, hp, hq, hsum⟩ := h n heven hge
      exact ⟨[p, q], by simp [hp, hq, hsum], by simp, by omega⟩
    · have hodd : n % 2 = 1 := by omega
      rcases Nat.lt_or_ge n 6 with h5 | h7
      · have : n = 5 := by omega
        subst this
        exact ⟨[2, 3], by simp [isPrime_two, isPrime_three], by simp, by simp⟩
      · have he : IsEven (n - 3) := by show (n - 3) % 2 = 0; omega
        have h4 : 4 ≤ n - 3 := by omega
        obtain ⟨p, q, hp, hq, hsum⟩ := h (n - 3) he h4
        exact ⟨[3, p, q], by simp [isPrime_three, hp, hq], by simp, by omega⟩

/-- **The gap between three summands and two.**  A Goldbach partition of an even
`n` is the same thing as a ternary representation of `n + 3` in which one
summand is `3`.  Since the ternary conjecture is a theorem (Vinogradov 1937,
Helfgott 2013), this isolates the whole difficulty of the binary conjecture: it
is the *one-constraint slice* of a statement whose total count is already
known to be large. -/
theorem isGoldbach_iff_constrained_ternary (n : Nat) :
    IsGoldbach n ↔ ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ p + q + 3 = n + 3 := by
  constructor
  · rintro ⟨p, q, hp, hq, hsum⟩
    exact ⟨p, q, hp, hq, by omega⟩
  · rintro ⟨p, q, hp, hq, hsum⟩
    exact ⟨p, q, hp, hq, by omega⟩

/-! ## Minimal counterexamples -/

/-- If Goldbach fails, there is a least counterexample: every smaller even number
is a sum of two primes.  This is the starting point of every inductive
(and every computational) attack on the problem. -/
theorem exists_min_counterexample (h : ¬ Conjecture) :
    ∃ n : Nat, IsEven n ∧ 4 ≤ n ∧ ¬ IsGoldbach n ∧
      ∀ m : Nat, m < n → IsEven m → 4 ≤ m → IsGoldbach m := by
  classical
  unfold Conjecture at h
  push_neg at h
  obtain ⟨n₀, h0e, h04, h0bad⟩ := h
  obtain ⟨n₁, ⟨hn₁e, hn₁4, hn₁bad⟩⟩ :
      ∃ n₁, (IsEven n₁ ∧ 4 ≤ n₁) ∧ ¬ IsGoldbach n₁ := ⟨n₀, ⟨h0e, h04⟩, h0bad⟩
  let P : Nat → Prop := fun n => IsEven n ∧ 4 ≤ n ∧ ¬ IsGoldbach n
  have hex : ∃ n, P n := ⟨n₁, hn₁e, hn₁4, hn₁bad⟩
  have hP := Nat.find_spec hex
  exact ⟨Nat.find hex, hP.1, hP.2.1, hP.2.2, fun m hmn hme hm4 hmg =>
    Nat.find_min hex hmn ⟨hme, hm4, hmg⟩⟩

end Goldbach
