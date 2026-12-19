import Goldbach.Basic

/-!
# A computable primality test, proved correct

`isPrimeBool n` is trial division: it searches for a divisor `d` with
`2 ≤ d < n`.  The main theorem, `isPrimeBool_spec`, states that this Boolean
test decides the mathematical predicate `IsPrime`.  This is the bridge that
lets *kernel evaluation* (`decide`) certify statements about primes.
-/

namespace Goldbach

/-- `hasProperDivisor n` : some `d` with `2 ≤ d < n` divides `n`. -/
def hasProperDivisor (n : Nat) : Bool := existsFrom 2 (n - 2) (fun d => n % d == 0)

/-- Boolean trial-division primality test. -/
def isPrimeBool (n : Nat) : Bool := if 2 ≤ n then !hasProperDivisor n else false

/-- Exact characterisation of the divisor search. -/
theorem hasProperDivisor_spec (n : Nat) :
    hasProperDivisor n = true ↔ ∃ d, 2 ≤ d ∧ d < n ∧ n % d = 0 := by
  unfold hasProperDivisor
  rw [existsFrom_iff]
  constructor
  · rintro ⟨d, h1, h2, h3⟩
    exact ⟨d, h1, by omega, by simpa using h3⟩
  · rintro ⟨d, h1, h2, h3⟩
    exact ⟨d, h1, by omega, by simp [h3]⟩

/-- The divisor search fails exactly when `n` has no proper divisor. -/
theorem hasProperDivisor_false (n : Nat) :
    hasProperDivisor n = false ↔ ¬ ∃ d, 2 ≤ d ∧ d < n ∧ n % d = 0 := by
  constructor
  · intro h hex
    rw [(hasProperDivisor_spec n).mpr hex] at h
    exact (by decide : ¬ ((true : Bool) = false)) h
  · intro h
    cases hb : hasProperDivisor n with
    | false => rfl
    | true => exact absurd ((hasProperDivisor_spec n).mp hb) h

/-- **Correctness of the primality test.** -/
theorem isPrimeBool_spec (n : Nat) : isPrimeBool n = true ↔ IsPrime n := by
  unfold isPrimeBool
  by_cases h2 : 2 ≤ n
  · rw [if_pos h2]
    cases hd : hasProperDivisor n with
    | true =>
      -- the test returns `false`, and indeed `n` is not prime
      rw [hd]
      constructor
      · intro h; exact (by decide : ¬ ((!true : Bool) = true)) h
      · intro hp
        obtain ⟨d, hd2, hdn, hmod⟩ := (hasProperDivisor_spec n).mp hd
        have hle := (isPrime_iff.mp hp).2 d hd2 (Nat.dvd_of_mod_eq_zero hmod)
        omega
    | false =>
      -- the test returns `true`; `n` is prime because it has no proper divisor
      rw [hd]
      constructor
      · intro _
        refine isPrime_iff.mpr ⟨h2, ?_⟩
        intro m hm2 hmdvd
        by_contra hmp
        exact (hasProperDivisor_false n).mp hd ⟨m, hm2, by omega, Nat.mod_eq_zero_of_dvd hmdvd⟩
      · intro _
        rfl
  · rw [if_neg h2]
    constructor
    · intro h; exact (by decide : ¬ ((false : Bool) = true)) h
    · intro hp; exact absurd hp.1 h2

theorem isPrimeBool_eq_true {n : Nat} : isPrimeBool n = true → IsPrime n :=
  (isPrimeBool_spec n).mp

theorem IsPrime.isPrimeBool_eq_true {n : Nat} (h : IsPrime n) : isPrimeBool n = true :=
  (isPrimeBool_spec n).mpr h

end Goldbach
