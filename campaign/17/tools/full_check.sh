#!/usr/bin/env bash
# Full check of a worktree before it merges into open-course:
#   check_tree.sh (checker, every check_*.py, mkdocs, tutorials, links),
#   the resume test on the MkDocs site, and the piece tests of all 15 weeks.
# Usage: full_check.sh <worktree> [log file]   (takes about 10 minutes)
# Expect: "0 error(s)", "check scripts fail=0", "0 broken", "exit 0",
# "0 failure(s)", and "pieces week NN: 4 ok" for every week.
set -u
WT=$(cd "$1" && pwd)
LOG=${2:-/tmp/full-check.log}
PY=/home/runner/venv17/bin/python
TOOLS=$(dirname "$(readlink -f "$0")")
{
  "$TOOLS/check_tree.sh" "$WT"
  echo "exit $?"
  (cd "$WT/open-course" && "$PY" tools/interactive/test_resume.py "$WT/_site")
  cd "$WT/open-course/docs/weeks" || exit 1
  for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15; do
    r=$(cd "week-$n/checks" && timeout 600 "$PY" "test_week${n}_pieces.py" 2>&1 | grep -c '^ok')
    echo "pieces week $n: $r ok"
  done
} > "$LOG" 2>&1
grep -E 'error\(s\)|fail=|check_links|built [0-9]+/|^exit|failure\(s\)|^pieces week' "$LOG"
# Remove only the build outputs; anything else left untracked is listed.
find "$WT/open-course" -type d -name _site -prune -exec rm -rf {} +
rm -rf "$WT/_site"
git -C "$WT" status --short | head -5
