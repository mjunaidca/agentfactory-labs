#!/usr/bin/env python3
"""Concept 7 - same thing, many names. Resolution is a REASONING task, and
it must stay additive and reversible. Watch string similarity fail both ways."""
import json, os, pathlib, difflib
os.chdir(pathlib.Path(__file__).resolve().parent.parent)
forms = json.load(open(".lab/surface_forms.json"))
names = sorted({e["name"] for e in forms})
desc = {}
for e in forms: desc.setdefault(e["name"], e["description"])

print("Surface forms extracted:", ", ".join(names), "\n")
print("Why string similarity fails in BOTH directions (merge threshold 0.85):")
THRESHOLD = 0.85
CASES = [("Edwin Aldrin", "Buzz Aldrin", True,  "one person: given names share nothing"),
         ("M. Khan",      "M. Khan",     False, "two people: identical names, different roles")]
for a, b, same_thing, why in CASES:
    r = difflib.SequenceMatcher(None, a, b).ratio()
    says_merge = r >= THRESHOLD
    correct = (says_merge == same_thing)
    label = "MISSED the merge" if (same_thing and not says_merge) else \
            "INVENTED a merge" if (not same_thing and says_merge) else "happened to be right"
    print(f"  similarity({a!r}, {b!r}) = {r:.2f} -> similarity says "
          f"{'MERGE' if says_merge else 'keep apart'}; truth: {'same' if same_thing else 'different'} "
          f"({why})")
    print(f"      {'WRONG - ' + label if not correct else 'right'}")
print("  Names are evidence, not proof. Both errors come from reading letters instead of context.\n")

print("\nResolution using the DESCRIPTIONS captured at extraction time:")
CLUSTERS = {"buzz_aldrin": ["Edwin Aldrin", "Buzz Aldrin", "Col. Aldrin"],
            "neil_armstrong": ["Neil Armstrong", "Armstrong"]}
canon = {}
for cid, aliases in CLUSTERS.items():
    present = [a for a in aliases if a in names]
    if not present: continue
    canon[cid] = {"canonical": cid, "aliases": present,
                  "rationale": "same role and mission across sources",
                  "confidence": 0.93, "merged_by": "run_resolution_demo"}
    print(f"  MERGE   {cid:16} <- {', '.join(present)}  (aliases kept, rationale kept)")

khans = [e for e in forms if e["name"] == "M. Khan"]
uniq = {e["description"] for e in khans}
print(f"\n  NOT MERGED  'M. Khan' appears {len(khans)}x with {len(uniq)} different descriptions:")
for d in sorted(uniq): print(f"              - {d}")
print("              -> same name, different people. Kept separate.")

print("\nReversibility: every merge keeps its receipts, so one bad merge is one reversal.")
print(json.dumps(next(iter(canon.values())), indent=2))
print("\n  A FALSE MERGE is the catastrophic failure: it answers every later question")
print("  confidently and invisibly, through a node that is two people stapled together.")
