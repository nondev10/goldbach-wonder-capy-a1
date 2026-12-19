import Goldbach.Sieve

/-!
# A verified checker for finite Goldbach verification

`checkRange N B = true` means: every even `n` with `4 ≤ n ≤ N` has a Goldbach
partition `n = p + q` with `p < B`.

`goldbach_of_check` turns that Boolean fact into a theorem about `IsGoldbach`,
so that the only thing left for a concrete range is a single kernel evaluation
of `checkRange N B`.  No external certificate, no `native_decide`, no axioms.
-/

namespace Goldbach

/-- `hasWitness n B` : some `p` with `2 ≤ p < B` has `p` and `n - p` prime. -/
def hasWitness (n B : Nat) : Bool :=
  existsFrom 2 (B - 2) (fun p => isPrimeBool p && isPrimeBool (n - p) && decide (p ≤ n))

/-- **Soundness of the witness search.** -/
theorem hasWitness_spec {n B : Nat} (h : hasWitness n B = true) :
    ∃ p, p < B ∧ IsPrime p ∧ IsPrime (n - p) ∧ p + (n - p) = n := by
  obtain ⟨p, h2, hlt, hf⟩ := existsFrom_spec 2 (B - 2) _ h
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hf
  obtain ⟨⟨hpp, hpq⟩, hle⟩ := hf
  exact ⟨p, by omega, isPrimeBool_eq_true hpp, isPrimeBool_eq_true hpq, by omega⟩

/-- Fuel-driven scan: check `n = 2 * lo, 2 * lo + 2, …` for `fuel` steps. -/
def checkFuel (B : Nat) (lo : Nat) : Nat → Bool
  | 0 => true
  | fuel + 1 => hasWitness (2 * lo) B && checkFuel B (lo + 1) fuel

/-- **Soundness of the scan.** -/
theorem checkFuel_spec (B : Nat) : ∀ (fuel lo k : Nat), k < fuel →
    checkFuel B lo fuel = true → hasWitness (2 * (lo + k)) B = true := by
  intro fuel
  induction fuel with
  | zero => intro lo k hk _; omega
  | succ n ih =>
    intro lo k hk h
    simp only [checkFuel, Bool.and_eq_true] at h
    obtain ⟨h0, hrest⟩ := h
    cases k with
    | zero => simpa using h0
    | succ j =>
      have hj : j < n := by omega
      have := ih (lo + 1) j hj hrest
      simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using this

/-- Check Goldbach with small prime bound `B` for all even `n` in `[4, N]`. -/
def checkRange (N B : Nat) : Bool := checkFuel B 2 (N / 2)

/-- **Verified finite Goldbach theorem.**  If the checker succeeds, then every even
`n ≤ N` is a sum of two primes. -/
theorem goldbach_of_check {N B : Nat} (h : checkRange N B = true) :
    ∀ n : Nat, n ≤ N → IsEven n → 4 ≤ n → IsGoldbach n := by
  intro n hn he h4
  have hn2 : n % 2 = 0 := he
  have hfuel : n / 2 - 2 < N / 2 := by omega
  have hw : hasWitness (2 * ((2 : Nat) + (n / 2 - 2))) B = true :=
    checkFuel_spec B (N / 2) 2 (n / 2 - 2) hfuel h
  have hsplit : 2 * ((2 : Nat) + (n / 2 - 2)) = n := by omega
  rw [hsplit] at hw
  obtain ⟨p, _, hpp, hpq, hsum⟩ := hasWitness_spec hw
  exact ⟨p, n - p, hpp, hpq, hsum⟩

/-- The same statement, with the additional information that the smaller prime
can be taken below the search bound `B`. -/
theorem goldbach_of_check_with_bound {N B : Nat} (h : checkRange N B = true) :
    ∀ n : Nat, n ≤ N → IsEven n → 4 ≤ n →
      ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ p + q = n ∧ p < B := by
  intro n hn he h4
  have hn2 : n % 2 = 0 := he
  have hfuel : n / 2 - 2 < N / 2 := by omega
  have hw : hasWitness (2 * ((2 : Nat) + (n / 2 - 2))) B = true :=
    checkFuel_spec B (N / 2) 2 (n / 2 - 2) hfuel h
  have hsplit : 2 * ((2 : Nat) + (n / 2 - 2)) = n := by omega
  rw [hsplit] at hw
  obtain ⟨p, hpB, hpp, hpq, hsum⟩ := hasWitness_spec hw
  exact ⟨p, n - p, hpp, hpq, hsum, hpB⟩

