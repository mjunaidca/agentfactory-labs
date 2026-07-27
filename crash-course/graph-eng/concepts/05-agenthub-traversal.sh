#!/usr/bin/env bash
# Concept 5 — AgentHub's three questions, implemented with plain git.
# Here failures are KEPT as nodes, so alternatives stay traversable.
set -euo pipefail; cd "$(dirname "$0")/.."
R=.lab/hub; rm -rf $R; mkdir -p $R; cd $R
git init -q .; git config user.email lab@lab; git config user.name lab
echo base > e.txt; git add -A; git commit -qm "root: baseline"
root=$(git rev-parse --short HEAD)
mk(){ git checkout -q -b "$1" "$2"; echo "$1" >> e.txt; git add -A; git commit -qm "$1: $3"; }
mk depth_up   "$root"     "val_bpb 1.53 KEEP"
mk batch_64   "$root"     "CRASHED at memory limit"
mk lr_sweep   depth_up    "val_bpb 1.51 KEEP"
mk head_wide  depth_up    "val_bpb 1.60 worse"
git checkout -q lr_sweep

echo "ah children <root>  — what was tried on top of the baseline?"
git branch --contains "$root" --format='%(refname:short)' | grep -v '^master$\|^main$' | sed 's/^/    /'
echo
echo "ah leaves           — the frontier: results nobody has built on yet"
for b in $(git for-each-ref --format='%(refname:short)' refs/heads/); do
  [ -z "$(git branch --contains "$b" --format='%(refname:short)' | grep -v "^$b$")" ] && echo "    $b  ($(git log -1 --format=%s "$b"))"
done
echo
echo "ah lineage lr_sweep — the full ancestry that produced this outcome"
git log --oneline --reverse lr_sweep | sed 's/^/    /'
echo
echo "The crashed branch is still a NODE:"
git log -1 --format='    %h %s' batch_64
echo "    -> every future agent inherits the warning without re-running the crash."
