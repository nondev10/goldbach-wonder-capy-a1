import Goldbach.Check

/-!
# Bertrand's postulate: statement and kernel-verified range

Erdős's proof of Bertrand's postulate (a prime in `(n, 2n]` for `n ≥ 2`) is not
formalized here: it needs prime-factorisation infrastructure for binomial
coefficients that is far beyond this self-contained development.  What this
file provides instead is

* the postulate as a *named hypothesis* (`BertrandPostulate`), so that theorems
  using it are honest conditional theorems, and
* a kernel evaluation `bertrandRange N` that verifies the postulate for all
  `n ≤ N` directly, with no trust beyond the Lean kernel.

`Decomp.lean` then derives, from the hypothesis alone, the classical "every
`n ≥ 2` is a sum of `O(log n)` primes" theorem.
-/

namespace Goldbach

/-- **Bertrand's postulate** (Chebyshev): for every `n ≥ 2` there is a prime `p`
with `n < p ≤ 2 * n`. -/
def BertrandPostulate : Prop := ∀ n : Nat, 2 ≤ n → ∃ p, IsPrime p ∧ n < p ∧ p ≤ 2 * n

/-- `hasPrimeIn lo hi` : some prime `p` with `lo < p ≤ hi`. -/
def hasPrimeIn (lo hi : Nat) : Bool := existsFrom (lo + 1) (hi - lo) (fun p => isPrimeBool p)

/-- **Soundness of the interval search.** -/
theorem hasPrimeIn_spec {lo hi : Nat} (hlh : lo ≤ hi) (h : hasPrimeIn lo hi = true) :
    ∃ p, lo < p ∧ p ≤ hi ∧ IsPrime p := by
  obtain ⟨p, h1, h2, h3⟩ := existsFrom_spec (lo + 1) (hi - lo) _ h
  exact ⟨p, by omega, by omega, isPrimeBool_eq_true h3⟩

/-- Fuel-driven scan of Bertrand's postulate from `lo` upwards. -/
def bertrandFuel (lo : Nat) : Nat → Bool
  | 0 => true
  | f + 1 => hasPrimeIn lo (2 * lo) && bertrandFuel (lo + 1) f

/-- **Soundness of the Bertrand scan.** -/
theorem bertrandFuel_spec : ∀ (f lo k : Nat), k < f → bertrandFuel lo f = true →
    ∃ p, IsPrime p ∧ lo + k < p ∧ p ≤ 2 * (lo + k) := by
  intro f
  induction f with
  | zero => intro lo k hk _; omega
  | succ n ih =>
    intro lo k hk h
    simp only [bertrandFuel, Bool.and_eq_true] at h
    obtain ⟨h0, hrest⟩ := h
    cases k with
    | zero =>
      obtain ⟨p, h1, h2, h3⟩ := hasPrimeIn_spec (lo := lo) (hi := 2 * lo) (by omega) h0
      exact ⟨p, h3, by omega, by omega⟩
    | succ j =>
      have hj : j < n := by omega
      obtain ⟨p, hp, h1, h2⟩ := ih (lo + 1) j hj hrest
      exact ⟨p, hp, by omega, by omega⟩

/-- Verify Bertrand's postulate for all `n` with `2 ≤ n ≤ N`. -/
def bertrandRange (N : Nat) : Bool := bertrandFuel 2 (N - 1)

/-- **Verified Bertrand range.** -/
theorem bertrand_of_check {N : Nat} (h : bertrandRange N = true) :
    ∀ n : Nat, 2 ≤ n → n ≤ N → ∃ p, IsPrime p ∧ n < p ∧ p ≤ 2 * n := by
  intro n hn hN
  have hk : n - 2 < N - 1 := by omega
  obtain ⟨p, hp, h1, h2⟩ := bertrandFuel_spec (N - 1) 2 (n - 2) hk h
  exact ⟨p, hp, by omega, by omega⟩

end Goldbach
