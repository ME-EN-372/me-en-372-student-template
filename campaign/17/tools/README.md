# Campaign 17 tools (not part of the course)

Helper scripts the campaign's legs use to check a tree before it merges. Each
leg runs on a fresh runner, so set them up first:

```bash
python3 -m venv /home/runner/venv17
/home/runner/venv17/bin/pip install -r open-course/requirements.txt gitbuilding playwright numpy scipy matplotlib pillow
/home/runner/venv17/bin/playwright install --with-deps chromium
mkdir -p /home/runner/tools17 && cp campaign/17/tools/* /home/runner/tools17/ && chmod +x /home/runner/tools17/*.sh
```

- `check_tree.sh <worktree> [--no-build]`: the open-course checker, every
  `check_*.py`, `mkdocs build -d <worktree>/_site`, the tutorials and the link
  check. Afterwards: `git -C <worktree> clean -fdq open-course; rm -rf <worktree>/_site`.
  Then `python open-course/tools/interactive/test_resume.py <worktree>/_site`
  (the MkDocs site, not the tutorials' `_site`).
- `full_check.sh <worktree> [log]`: everything a tree needs before it merges,
  in one step of about 10 minutes: `check_tree.sh`, the resume test on the
  MkDocs site and the piece tests of all 15 weeks, then it removes the build
  outputs. Prints the summary lines; expect 0 errors, `fail=0`, 0 broken,
  `exit 0`, 0 failures and `4 ok` for every week.
- `ledger_touch.py <worktree> <PR number or URL>`: sets the ledger row of every
  page changed against `origin/open-course` to revised, today, that change
  reference, AI only. Fetch `origin open-course` first, then check
  `git diff --stat -- open-course/ledger`.
- `deck_overflow.py <docs> <out.json> <deck.html>...`: slides whose visible
  content runs past the slide (compare before and after a change).
- `deck_sheet.py <docs> <deck.html> <out.png>`: every slide of a deck, fully
  revealed, on one contact sheet.
- `dup_sentences.py <docs>`: sentences of 18 or more words repeated on
  different pages.
- `ext_links.py <urls.txt> <out.tsv>` and `browser_status.py <url>...`:
  external links (YouTube through oEmbed; bot-blocked shops answer 403).
- `relabel_can.py`: the one-off label patch on an as-taught L2 figure.
- `coldread-brief.md`: the brief each cold-read helper got ({WEEKS}, {WT},
  {BRANCH} filled in).
