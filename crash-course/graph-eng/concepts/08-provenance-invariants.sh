#!/usr/bin/env bash
# Concept 8 — the four provenance invariants, as an executable check.
set -euo pipefail; cd "$(dirname "$0")/.."
C=graph/claims.json; fails=0
chk(){ if [ "$2" = 0 ]; then echo "  PASS  $1"; else echo "  FAIL  $1 ($2 offender/s)"; fails=$((fails+1)); fi; }
chk "1. every claim has a source or is marked inference" \
  "$(jq '[.[] | select(has("source")|not)] | length' $C)"
chk "2. every claim names an authoring run" \
  "$(jq '[.[] | select(has("produced_by")|not)] | length' $C)"
chk "4. every supersedes target still exists (replaced, never erased)" \
  "$(jq --argjson ids "$(jq '[.[].id]' $C)" '[.[] | select(has("supersedes")) | select(.supersedes | IN($ids[]) | not)] | length' $C)"
echo
echo "Invariant 3 (every evaluation names its rubric) is checked on the reviewer verdict, not here."
echo "How many claims rest on INFERENCE rather than an external source?"
jq -r '[.[] | select(.source.kind=="inference")] | "  \(length) of '"$(jq length $C)"' -- that number is your honesty baseline."' $C
exit $fails
