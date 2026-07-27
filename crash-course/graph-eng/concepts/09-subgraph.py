#!/usr/bin/env python3
"""Concept 9 - hand the worker a SUBGRAPH, never the graph.
Builds a 50,000-edge graph, then retrieves the ~20 triples one task needs."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parent.parent)
real = json.load(open("graph/claims.json"))

# a big, boring graph so the size difference is real, not rhetorical
edges = [(c["subject"], c["predicate"], c["object"], c["id"], c.get("confidence", 0.5),
          c["source"]["kind"]) for c in real]
for i in range(50_000):
    edges.append((f"node_{i}", "relates_to", f"node_{(i*7)%50_000}", f"e{i}", 0.3, "synthetic"))
print(f"The whole graph: {len(edges):,} edges. Serializing all of it is the old failure, renamed.\n")

TASK = "Did Vendor X supply the component involved in Incident Y?"
MENTIONED = ["vendor_x", "incident_y"]
ALLOWED = {"supplied", "suspected_in", "involved_in", "diagnosed_as"}
adj = {}
for s, p, o, eid, conf, kind in edges:
    adj.setdefault(s, []).append((p, o, eid, conf, kind))

print(f"Task: {TASK}")
print(f"  1. resolve       -> {MENTIONED}")
frontier, seen, picked = list(MENTIONED), set(MENTIONED), []
for hop in (1, 2):
    nxt = []
    for n in frontier:
        for p, o, eid, conf, kind in adj.get(n, []):
            if p not in ALLOWED: continue
            picked.append((n, p, o, eid, conf, kind))
            if o not in seen: seen.add(o); nxt.append(o)
    frontier = nxt
    print(f"  2. expand hop {hop} -> {len(picked)} edges over allowed types only")
picked.sort(key=lambda e: -e[4])
print("  4. prioritise    -> verified/high-confidence first")
print("  5. conflicts     -> included, never silently resolved")
print("  6/7. serialize within budget, with stable ids:\n")
for s, p, o, eid, conf, kind in picked:
    print(f"      [{eid}] {s} {p} {o}   (conf {conf}, source {kind})")
print(f"\n  {len(picked)} triples handed to the worker, not {len(edges):,} edges.")
print("  Every line carries an id, so the worker can cite it and a checker can look it up.")
