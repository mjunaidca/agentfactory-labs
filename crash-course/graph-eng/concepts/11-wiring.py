#!/usr/bin/env python3
"""Concept 11 - the loop is the node, the graph is the wiring.
Draw it, then find the two gaps almost every first drawing has."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parent.parent)
w = json.load(open("graph/wiring.json"))
nodes = {n["id"]: n for n in w["nodes"]}
print("Not every node is a loop:\n")
for k in ("execution_loop", "improvement_loop", "human", "frozen_node", "anchor"):
    ids = [n["id"] for n in w["nodes"] if n["kind"] == k]
    if ids: print(f"  {k:17} {', '.join(ids)}")
print("\nThe wiring (each edge is a standing permission):")
for e in w["edges"]: print(f"  {e['from']:15} --{e['verb']}--> {e['to']}")
watched = {e["to"] for e in w["edges"] if e["verb"] in ("audits", "reviews")} | \
          {e["from"] for e in w["edges"] if e["verb"] in ("fires",)} & set()
print("\nTwo findings almost every first drawing has:\n")
loops = [n for n in w["nodes"] if n["kind"].endswith("loop")]
unwatched = [n["id"] for n in loops if n["id"] not in {e["to"] for e in w["edges"] if e["verb"] == "audits"}
             and n["kind"] == "execution_loop"]
print(f"  1. execution loops with NOBODY auditing them: {', '.join(unwatched) or 'none'}")
own = [n["id"] for n in w["nodes"] if n.get("owns_own_target")]
print(f"  2. loops that own their OWN target (blindness upward): {', '.join(own) or 'none'}")
print("\n  Both are MISSING EDGES. Concept 12 names what they cost.")
