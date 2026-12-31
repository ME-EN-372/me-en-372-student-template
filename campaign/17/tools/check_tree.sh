#!/bin/bash
# usage: check_tree.sh <worktree> [--no-build]
# Runs the open-course checker, every check_*.py script, and the full site build with link check.
W="$1"; PY=/home/runner/venv17/bin/python
cd "$W/open-course" || exit 2
export PATH=/home/runner/venv17/bin:$PATH MPLBACKEND=Agg
echo "== check_open_course"; $PY tools/check_open_course.py 2>&1 | tail -3
fail=0
for s in $(find docs -path '*/checks/check_*.py' | sort); do
  out=$(cd "$(dirname $s)" && timeout 600 $PY "$(basename $s)" 2>&1); rc=$?
  echo "rc=$rc $s :: $(echo "$out" | grep -v '^\s*$' | tail -1 | cut -c1-150)"
  [ $rc -ne 0 ] && fail=1
done
echo "check scripts fail=$fail"
[ "$2" = "--no-build" ] && exit 0
rm -rf ../_site gitbuilding/_site
echo "== mkdocs build"; mkdocs build -q -d ../_site 2>&1 | grep -vE '^INFO' | tail -15
echo "== tutorials + link check"
(cd gitbuilding && $PY build_site.py --skip-pdf --skip-bom-check 2>&1 | tail -25)
