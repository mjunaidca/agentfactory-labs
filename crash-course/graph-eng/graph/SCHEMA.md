# The contract

Three files. `entities.json` and `runs.json` are plain arrays. `claims.json` is
**append-only**: never edit a claim, never delete one. To correct a claim, append
a new one whose `supersedes` names the old id.

## claim

| field | required | notes |
| --- | --- | --- |
| `id` | yes | unique, `claim_NNNN` |
| `subject` / `predicate` / `object` | yes | one directed edge; pick a predicate your evidence supports |
| `confidence` | no | 0–1 |
| `source` | yes | `{kind, ...}` — see below |
| `produced_by` | yes | the run id that wrote it |
| `supersedes` | no | must name a claim that exists |
| `created` | yes | date |

There is deliberately **no `status` field**. Whether a claim is current is
*derived* at read time: a claim is active if nothing supersedes it.

## source.kind — and which kinds are anchors

| kind | anchor? | why |
| --- | --- | --- |
| `tool_output` | **yes** | captured output from a test runner, compiler, API, OS |
| `document` | **yes** | a human wrote it |
| `inference` | no | the model's own reasoning, honestly marked |
| `agent_log` | no | model output wearing a filename |

An honestly-marked inference is fine to store and **cannot ground a factual
assertion on its own**. That rule is what stops the graph laundering guesses.
