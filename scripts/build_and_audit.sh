#!/usr/bin/env bash
# One-shot build + axiom audit + kernel-cost calibration.
# Usage: bash scripts/build_and_audit.sh
set -uo pipefail
export ELAN_HOME="D:\\lean\\elan"
cd "$(dirname "$0")/.."

echo "== lake build (core)"
/usr/bin/time -f "build_core_wall=%es" lake build Goldbach.Core 2>&1 | tail -20 || true

echo "== lake build (all)"
/usr/bin/time -f "build_all_wall=%es" lake build 2>&1 | tail -30 || true

echo "== axiom audit"
cat > /tmp/audit.lean <<'LEAN'
import Goldbach.Core
#print axioms Goldbach.isPrime_two
#print axioms Goldbach.isPrime_iff
#print axioms Goldbach.conjecture_imp_ternary
#print axioms Goldbach.conjecture_imp_atMostThree
#print axioms Goldbach.exists_min_counterexample
#print axioms Goldbach.isPrimeBool_spec
#print axioms Goldbach.hasWitness_spec
#print axioms Goldbach.checkFuel_spec
#print axioms Goldbach.goldbach_of_check
#print axioms Goldbach.goldbach_of_check_with_bound
#print axioms Goldbach.bertrand_of_check
#print axioms Goldbach.goldbach_below_2000
#print axioms Goldbach.goldbach_below_2000_small_prime
#print axioms Goldbach.bertrand_below_200
LEAN
lake env lean /tmp/audit.lean 2>&1 | tee docs/AXIOMS.txt

echo "== kernel cost calibration (checkRange at increasing N)"
cat > /tmp/calib.lean <<'LEAN'
import Goldbach.Check
open Goldbach
#eval checkRange 1000 100
#eval checkRange 2000 100
#eval checkRange 5000 200
#eval checkRange 10000 200
#eval bertrandRange 2000
LEAN
lake env lean /tmp/calib.lean 2>&1 | tail -20
