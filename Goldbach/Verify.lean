import Goldbach.Check
import Goldbach.Bertrand
import Goldbach.Decomp

/-!
# The verified frontier

Each theorem below is proved by *kernel evaluation* of the checker defined in
`Check.lean` / `Bertrand.lean`; the only trust required is the Lean kernel.
The numbers are tuned so that `lake build` stays fast on ordinary hardware
(see `docs/FRONTIER.md` for timings and for how to push each bound higher).

Axiom audit for every theorem in this file:

```
#print axioms Goldbach.goldbach_below_10_4
```

must print only `propext`, `Classical.choice`, `Quot.sound` (or nothing).
-/

namespace Goldbach

/-- The checker succeeds up to `10^4` with prime bound `200`. -/
theorem checkRange_10_4 : checkRange 10000 200 = true := by decide

/-- **Kernel-verified Goldbach for all even `n ≤ 10^4`.** -/
theorem goldbach_below_10_4 :
    ∀ n : Nat, n ≤ 10000 → IsEven n → 4 ≤ n → IsGoldbach n :=
  goldbach_of_check checkRange_10_4

/-- The same range, with the smaller prime bounded by `200`. -/
theorem goldbach_below_10_4_small_prime :
    ∀ n : Nat, n ≤ 10000 → IsEven n → 4 ≤ n →
      ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ p + q = n ∧ p < 200 :=
  goldbach_of_check_with_bound checkRange_10_4

/-- Bertrand's postulate verified by kernel evaluation up to `2 * 10^3`. -/
theorem bertrandRange_2000 : bertrandRange 2000 = true := by decide

/-- **Kernel-verified Bertrand range.** -/
theorem bertrand_below_2000 :
    ∀ n : Nat, 2 ≤ n → n ≤ 2000 → ∃ p, IsPrime p ∧ n < p ∧ p ≤ 2 * n :=
  bertrand_of_check bertrandRange_2000

end Goldbach
