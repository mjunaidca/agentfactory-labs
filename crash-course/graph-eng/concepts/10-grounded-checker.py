#!/usr/bin/env python3
"""Concept 10 - 'triple not found' beats 'seems off'.
The checker decomposes a claim into required edges and checks the graph."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parent.parent)
claims = json.load(open("graph/claims.json"))
active = {c["id"] for c in claims} - {c.get("supersedes") for c in claims if c.get("supersedes")}
have = {(c["subject"], c["predicate"], c["object"]): c for c in claims if c["id"] in active}

MAKER_SAYS = "Vendor X supplied the component involved in Incident Y."
REQUIRED = [("vendor_x", "supplied", "component_z"),
            ("component_z", "involved_in", "incident_y")]

print(f'The maker claims: "{MAKER_SAYS}"\n')
print("The checker does NOT ask 'does this sound right?'. It asks the graph:\n")
missing = []
for t in REQUIRED:
    hit = have.get(t)
    if hit:
        print(f"  FOUND    {t[0]} --{t[1]}--> {t[2]}")
        print(f"           [{hit['id']}] source={hit['source']['kind']} "
              f"{hit['source'].get('ref','')} confidence={hit.get('confidence')}")
    else:
        near = [k for k in have if k[0] == t[0] and k[2] == t[2]]
        print(f"  MISSING  {t[0]} --{t[1]}--> {t[2]}")
        if near: print(f"           closest edge present: {near[0][1]!r} (weaker than {t[1]!r})")
        missing.append(t)

verdict = {"decision": "revise" if missing else "approve", "claim": MAKER_SAYS,
           "grounded_in": [have[t]["id"] for t in REQUIRED if t in have],
           "reason": "No supported path from vendor_x to incident_y" if missing else "all edges supported",
           "required_evidence": [f"A source-backed '{p}' relation from {s} to {o}" for s, p, o in missing],
           "rubric": "grounded-reviewer-v1"}
print("\nThe verdict is a work order, not a mood:\n")
print(json.dumps(verdict, indent=2))
print('\n  Compare: "this claim seems weak" -> the maker must guess what displeased the reviewer.')
print("  Here the maker knows exactly which edge to find, or which claim to withdraw.")
print("  Note the graph HAS 'suspected_in' but the claim asserted 'involved_in'.")
print("  Choosing a predicate your evidence actually supports is the whole discipline.")
