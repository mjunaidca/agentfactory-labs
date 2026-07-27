#!/usr/bin/env bash
# Concept 3 — two graphs, joined but never merged.
set -euo pipefail; cd "$(dirname "$0")/.."
echo "The WORK graph (runs: facts by construction):"
jq -r '.[] | "  \(.id)  beat=\(.beat)  wrote=\(.claims_written|join(","))"' graph/runs.json
echo
echo "The FACTS graph (claims: statements with evidence, and a confidence):"
jq -r '.[] | "  \(.id)  \(.subject) \(.predicate) \(.object)   confidence=\(.confidence)"' graph/claims.json
echo
echo "The join edges (one run did work AND learned something):"
jq -r '.[] | "  \(.produced_by) --produced--> \(.id)"' graph/claims.json
