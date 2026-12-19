import Goldbach.Check
import Goldbach.Bertrand
import Goldbach.Decomp

/-!
# The verified frontier (small tier)

Each theorem below is proved by *kernel evaluation* of the checker defined in
`Check.lean` / `Bertrand.lean`; the only trust required is the Lean kernel.
The larger tiers live in `VerifyBig.lean`; see `docs/FRONTIER.md` for the
measured cost of each step and for how to push the bounds.

Axiom audit for every theorem in this file:

```
#print axioms Goldbach.goldbach_below_2000
```

must print only `propext`, `Classical.choice`, `Quot.sound` (or nothing).
-/

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

namespace Goldbach

/-- The checker succeeds up to `2000` with prime bound `200`. -/
theorem checkRange_2000 : checkRange 2000 200 = true := by decide

/-- **Kernel-verified Goldbach for all even `n ≤ 2000`.** -/
theorem goldbach_below_2000 :
    ∀ n : Nat, n ≤ 2000 → IsEven n → 4 ≤ n → IsGoldbach n :=
  goldbach_of_check checkRange_2000

/-- The same range, with the smaller prime bounded by `200`. -/
theorem goldbach_below_2000_small_prime :
    ∀ n : Nat, n ≤ 2000 → IsEven n → 4 ≤ n →
      ∃ p q : Nat, IsPrime p ∧ IsPrime q ∧ p + q = n ∧ p < 200 :=
  goldbach_of_check_with_bound checkRange_2000

/-- Bertrand's postulate verified by kernel evaluation up to `200`. -/
theorem bertrandRange_200 : bertrandRange 200 = true := by decide

/-- **Kernel-verified Bertrand range.** -/
theorem bertrand_below_200 :
    ∀ n : Nat, 2 ≤ n → n ≤ 200 → ∃ p, IsPrime p ∧ n < p ∧ p ≤ 2 * n :=
  bertrand_of_check bertrandRange_200

end Goldbach
