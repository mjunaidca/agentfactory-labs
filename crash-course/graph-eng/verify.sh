#!/usr/bin/env bash
# One command. Runs every concept demo and asserts it produced the right lesson.
# Needs: bash, git, jq, python3. No API key, no pip install, no network.
cd "$(dirname "$0")"
pass=0; fail=0
need(){ command -v "$1" >/dev/null || { echo "MISSING: $1"; exit 127; }; }
need git; need jq; need python3

run(){ # label, command, expected substring
  out=$(eval "$2" 2>&1)
  if printf '%s' "$out" | grep -qF -- "$3"; then
    printf '  PASS  %s\n' "$1"; pass=$((pass+1))
  else
    printf '  FAIL  %s\n        expected to find: %s\n' "$1" "$3"; fail=$((fail+1))
  fi
}

echo "Graph Engineering lab — verifying every concept runs"
echo
run "C1  the agent forgets, the graph does not" "bash concepts/01-agent-forgets.sh"        "replaces: claim_0004"
run "C2  nodes, edges, direction (a path is an answer)" "bash concepts/02-nodes-edges.sh"  "vendor_x -> incident_y: supplied"
run "C3  two graphs, joined never merged" "bash concepts/03-two-graphs.sh"                 "--produced--> claim_0007"
run "C4  autoresearch keeps TWO memories" "bash concepts/04-autoresearch-ratchet.sh"       "The branch remembers 2. The TSV remembers 4."
run "C5  traverse the search graph (children/leaves/lineage)" "bash concepts/05-agenthub-traversal.sh" "batch_64: CRASHED at memory limit"
run "C6  the schema is the training data" "python3 concepts/06-extraction.py"              "REJECTED  entity 'Ghost' type 'ALIEN' not in enum"
run "C7  resolution: merge names, keep strangers apart" "python3 concepts/07-resolution.py" "WRONG - INVENTED a merge"
run "C8  the four provenance invariants" "bash concepts/08-provenance-invariants.sh"       "honesty baseline"
run "C9  subgraph, not the graph" "python3 concepts/09-subgraph.py"                        "triples handed to the worker, not 50,004"
run "C10 the grounded checker demands an edge" "python3 concepts/10-grounded-checker.py"   '"decision": "revise"'
run "C11 the wiring: who checks whom" "python3 concepts/11-wiring.py"                      "own their OWN target"
run "C12 Perez's four failures" "python3 concepts/12-four-failures.py"                     "Every fix is an edge."
run "C13 anchors: follow the leaves" "bash concepts/13-anchors-audit.sh"                   "2 of 4 claims bottom out"
run "C14 six questions pick the level" "python3 concepts/14-choose-a-level.py"             "NO GRAPH"
run "C15 when NOT to build a graph" "python3 concepts/14-choose-a-level.py"                "the bill a graph adds"
run "C16 what the graph cannot do" "bash concepts/16-limits.sh"                            "decided by you"
run "P6  the whole build: hook blocks every violation" "bash concepts/part6-build.sh"      "editing an existing claim"
echo
echo "  $pass passed, $fail failed"
[ $fail -eq 0 ] && echo "  Everything in this course runs." || echo "  Something is broken."
exit $fail
