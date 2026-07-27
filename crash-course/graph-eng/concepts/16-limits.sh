#!/usr/bin/env bash
# Concept 16 - three statements the graph cannot make for you.
set -euo pipefail; cd "$(dirname "$0")/.."
echo '1. "The checker'"'"'s PASS is now trustworthy."  -> No.'
echo "   The checker cited claim_0011 in Concept 10. Is that edge itself correct?"
jq -r '.[] | select(.id=="claim_0011") | "     source: \(.source.kind) \(.source.ref)  confidence: \(.confidence)"' graph/claims.json
echo "   Grounding narrowed 'something is wrong' to two auditable suspects:"
echo "     the graph was wrong, or the checker was wrong. Measuring which is the NEXT course."
echo
echo '2. "The memory is safe where it is."  -> Only as safe as its home.'
echo "   This graph is $(du -sh graph 2>/dev/null | cut -f1) of JSON in one repo on one machine."
echo "   Moving it somewhere that does not sleep is the course after next."
echo
echo '3. "Better wiring means better judgment."  -> The oldest boundary, and it does not move.'
echo "   The ontology, the source policy, and the answer to 'what does better mean?'"
echo "   came from a person. Run this to see who:"
jq -r '.[0] | "     claim_0004 was written by \(.produced_by) - but the SCHEMA it had to satisfy,"' graph/claims.json
echo "     and the rule that an agent_log is not an anchor, were decided by you."
