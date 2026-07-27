#!/usr/bin/env bash
# Part 6 - the whole build: three JSON files, one hook, two prompts.
# Proves the gate is a GUARDRAIL (enforced) and not a REQUEST (in a prompt).
set -uo pipefail; cd "$(dirname "$0")/.."
R=.lab/part6; rm -rf $R; mkdir -p $R/graph
cp graph/claims.json graph/entities.json graph/runs.json graph/SCHEMA.md $R/graph/
cd $R; git init -q .; git config user.email lab@lab; git config user.name lab
cp ../../hooks/pre-commit .git/hooks/pre-commit; chmod +x .git/hooks/pre-commit
cp graph/claims.json /tmp/gl_base.json
git add -A && git commit -qm baseline && echo "  PASS  a consistent graph commits cleanly"

t(){ # label, jq mutation, expect(block|allow)
  cp /tmp/gl_base.json graph/claims.json
  [ -n "$2" ] && jq "$2" /tmp/gl_base.json > graph/claims.json
  git add -A >/dev/null 2>&1
  out=$(git commit -q -m c 2>&1); rc=$?
  msg=$(printf '%s' "$out" | grep -o 'claims.json: [^—]*' | head -1)
  if [ "$3" = allow ]; then
    [ $rc -eq 0 ] && echo "  PASS  $1" || echo "  FAIL  $1 (blocked)"
  else
    [ $rc -ne 0 ] && echo "  PASS  $1 -> $msg" || echo "  FAIL  $1 NOT CAUGHT"
  fi
  git reset -q --hard HEAD >/dev/null 2>&1
}
t "appending a new valid claim" '. + [{"id":"claim_0099","subject":"s","predicate":"p","object":"o","source":{"kind":"inference"},"produced_by":"run_x","created":"2026-07-27"}]' allow
t "a claim missing a required field" '. + [{"id":"claim_0098","subject":"s","predicate":"p","object":"o"}]' block
t "a duplicate claim id"             '. + [.[0]]' block
t "supersedes pointing nowhere"      '.[1].supersedes="claim_9999"' block
t "editing an existing claim"        '.[0].object="TAMPERED"' block
t "deleting an existing claim"       '[.[1],.[2],.[3]]' block
echo
echo "  Four checks are real. What the hook does NOT check: field TYPES, whether"
echo "  subject names a real entity, or whether the cited evidence file exists."
echo "  Until you write those, they live in SCHEMA.md as guidance, not a guardrail."
