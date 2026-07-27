#!/usr/bin/env python3
"""Concepts 14 & 15 - the six questions pick the level; most work stops early.
Run with no args for three worked scenarios, or answer the questions yourself:
    python3 concepts/14-choose-a-level.py --ask
"""
import sys
Q = [("Can success be verified?", "verifiable"),
     ("Are the steps stable?", "stable"),
     ("Are the subtasks independent?", "independent"),
     ("Must alternative lineages stay available?", "lineages"),
     ("Must the facts survive the run?", "survive"),
     ("Can you afford the cost and latency?", "afford")]

def level(a):
    if not a["verifiable"]:
        return "STOP - no autonomy yet", "Define a test, rubric, or human decision first. Nothing later repairs this."
    if a["lineages"]: return "a commit DAG (rung 7)", "alternatives must stay alive and traversable"
    if a["survive"]: return "a knowledge graph (rung 8)", "facts must outlive the session"
    if a["independent"]: return "parallel workers (rung 5) - NO GRAPH", "units are independent; cut wall-clock time"
    if not a["stable"]: return "an orchestrator (rung 6) - NO GRAPH", "the decomposition varies per task"
    return "a loop, or a chain if the stages are fixed (rungs 2-3) - NO GRAPH", \
           "the output can be checked and the sequence holds; a spine is enough"

SCENARIOS = {
 "one triage loop, one spine":
   dict(verifiable=1, stable=1, independent=0, lineages=0, survive=0, afford=1),
 "twenty auditors, one file each, results not needed tomorrow":
   dict(verifiable=1, stable=1, independent=1, lineages=0, survive=0, afford=1),
 "nobody can say what 'done' means yet":
   dict(verifiable=0, stable=0, independent=0, lineages=0, survive=0, afford=1),
 "two loops exchanging facts, provenance needed":
   dict(verifiable=1, stable=0, independent=0, lineages=0, survive=1, afford=1),
 "swarm exploring many approaches overnight":
   dict(verifiable=1, stable=0, independent=1, lineages=1, survive=1, afford=1)}

if "--ask" in sys.argv:
    a = {}
    for text, key in Q:
        a[key] = input(f"  {text} [y/n] ").strip().lower().startswith("y")
    lv, why = level(a); print(f"\n  -> {lv}\n     {why}")
else:
    print("Six questions, asked in order. Each 'no' saves you a layer.\n")
    for i, (text, _) in enumerate(Q, 1): print(f"  {i}. {text}")
    print()
    for name, a in SCENARIOS.items():
        lv, why = level(a)
        print(f"  {name}")
        print(f"    -> {lv}   ({why})")
    print("\n  Notice the graph is the EIGHTH rung, not the first.")
    print("  Most work stops earlier, and stopping earlier is a correct outcome.")
    print("\nConcept 15 - the bill a graph adds when nothing pulls it:")
    for cost in ["extraction errors you now have to measure",
                 "false merges that answer confidently and invisibly",
                 "a schema to maintain as the domain moves",
                 "a new thing that can silently rot"]:
        print(f"    - {cost}")
    print("\n  Declare the budget BEFORE the run: max workers, tokens, cost, graph writes,")
    print("  and the minimum evidence required before anything is called finished.")
