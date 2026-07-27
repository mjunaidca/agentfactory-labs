# Graph Engineering — Runnable Concepts

Companion lab for [Graph Engineering: A Crash Course](https://agentfactory.panaversity.org/docs/graph-engineering-crash-course).

Every concept in that course has a script here that you can **run and watch**.
A concept you only read is a concept you half-learned, so none of these is a
diagram: each one builds a real graph, a real git DAG, or a real gate, prints
what happened, and lets you break it.

## Start here

```bash
git clone https://github.com/panaversity/agentfactory-labs.git
cd agentfactory-labs/crash-course/graph-eng
./verify.sh          # runs all 17 demos and asserts each one
```

If that prints `Everything in this course runs.` you are ready. Then run the
demos one at a time, in course order, reading the script as you go — each is
short enough to read in a minute.

**Needs:** `bash`, `git`, `jq`, `python3`. No API key, no `pip install`, no
network. The extraction and resolution steps use a deterministic stub in place
of a model, so the *shape* is visible for free; swap in a real call once you
want to see it work on your own documents.

## Concepts and demos

| # | Concept | Run it | What you watch happen |
| --- | --- | --- | --- |
| 1 | The agent forgets; the graph does not | `bash concepts/01-agent-forgets.sh` | A prose spine cannot say which test, proven by which run. The graph can. |
| 2 | Nodes, edges, direction | `bash concepts/02-nodes-edges.sh` | "Is Vendor X connected to Incident Y?" becomes a walk through arrows. |
| 3 | Two graphs, never collapsed | `bash concepts/03-two-graphs.sh` | Work and facts side by side, joined by `produced` edges. |
| 4 | Autoresearch: the ratchet | `bash concepts/04-autoresearch-ratchet.sh` | A `git reset` **erases** two commits. The branch remembers 2, `results.tsv` remembers 4. |
| 5 | AgentHub: traverse, don't merge | `bash concepts/05-agenthub-traversal.sh` | `children`, `leaves`, `lineage` on a real DAG — and a crashed branch that still teaches. |
| 6 | Extraction: the schema is the training data | `python3 concepts/06-extraction.py` | A reply that breaks the contract gets **rejected before** the graph believes it. |
| 7 | Resolution: same thing, many names | `python3 concepts/07-resolution.py` | String similarity misses one merge and invents another. Descriptions fix both. |
| 8 | Provenance: every edge keeps its receipt | `bash concepts/08-provenance-invariants.sh` | The four invariants, as a check that exits non-zero. Prints your honesty baseline. |
| 9 | The subgraph, not the graph | `python3 concepts/09-subgraph.py` | 50,004 edges in; 2 citable triples out. |
| 10 | The grounded checker | `python3 concepts/10-grounded-checker.py` | "Triple not found" as a JSON work order — and a predicate weaker than the claim. |
| 11 | The wiring: who checks whom | `python3 concepts/11-wiring.py` | Finds the loop nobody audits and the loop that owns its own target. |
| 12 | Perez's four failures | `python3 concepts/12-four-failures.py` | Resolution rate climbs 32 points while renewals fall 28. |
| 13 | Anchors: a graph can fool itself | `bash concepts/13-anchors-audit.sh` | Opens the cited lines. One claim shows real pytest output; one shows the agent's own prose. |
| 14 | Choosing a level | `python3 concepts/14-choose-a-level.py` | Six questions. Three of five scenarios answer **no graph**. |
| 15 | When not to build a graph | (same script) | The bill a graph adds when nothing pulls it. |
| 16 | What the graph cannot do | `bash concepts/16-limits.sh` | Three statements it cannot make for you. |
| — | **Part 6: the whole build** | `bash concepts/part6-build.sh` | The pre-commit gate blocks all six violations, and allows a valid append. |

## What is in here

```
graph/          entities.json, claims.json, runs.json, SCHEMA.md   <- the memory
evidence/       raw captured output a claim can point at           <- the anchors
concepts/       one runnable demo per concept
hooks/          the pre-commit gate from Part 6
docs/           three small source documents for extraction
verify.sh       runs everything and asserts it
```

`.lab/` holds throwaway git repos the demos build. It is gitignored — delete it
any time.

## Make it yours

The demos are deliberately small so you can break them:

1. Add a claim to `graph/claims.json` whose `supersedes` points nowhere, then run
   `bash concepts/part6-build.sh` and watch the gate stop it.
2. Change `claim_0013`'s `source.kind` from `agent_log` to `tool_output` and rerun
   `concepts/13-anchors-audit.sh`. The grounding number goes up and the graph is
   now lying. That is the whole reason `SCHEMA.md` names which kinds are anchors.
3. Give the two `M. Khan` entries in `docs/` the same description, rerun
   `concepts/07-resolution.py`, and watch two strangers merge.
