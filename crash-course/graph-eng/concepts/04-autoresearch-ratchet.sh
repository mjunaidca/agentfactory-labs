#!/usr/bin/env bash
# Concept 4 — autoresearch keeps TWO memories: the branch (what was kept)
# and results.tsv (what was tried). Watch a reset erase a commit from the branch.
set -euo pipefail; cd "$(dirname "$0")/.."
R=.lab/ratchet; rm -rf $R; mkdir -p $R; cd $R
git init -q .; git config user.email lab@lab; git config user.name lab
echo "baseline" > train.py; git add -A; git commit -qm "c0 baseline"
printf 'commit\tval_bpb\tstatus\n' > results.tsv          # deliberately NOT committed
echo "results.tsv" > .gitignore; git add .gitignore; git commit -qm "ignore results.tsv"

best=1.58; printf '  %-22s %-9s %s\n' "ATTEMPT" "val_bpb" "OUTCOME"
for r in "wider_mlp 1.53" "bigger_batch 1.77" "muon_lr 1.51" "fused_kernel 0.00"; do
  set -- $r; name=$1; metric=$2
  echo "$name" >> train.py; git add -A; git commit -qm "try $name" >/dev/null
  h=$(git rev-parse --short HEAD)
  if [ "$metric" = "0.00" ]; then
    printf '%s\t%s\tcrash\n' "-" "$metric" >> results.tsv
    git reset -q --hard HEAD~1; printf '  %-22s %-9s %s\n' "$name" "$metric" "CRASH  -> git reset (commit gone from branch)"
  elif awk "BEGIN{exit !($metric < $best)}"; then
    best=$metric; printf '%s\t%s\tkeep\n' "$h" "$metric" >> results.tsv
    printf '  %-22s %-9s %s\n' "$name" "$metric" "IMPROVED -> branch advances, commit kept"
  else
    printf '%s\t%s\tdiscard\n' "-" "$metric" >> results.tsv
    git reset -q --hard HEAD~1; printf '  %-22s %-9s %s\n' "$name" "$metric" "WORSE  -> git reset (commit gone from branch)"
  fi
done
echo
echo "MEMORY 1 — the git branch. Only what was PROVEN survives:"
git log --oneline | sed 's/^/    /'
echo
echo "MEMORY 2 — results.tsv. Every attempt, including the two the branch erased:"
sed 's/^/    /' results.tsv
echo
echo "  4 attempts were made. The branch remembers $(($(git log --oneline | wc -l | tr -d ' ') - 2)). The TSV remembers 4."
echo "  And results.tsv is untracked on purpose:"
git status --porcelain --ignored results.tsv | sed 's/^/    /'
echo "  A discarded experiment is a row of text, not a node anyone can traverse. That gap is Concept 5."
