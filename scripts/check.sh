#!/usr/bin/env bash
# Axiom audit + build for the v1 development.
# Every main theorem must depend only on propext, Classical.choice, Quot.sound.
set -euo pipefail
export ELAN_HOME="D:\\lean\\elan"
cd "$(dirname "$0")/.."

lake build

cat > /tmp/audit.lean <<'LEAN'
import Goldbach

-- statements and reductions
#print axioms Goldbach.isPrime_two
#print axioms Goldbach.isPrime_iff
#print axioms Goldbach.conjecture_imp_ternary
#print axioms Goldbach.conjecture_imp_atMostThree
#print axioms Goldbach.exists_min_counterexample
-- computational core
#print axioms Goldbach.isPrimeBool_spec
#print axioms Goldbach.goldbach_of_check
#print axioms Goldbach.bertrand_of_check
-- the conditional theorem
#print axioms Goldbach.decomp_of_bertrand
-- assemblies
#print axioms Goldbach.conjecture_of_large_and_finite
#print axioms Goldbach.goldbach_of_chen_and_noP2
#print axioms Goldbach.conjecture_of_chen_noP2_finite
-- verified ranges
#print axioms Goldbach.goldbach_below_2000
#print axioms Goldbach.goldbach_below_1e5
#print axioms Goldbach.bertrand_below_200
#print axioms Goldbach.bertrand_below_1e4
LEAN

lake env lean /tmp/audit.lean
