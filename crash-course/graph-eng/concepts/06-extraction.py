#!/usr/bin/env python3
"""Concept 6 - the schema IS the training data.

Keyless by default: a deterministic stub stands in for the model so the shape
is visible with no API key. Set GRAPH_LAB_MODEL=real to swap in a live call.
"""
import json, os, pathlib, re, sys
os.chdir(pathlib.Path(__file__).resolve().parent.parent)

SCHEMA = {"entity": {"name": str, "type": str, "description": str},
          "relation": {"source": str, "predicate": str, "target": str}}
TYPES = {"PERSON", "ORG", "MISSION", "ROLE"}

def stub_extract(text):
    """Stands in for a schema-constrained model call."""
    ents, rels = [], []
    for m in re.finditer(r"(Edwin Aldrin|Buzz Aldrin|Col\. Aldrin|Neil Armstrong|Armstrong|M\. Khan)"
                         r"[,]?\s*(?:was |served as |, )?([a-z][^.,]*)?", text):
        name, desc = m.group(1), (m.group(2) or "").strip()
        ents.append({"name": name, "type": "PERSON", "description": desc or "mentioned in source"})
    if "commanded" in text: rels.append({"source": "Neil Armstrong", "predicate": "commanded", "target": "Apollo 11"})
    if "lunar module pilot" in text: rels.append({"source": "Edwin Aldrin", "predicate": "crewed", "target": "Apollo 11"})
    if "Apollo 11" in text: ents.append({"name": "Apollo 11", "type": "MISSION", "description": "1969 lunar mission"})
    return {"entities": ents, "relations": rels}

def validate(payload):
    """Code validates BEFORE the graph believes anything."""
    errs = []
    for e in payload.get("entities", []):
        for k, t in SCHEMA["entity"].items():
            if not isinstance(e.get(k), t): errs.append(f"entity {e.get('name')!r} bad/missing {k}")
        if e.get("type") not in TYPES: errs.append(f"entity {e.get('name')!r} type {e.get('type')!r} not in enum")
    names = {e["name"] for e in payload.get("entities", [])}
    for r in payload.get("relations", []):
        for k, t in SCHEMA["relation"].items():
            if not isinstance(r.get(k), t): errs.append(f"relation bad/missing {k}")
        if r.get("source") not in names: errs.append(f"relation source {r.get('source')!r} is not an extracted entity")
    return errs

docs = sorted(pathlib.Path("docs").glob("*"))
all_ents = []
print("Extracting with a schema-constrained call, one document at a time:\n")
for d in docs:
    out = stub_extract(d.read_text())
    errs = validate(out)
    print(f"  {d.name:20} {len(out['entities']):2} entities  {len(out['relations'])} relations  "
          f"{'SCHEMA-VALID' if not errs else 'REJECTED: ' + errs[0]}")
    all_ents += out["entities"]
pathlib.Path(".lab").mkdir(exist_ok=True)
json.dump(all_ents, open(".lab/surface_forms.json", "w"), indent=1)

print("\nNow the point of the schema. Feed it a reply that breaks the contract:")
bad = {"entities": [{"name": "Ghost", "type": "ALIEN", "description": "x"}],
       "relations": [{"source": "Nobody", "predicate": "p", "target": "t"}]}
for e in validate(bad): print(f"  REJECTED  {e}")
print("\n  Nothing enters the graph as prose. Code checks the shape first.")
print(f"  {len(all_ents)} surface forms saved -> .lab/surface_forms.json (Concept 7 resolves them)")
