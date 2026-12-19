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
      constructor
      · intro h; exact absurd h (by decide)
      · intro hp
        obtain ⟨d, hd2, hdn, hmod⟩ := (hasProperDivisor_spec n).mp hd
        have hle := (isPrime_iff.mp hp).2 d hd2 (Nat.dvd_of_mod_eq_zero hmod)
        omega
    | false =>
      -- the test returns `true`; `n` is prime because it has no proper divisor
      constructor
      · intro _
        refine isPrime_iff.mpr ⟨h2, ?_⟩
        intro m hm2 hmdvd
        apply Classical.byContradiction
        intro hmp
        exact (hasProperDivisor_false n).mp hd ⟨m, hm2, by omega, Nat.mod_eq_zero_of_dvd hmdvd⟩
      · intro _
        rfl
  · rw [if_neg h2]
    constructor
    · intro h; exact absurd h (by decide)
    · intro hp; exact absurd hp.1 h2

theorem isPrimeBool_eq_true {n : Nat} : isPrimeBool n = true → IsPrime n :=
  (isPrimeBool_spec n).mp

theorem IsPrime.isPrimeBool_eq_true {n : Nat} (h : IsPrime n) : isPrimeBool n = true :=
  (isPrimeBool_spec n).mpr h

/-! ## A trial-division test cut off at `T` (fast kernel evaluation)

`isPrimeBool` searches for a divisor all the way up to `n`, which costs `O(n)`
kernel reduction steps per primality test.  For kernel *evaluation* that is the
bottleneck, so we add a second test that only divides up to a bound `T`; it is
correct for every `n ≤ T * T` (a composite `n` always has a divisor `≤ √n ≤ T`).
The two tests agree wherever both apply, but the bounded one is `√n` times
cheaper, which is what makes the large verified tiers possible. -/

/-- Some `d` with `2 ≤ d ≤ T`, `d ≤ n - 1` and `d ∣ n`. -/
def hasDivisorUpTo (n T : Nat) : Bool :=
  existsFrom 2 (Nat.min T (n - 1) - 1) (fun d => n % d == 0)

theorem hasDivisorUpTo_spec {n T : Nat} :
    hasDivisorUpTo n T = true ↔ ∃ d : Nat, 2 ≤ d ∧ d ≤ T ∧ d ≤ n - 1 ∧ n % d = 0 := by
  unfold hasDivisorUpTo
  rw [existsFrom_iff]
  constructor
  · rintro ⟨d, h1, h2, h3⟩
    have hle : d ≤ Nat.min T (n - 1) := by omega
    obtain ⟨ha, hb⟩ := Nat.le_min.mp hle
    exact ⟨d, h1, ha, hb, by simpa using h3⟩
  · rintro ⟨d, h1, h2, h3, h4⟩
    refine ⟨d, h1, ?_, by simp [h4]⟩
    have hle : d ≤ Nat.min T (n - 1) := Nat.le_min.mpr ⟨h2, h3⟩
    omega

/-- Primality by trial division up to `T`; correct for `n ≤ T * T`. -/
def isPrimeFast (T n : Nat) : Bool := if 2 ≤ n then !hasDivisorUpTo n T else false

theorem isPrimeFast_spec {n T : Nat} (hT : n ≤ T * T) (h2 : 2 ≤ n) :
    isPrimeFast T n = true ↔ IsPrime n := by
  unfold isPrimeFast
  rw [if_pos h2]
  have hno : hasDivisorUpTo n T = true ↔
      ∃ d : Nat, 2 ≤ d ∧ d ≤ T ∧ d ≤ n - 1 ∧ n % d = 0 := hasDivisorUpTo_spec
  constructor
  · intro h
    have hnf : ¬ (hasDivisorUpTo n T = true) := by
      simpa [Bool.not_eq_true] using h
    have hnd : hasDivisorUpTo n T = false := by
      cases hb : hasDivisorUpTo n T with
      | false => rfl
      | true => exact absurd hb hnf
    refine ⟨h2, ?_⟩
    intro m hm
    by_cases hm1 : m = 1
    · exact Or.inl hm1
    · refine Or.inr ?_
      have hm2 : 2 ≤ m := by
        rcases Nat.eq_zero_or_pos m with h0 | hpos
        · subst h0
          have := Nat.eq_zero_of_zero_dvd hm
          omega
        · omega
      have hmle : m ≤ n := Nat.le_of_dvd (by omega) hm
      by_cases hmn : m = n
      · exact hmn
      · exfalso
        have hmlt : m < n := by omega
        have hmT : m ≤ T := by
          rcases Nat.lt_or_ge T m with hgt | hle
          · obtain ⟨e, he⟩ : ∃ e, n = m * e := hm
            have hepos : 0 < e := by
              rcases Nat.eq_zero_or_pos e with h0 | hpos
              · subst h0
                omega
              · exact hpos
            have heT : e ≤ T := by
              have h1 : (T + 1) * e ≤ m * e := Nat.mul_le_mul_right e (by omega)
              rw [← he] at h1
              have h2' : (T + 1) * e ≤ (T + 1) * T := by
                have h3 : T * T ≤ T * (T + 1) := Nat.mul_le_mul_left T (by omega)
                have h4 : T * (T + 1) = (T + 1) * T := Nat.mul_comm T (T + 1)
                omega
              exact Nat.le_of_mul_le_mul_left h2' (by omega)
            have he2 : 2 ≤ e := by
              rcases Nat.lt_or_ge e 2 with hlt | hge
              · have he1 : e = 1 := by omega
                subst he1
                omega
              · exact hge
            have helt : e ≤ n - 1 := by
              have h2e : 2 * e ≤ n := by
                rw [he]
                exact Nat.mul_le_mul_right e hm2
              have hlt2 : e < 2 * e := by omega
              have : e < n := Nat.lt_of_lt_of_le hlt2 h2e
              omega
            have hmem : ∃ d : Nat, 2 ≤ d ∧ d ≤ T ∧ d ≤ n - 1 ∧ n % d = 0 :=
              ⟨e, he2, heT, helt, Nat.mod_eq_zero_of_dvd ⟨m, by rw [he, Nat.mul_comm]⟩⟩
            rw [hno.mpr hmem] at hnd
            exact absurd hnd (by decide)
          · exact hle
        have hmem : ∃ d : Nat, 2 ≤ d ∧ d ≤ T ∧ d ≤ n - 1 ∧ n % d = 0 :=
          ⟨m, hm2, hmT, by omega, Nat.mod_eq_zero_of_dvd hm⟩
        rw [hno.mpr hmem] at hnd
        exact absurd hnd (by decide)
  · intro hp
    have hne : hasDivisorUpTo n T ≠ true := by
      intro htrue
      obtain ⟨d, hd2, hdT, hdn, hdvd⟩ := hno.mp htrue
      rcases hp.2 d (Nat.dvd_of_mod_eq_zero hdvd) with h1 | hdn'
      · omega
      · omega
    cases hb : hasDivisorUpTo n T with
    | false => rfl
    | true => exact absurd hb hne

end Goldbach
