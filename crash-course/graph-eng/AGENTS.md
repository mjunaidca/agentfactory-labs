# Working in this lab

This folder is the companion to the Graph Engineering crash course. Every
concept has a runnable demo under `concepts/`.

## Ground rules

- `./verify.sh` is the gate. It must print `17 passed, 0 failed`. Run it after
  any change you make here.
- `graph/claims.json` is **append-only**. Never edit or delete an existing
  claim. To correct one, append a new claim whose `supersedes` names the old id.
  `hooks/pre-commit` enforces this; `graph/SCHEMA.md` is the contract.
- Never cite a model's own prose as evidence for a claim. `source.kind` must be
  `tool_output` or `document` for a claim to count as anchored. `inference` is
  honest and allowed; it just cannot ground a factual assertion on its own.
- No new dependencies. `bash`, `git`, `jq`, `python3` stdlib only. The demos
  must keep running with no API key and no network.
- Demos are teaching artifacts: each one prints what happened and why it
  matters. If you add one, add a matching assertion to `verify.sh`.

## Common tasks

**Add a claim from a real run:** capture the tool output under `evidence/`,
append a claim citing the command, exit code, and line range, then run
`bash concepts/part6-build.sh` to confirm the gate accepts it.

**Swap the stub for a real model:** `concepts/06-extraction.py` has a
`stub_extract()` that stands in for a schema-constrained call. Replace its body
with a real structured-output call and keep `validate()` exactly as it is —
the point of the concept is that code checks the shape before the graph
believes anything.