/-! ## Fast variant: witness search with trial division bounded by `T`

`isPrimeFast` replaces the `O(n)` trial division of `isPrimeBool` by `O(√n)`
divisions, which is what makes the large kernel-evaluated tiers feasible.  The
price is one side condition: `n ≤ T * T` for every number whose primality is
tested, which for a range `[4, N]` and witness bound `B ≤ N` means `N ≤ T * T`.
-/

/-- Witness search using the bounded primality test. -/
def hasWitnessFast (T n B : Nat) : Bool :=
  existsFrom 2 (B - 2) (fun p => isPrimeFast T p && isPrimeFast T (n - p) && decide (p ≤ n))

theorem two_le_of_isPrimeFast {T m : Nat} (h : isPrimeFast T m = true) : 2 ≤ m := by
  unfold isPrimeFast at h
  by_cases h2 : 2 ≤ m
  · exact h2
  · rw [if_neg h2] at h
    exact absurd h (by decide)

theorem hasWitnessFast_spec {T n B : Nat} (hn : n ≤ T * T) (h : hasWitnessFast T n B = true) :
    ∃ p, p < B ∧ IsPrime p ∧ IsPrime (n - p) ∧ p + (n - p) = n := by
  obtain ⟨p, h2, hlt, hf⟩ := existsFrom_spec 2 (B - 2) _ h
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hf
  obtain ⟨⟨hpp, hpq⟩, hle⟩ := hf
  have hp2 : 2 ≤ p := two_le_of_isPrimeFast hpp
  have hnp2 : 2 ≤ n - p := two_le_of_isPrimeFast hpq
  have hpprime : IsPrime p := (isPrimeFast_spec (by omega) hp2).mp hpp
  have hnpprime : IsPrime (n - p) := (isPrimeFast_spec (by omega) hnp2).mp hpq
  exact ⟨p, by omega, hpprime, hnpprime, by omega⟩

/-- Fuel-driven scan with the fast witness search. -/
def checkFuelFast (T B : Nat) (lo : Nat) : Nat → Bool
  | 0 => true
  | fuel + 1 => hasWitnessFast T (2 * lo) B && checkFuelFast T B (lo + 1) fuel

theorem checkFuelFast_spec (T B : Nat) : ∀ (fuel lo k : Nat), k < fuel →
    checkFuelFast T B lo fuel = true → hasWitnessFast T (2 * (lo + k)) B = true := by
  intro fuel
  induction fuel with
  | zero => intro lo k hk _; omega
  | succ n ih =>
    intro lo k hk h
    simp only [checkFuelFast, Bool.and_eq_true] at h
    obtain ⟨h0, hrest⟩ := h
    cases k with
    | zero => simpa using h0
    | succ j =>
      have hj : j < n := by omega
      have := ih (lo + 1) j hj hrest
      simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using this

/-- Check Goldbach for all even `n` in `[4, N]` with the bounded primality test. -/
def checkRangeFast (T N B : Nat) : Bool := checkFuelFast T B 2 (N / 2)

/-- **Verified finite Goldbach theorem, fast tier.**  If the checker succeeds and
`N ≤ T * T`, then every even `n ≤ N` is a sum of two primes. -/
theorem goldbach_of_checkFast {T N B : Nat} (h : checkRangeFast T N B = true)
    (hN : N ≤ T * T) :
    ∀ n : Nat, n ≤ N → IsEven n → 4 ≤ n → IsGoldbach n := by
  intro n hn he h4
  have hn2 : n % 2 = 0 := he
  have hfuel : n / 2 - 2 < N / 2 := by omega
  have hw : hasWitnessFast T (2 * ((2 : Nat) + (n / 2 - 2))) B = true :=
    checkFuelFast_spec T B (N / 2) 2 (n / 2 - 2) hfuel h
  have hsplit : 2 * ((2 : Nat) + (n / 2 - 2)) = n := by omega
  rw [hsplit] at hw
  obtain ⟨p, _, hpp, hpq, hsum⟩ := hasWitnessFast_spec (T := T) (n := n) (by omega) hw
  exact ⟨p, n - p, hpp, hpq, hsum⟩

end Goldbach
