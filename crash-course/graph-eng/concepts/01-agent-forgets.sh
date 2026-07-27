#!/usr/bin/env bash
# Concept 1 — the agent forgets; the graph does not.
# A prose spine cannot answer questions a graph answers in one line.
set -euo pipefail; cd "$(dirname "$0")/.."
echo "A spine is prose. Here is what one looks like:"
printf '  > fixed the flaky payments test, was a timezone thing\n\n'
echo "Ask it: WHICH test, proven by WHICH run, and what did it replace?"
echo "  -> the prose does not know. Now ask the graph:"
jq -r '.[] | select(.subject=="test_payments_flaky")
       | "  \(.id): \(.subject) --\(.predicate)--> \(.object)
     proven by: \(.source.kind) \(.source.ref // "(none)")
     written by: \(.produced_by)   replaces: \(.supersedes // "nothing")"' graph/claims.json
