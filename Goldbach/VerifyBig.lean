import Goldbach.Check
import Goldbach.Bertrand

/-!
# The verified frontier (large tiers)

Same checkers as `Verify.lean`, evaluated by the Lean kernel on bigger inputs.
These are the numbers quoted in `docs/FRONTIER.md`; each `by decide` is a
genuine kernel computation, so raising `N` costs build time, not trust.

To push a tier further, change the literal and re-run `lake build`.  Measured
costs on this machine are recorded in `docs/FRONTIER.md`.
-/

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

namespace Goldbach

/-- Goldbach with prime bound `2000` for every even `n ≤ 10^5`, certified by the
kernel using the `√n` trial-division test (`T = 1000 ≥ √10^5`). -/
theorem checkRange_1e5 : checkRangeFast 1000 100000 2000 = true := by decide

theorem goldbach_below_1e5 :
    ∀ n : Nat, n ≤ 100000 → IsEven n → 4 ≤ n → IsGoldbach n :=
  goldbach_of_checkFast checkRange_1e5 (by decide)

/-- Bertrand's postulate verified by kernel evaluation up to `10^4`. -/
theorem bertrandRange_1e4 : bertrandRange 10000 = true := by decide

theorem bertrand_below_1e4 :
    ∀ n : Nat, 2 ≤ n → n ≤ 10000 → ∃ p, IsPrime p ∧ n < p ∧ p ≤ 2 * n :=
  bertrand_of_check bertrandRange_1e4

end Goldbach
