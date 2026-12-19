import Goldbach.Basic
import Goldbach.Check
import Goldbach.Decomp

/-!
# Assembling a proof: what exactly is missing

This file formalises the *shape* of a hypothetical proof of Goldbach's
conjecture, so that the remaining gap is a precisely stated `Prop` rather than
prose.  Nothing here proves the conjecture; each theorem is a reduction that
consumes a named hypothesis.

The two classical assembly patterns are

* **threshold + finite check**: a proof that all even `n ≥ N` are sums of two
  primes, plus a verified finite range `n < N`, gives the conjecture;
* **Chen + "no `P₂`-only representations"**: Chen's theorem gives
  `n = p + m` with `m` prime or a product of two primes.  The parity barrier is
  exactly the statement that the second alternative never occurs alone —
  formalised below as `NoP2Only`.
-/

namespace Goldbach

/-- `IsP2 m` : `m` is a prime, or a product of two primes (Chen's `P₂`). -/
def IsP2 (m : Nat) : Prop := IsPrime m ∨ ∃ a b : Nat, IsPrime a ∧ IsPrime b ∧ a ≤ b ∧ a * b = m

/-- **Chen's theorem (1+2)**, as a hypothesis: every sufficiently large even
number is a prime plus a `P₂`.  Proved by Chen (1966/1973); not formalised here. -/
def ChenTheorem : Prop := ∃ N₀ : Nat, ∀ n : Nat, N₀ ≤ n → IsEven n →
  ∃ p m : Nat, IsPrime p ∧ IsP2 m ∧ p + m = n

/-- **The parity barrier, isolated**: for large even `n`, a Chen representation
with `m` a genuine product of two primes never occurs.  This is *not* known —
it is exactly the obstruction that separates `1+2` from `1+1`. -/
def NoP2Only : Prop := ∀ n : Nat, IsEven n → (∃ a b p : Nat,
  IsPrime a ∧ IsPrime b ∧ IsPrime p ∧ a ≤ b ∧ p + a * b = n) → False

/-- **Assembly 1 (threshold + finite check).**  A proof for all even `n ≥ N`
together with a verified finite range `n < N` yields the conjecture.  This is
the precise logical form of every known conditional result (e.g. under GRH with
`N = 4 · 10^18`). -/
theorem conjecture_of_large_and_finite (N : Nat)
    (hlarge : ∀ n : Nat, N ≤ n → IsEven n → IsGoldbach n)
    (hsmall : ∀ n : Nat, n < N → IsEven n → 4 ≤ n → IsGoldbach n) : Conjecture := by
  intro n hn h4
  rcases Nat.lt_or_ge n N with hlt | hge
  · exact hsmall n hlt hn h4
  · exact hlarge n hge hn

/-- **Assembly 2 (Chen + no `P₂`-only representations).**  Given Chen's theorem
and the failure of the `P₂` alternative for large even numbers, every even
number above Chen's threshold is a sum of two primes. -/
theorem goldbach_of_chen_and_noP2 (hC : ChenTheorem) (hP : NoP2Only) :
    ∃ N₀ : Nat, ∀ n : Nat, N₀ ≤ n → IsEven n → IsGoldbach n := by
  obtain ⟨N₀, hN⟩ := hC
  refine ⟨N₀, ?_⟩
  intro n hn hn_even
  obtain ⟨p, m, hp, hm, hsum⟩ := hN n hn hn_even
  rcases hm with hprime | ⟨a, b, ha, hb, hab, habm⟩
  · exact ⟨p, m, hp, hprime, hsum⟩
  · exfalso
    exact hP n hn_even ⟨a, b, p, ha, hb, hp, hab, by omega⟩

/-- Combining the two assemblies: a Chen-type statement above a threshold `N₀`,
the failure of the `P₂` alternative, and a verified finite range below `N₀`
give the full conjecture.  This is the exact logical shape of a proof of
Goldbach's conjecture that the present state of the art can supply; the two
ingredients that are missing in reality are `NoP2Only` and the finite range
beyond the kernel-verified bound. -/
theorem conjecture_of_chen_noP2_finite {N₀ : Nat}
    (hC : ∀ n : Nat, N₀ ≤ n → IsEven n →
      ∃ p m : Nat, IsPrime p ∧ IsP2 m ∧ p + m = n)
    (hP : NoP2Only)
    (hsmall : ∀ n : Nat, n < N₀ → IsEven n → 4 ≤ n → IsGoldbach n) : Conjecture := by
  intro n hn h4
  rcases Nat.lt_or_ge n N₀ with hlt | hge
  · exact hsmall n hlt hn h4
  · obtain ⟨p, m, hp, hm, hsum⟩ := hC n hge hn
    rcases hm with hprime | ⟨a, b, ha, hb, hab, habm⟩
    · exact ⟨p, m, hp, hprime, hsum⟩
    · exact absurd ⟨a, b, p, ha, hb, hp, hab, by omega⟩ (hP n hn)

/-- **The Ramaré--Saouter reduction.**  A finite binary verification up to `N`,
together with primes in the intervals `[n - N, n - 4]` for odd `n`, gives the
ternary statement for all odd `n ≤ M`.  This is the exact logical step by which
the verification of CBG up to `4 * 10^18` is used in Helfgott's proof of the
ternary conjecture. -/
theorem ternary_of_binary_finite_and_intervals {N M : Nat}
    (hBinary : ∀ m : Nat, m ≤ N → 4 ≤ m → IsEven m → IsGoldbach m)
    (hInterval : ∀ n : Nat, 7 ≤ n → n ≤ M → n % 2 = 1 →
      ∃ p : Nat, IsPrime p ∧ n - N ≤ p ∧ p + 4 ≤ n ∧ p % 2 = 1) :
    ∀ n : Nat, 7 ≤ n → n ≤ M → n % 2 = 1 → IsThreePrimes n := by
  intro n hn7 hnM hodd
  obtain ⟨p, hp, hpN, hp4, hpodd⟩ := hInterval n hn7 hnM hodd
  have hm_even : IsEven (n - p) := by show (n - p) % 2 = 0; omega
  have hm4 : 4 ≤ n - p := by omega
  have hmN : n - p ≤ N := by omega
  obtain ⟨q, r, hq, hr, hqr⟩ := hBinary (n - p) hmN hm4 hm_even
  exact ⟨p, q, r, hp, hq, hr, by omega⟩

/-- The verified ranges of `Goldbach/Verify.lean` supply the finite half of/-- The verified ranges of `Goldbach/Verify.lean` supply the finite half of
`conjecture_of_large_and_finite` whenever the threshold sits above them. -/
theorem finite_part_of_check {N B M : Nat} (h : checkRange N B = true) (hNM : N ≤ M) :
    ∀ n : Nat, n < M → IsEven n → 4 ≤ n → IsGoldbach n := by
  intro n hnM he h4
  exact goldbach_of_check h n (by omega) he h4

end Goldbach
