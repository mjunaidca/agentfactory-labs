#!/usr/bin/env bash
# Concept 2 — nodes are typed, edges are directed, paths are answers.
set -euo pipefail; cd "$(dirname "$0")/.."
echo "Every claim is one directed edge (subject --predicate--> object):"
jq -r '.[] | "  \(.subject) --\(.predicate)--> \(.object)"' graph/claims.json
echo
echo 'Question: "is vendor_x connected to incident_y?" becomes a walk:'
python3 - <<'PY'
import json
edges = [(c["subject"], c["predicate"], c["object"]) for c in json.load(open("graph/claims.json"))]
adj = {}
for s, p, o in edges: adj.setdefault(s, []).append((p, o))
def walk(start, goal, path=()):
    if start == goal: return path
    for p, o in adj.get(start, []):
        if o in [x[1] for x in path]: continue
        r = walk(o, goal, path + ((p, o),))
        if r: return r
for a, b in [("vendor_x", "incident_y"), ("vendor_x", "test_payments_flaky")]:
    r = walk(a, b)
    print(f"  {a} -> {b}: " + (" -> ".join(f"{p}:{o}" for p, o in r) if r else "NO PATH"))
PY
