import Std

/-!
# Utility: bounded existential search on `Nat`

`existsFrom lo k f` decides whether `f i` holds for some `i` in `[lo, lo + k)`.
It is the only search primitive used by the computational part of this
development: nothing here relies on Mathlib, on `Decidable` instances for
unbounded quantifiers, or on the native compiler.
-/

namespace Goldbach

/-- Ascending bounded search: `existsFrom lo k f = true` iff `f i = true`
for some `i` with `lo ≤ i < lo + k`. -/
def existsFrom (lo : Nat) : Nat → (Nat → Bool) → Bool
  | 0, _ => false
  | k + 1, f => f lo || existsFrom (lo + 1) k f

@[simp] theorem existsFrom_zero (lo : Nat) (f : Nat → Bool) :
    existsFrom lo 0 f = false := rfl

/-- Soundness: a successful search exhibits a witness in the window. -/
theorem existsFrom_spec (lo k : Nat) (f : Nat → Bool) (h : existsFrom lo k f = true) :
    ∃ i, lo ≤ i ∧ i < lo + k ∧ f i = true := by
  induction k generalizing lo with
  | zero => simp [existsFrom] at h
  | succ n ih =>
    have h' : f lo = true ∨ existsFrom (lo + 1) n f = true := by
      simpa [existsFrom] using h
    rcases h' with hf | hf
    · exact ⟨lo, by omega, by omega, hf⟩
    · obtain ⟨i, h1, h2, h3⟩ := ih (lo + 1) hf
      exact ⟨i, by omega, by omega, h3⟩

/-- Completeness: any witness in the window makes the search succeed. -/
theorem existsFrom_complete (lo k : Nat) (f : Nat → Bool)
    (h : ∃ i, lo ≤ i ∧ i < lo + k ∧ f i = true) : existsFrom lo k f = true := by
  obtain ⟨i, h1, h2, h3⟩ := h
  induction k generalizing lo with
  | zero => omega
  | succ n ih =>
    by_cases hlo : lo = i
    · subst hlo
      simp [existsFrom, h3]
    · have hi : lo + 1 ≤ i := by omega
      have hk : i < (lo + 1) + n := by omega
      have hres : existsFrom (lo + 1) n f = true := ih (lo + 1) hi hk
      show (f lo || existsFrom (lo + 1) n f) = true
      rw [hres]
      simp

/-- Characterisation of the search primitive. -/
theorem existsFrom_iff (lo k : Nat) (f : Nat → Bool) :
    existsFrom lo k f = true ↔ ∃ i, lo ≤ i ∧ i < lo + k ∧ f i = true :=
  ⟨existsFrom_spec lo k f, existsFrom_complete lo k f⟩

end Goldbach
