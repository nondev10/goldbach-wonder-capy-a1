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
def isPrimeBool (n : Nat) : Bool := decide (2 ≤ n) && !hasProperDivisor n

theorem hasProperDivisor_spec (n : Nat) :
    hasProperDivisor n = true ↔ ∃ d, 2 ≤ d ∧ d < n ∧ n % d = 0 := by
  unfold hasProperDivisor
  rw [existsFrom_iff]
  constructor
  · rintro ⟨d, h1, h2, h3⟩
    exact ⟨d, h1, by omega, by simpa using h3⟩
  · rintro ⟨d, h1, h2, h3⟩
    exact ⟨d, h1, by omega, by simp [h3]⟩

/-- **Correctness of the primality test.** -/
theorem isPrimeBool_spec (n : Nat) : isPrimeBool n = true ↔ IsPrime n := by
  unfold isPrimeBool
  rw [Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true, hasProperDivisor_spec,
    not_exists]
  constructor
  · rintro ⟨h2, hnd⟩
    refine isPrime_iff.mpr ⟨h2, ?_⟩
    intro m hm2 hmdvd
    by_contra hmp
    have hmle : m ≤ n := Nat.le_of_dvd (by omega) hmdvd
    exact hnd m hm2 (by omega) (Nat.mod_eq_zero_of_dvd hmdvd)
  · intro hp
    refine ⟨hp.1, ?_⟩
    rintro d hd2 hdn hmod
    have hdvd : d ∣ n := Nat.dvd_of_mod_eq_zero hmod
    have := (isPrime_iff.mp hp).2 d hd2 hdvd
    omega

theorem isPrimeBool_eq_true {n : Nat} : isPrimeBool n = true → IsPrime n :=
  (isPrimeBool_spec n).mp

theorem IsPrime.isPrimeBool_eq_true {n : Nat} (h : IsPrime n) : isPrimeBool n = true :=
  (isPrimeBool_spec n).mpr h

end Goldbach
