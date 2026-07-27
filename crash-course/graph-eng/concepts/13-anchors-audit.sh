#!/usr/bin/env bash
# Concept 13 - follow the leaves. How much of your memory touches reality?
set -euo pipefail; cd "$(dirname "$0")/.."
C=graph/claims.json
echo "A claim's source is an ANCHOR only if the cited lines are captured output"
echo "from something OUTSIDE the model: a test runner, a compiler, an API, a human document."
echo
printf "  %-12s %-12s %s\n" "CLAIM" "SOURCE KIND" "ANCHORED?"
jq -r '.[] | "\(.id)\t\(.source.kind)"' $C | while IFS=$'\t' read -r id kind; do
  case "$kind" in
    tool_output|document) verdict="YES - outside the model" ;;
    inference)           verdict="NO  - the model's own reasoning" ;;
    agent_log)           verdict="NO  - model output wearing a filename" ;;
    *)                   verdict="?" ;;
  esac
  printf "  %-12s %-12s %s\n" "$id" "$kind" "$verdict"
done
tot=$(jq length $C)
anch=$(jq '[.[] | select(.source.kind=="tool_output" or .source.kind=="document")] | length' $C)
echo
echo "  Grounding: $anch of $tot claims bottom out in something no model wrote."
echo
echo "Proof that claim_0007 is real - here are the lines it cites:"
ref=$(jq -r '.[] | select(.id=="claim_0007") | .source.ref' $C)
file=${ref%%#*}; range=${ref#*#L}; start=${range%%-*}; end=${range##*L}
sed -n "${start},${end}p" "$file" | sed 's/^/      /'
echo
echo "Now the trap. claim_0013 cites an agent log. Here is what is actually in it:"
sed -n '12p' evidence/run_2026-07-16-analysis.log | sed 's/^/      /'
echo "      ^ that is a sentence the agent typed about itself. Citing it satisfies"
echo "        the letter of invariant 1 while pointing at model output."
echo "        A graph where every leaf looks like this is CIRCULAR: internally"
echo "        perfect, externally untethered."
