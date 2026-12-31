#!/usr/bin/env python3
"""Count what the open course holds, and check every number paper.md states.

    python open-course/paper/count_course.py            # counts, then checks paper.md; exit 1 on a mismatch
    python open-course/paper/count_course.py --counts   # counts only

Run it from any directory, after committing: the file count is taken from git.
Each count is made two ways where a second way is cheap, and the two must
agree. The paper states each number inside a fixed phrase (PHRASES below), so
the script can find the phrase in paper.md and compare the number in it.

The counts change whenever a pull request adds or deletes pages. When this
script fails after a merge, recount, update the numbers and the count date in
paper.md, and run it again.
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent  # open-course/
DOCS = SITE / "docs"
WEEKS = DOCS / "weeks"
GITBUILDING = SITE / "gitbuilding"
PAPER = Path(__file__).resolve().parent / "paper.md"
SYLLABUS = SITE.parent / "course" / "syllabus.md"  # the Fall 2026 syllabus, at the repository root
MAIN_REFS = ("origin/main", "main")  # the student template, which keeps the lab instructions as they ran

PROJECT_SLUG = re.compile(r"studio|bazaar|showcase")
LAB_HANDOUT = re.compile(r"^lab-(\d+)\.md$")
DECK = re.compile(r"^l(\d+)-.*\.html$")
LECTURE_REF = re.compile(r"\bL(\d+)\b")


def week_dirs() -> list[Path]:
    return sorted(p for p in WEEKS.glob("week-[0-9][0-9]") if p.is_dir())


def presentations() -> list[Path]:
    """Lecture presentations: HTML files under docs/weeks, not the vendored math library."""
    return sorted(p for p in WEEKS.rglob("*.html") if "vendor" not in p.parts)


def lab_handouts() -> dict[int, Path]:
    """Lab number -> handout (docs/weeks/week-NN/lab-N.md; keys, write-ups and variants excluded)."""
    out = {}
    for p in sorted(WEEKS.glob("week-*/lab-*.md")):
        m = LAB_HANDOUT.match(p.name)
        if m:
            out[int(m.group(1))] = p
    return out


def tutorials() -> list[Path]:
    """GitBuilding projects: folders with a buildconf.yaml."""
    return sorted(p.parent for p in GITBUILDING.glob("*/buildconf.yaml"))


def h1(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:]
    return ""


def ledger_rows() -> list[dict]:
    rows = []
    for part in sorted((SITE / "ledger").glob("*.csv")):
        with part.open(encoding="utf-8", newline="") as fh:
            rows += list(csv.DictReader(fh))
    return rows


def checker_pages() -> int:
    """The pages the checker counts, so the ledger count has a second source."""
    sys.path.insert(0, str(SITE / "tools"))
    import check_open_course  # noqa: E402  (read-only use of the checker's page list)
    return len(check_open_course.pages())


def git_show(path: str) -> str | None:
    """A file from the student template on the main branch, or None if no main ref is fetched."""
    for ref in MAIN_REFS:
        out = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=SITE, capture_output=True, text=True)
        if out.returncode == 0:
            return out.stdout
    return None


def syllabus_outcomes() -> list[str]:
    """The bold learning-outcome labels in the syllabus's "Learning outcomes" section."""
    if not SYLLABUS.exists():
        return []
    section = SYLLABUS.read_text(encoding="utf-8").split("## Learning outcomes", 1)[-1].split("\n## ", 1)[0]
    return re.findall(r"^\d+\. \*\*(.+?)\.\*\*", section, re.M)


def number_list(numbers: set[int]) -> str:
    """{1, 2, ..., 8, 19} -> '1 to 8 and 19'."""
    runs, ordered = [], sorted(numbers)
    for n in ordered:
        if runs and n == runs[-1][1] + 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    parts = []
    for a, b in runs:
        parts += [f"{a} to {b}"] if b > a + 1 else [str(n) for n in range(a, b + 1)]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def git_files(cmd: list[str]) -> int:
    out = subprocess.run(cmd, cwd=SITE, capture_output=True, text=True, check=True).stdout
    return len([line for line in out.splitlines() if line.strip()])


def count() -> tuple[dict, list[str]]:
    """Every count the paper uses, and a list of disagreements between the two ways."""
    c, bad = {}, []

    def agree(name: str, first: int, second: int, how: str) -> None:
        c[name] = first
        if first != second:
            bad.append(f"{name}: {first} one way, {second} by {how}")

    # Weeks: the week folders, and the week ledger files.
    weeks = week_dirs()
    agree("weeks", len(weeks), len(list((SITE / "ledger").glob("week-[0-9][0-9].csv"))),
          "the week ledger files")

    # Lectures: the highest lecture number named in a week folder (L1 to L40 means 40),
    # and the count of distinct numbers from 1 up to it that some page names.
    named = set()
    for p in WEEKS.rglob("*"):
        if p.suffix == ".md":
            named |= {int(n) for n in LECTURE_REF.findall(p.read_text(encoding="utf-8"))}
        m = DECK.match(p.name)
        if m:
            named.add(int(m.group(1)))
    schedule = DOCS / "course" / "course-schedule.md"
    if schedule.exists():  # the Fall 2026 schedule lists every meeting, L1 included
        named |= {int(n) for n in re.findall(r"\*\*L(\d+)\*\*", schedule.read_text(encoding="utf-8"))}
    highest = max(named)
    agree("lectures", highest, len({n for n in named if 1 <= n <= highest}),
          "distinct lecture numbers named in the week folders and the Fall 2026 schedule")

    # Presentations: one HTML deck per lecture; check that no lecture has two.
    decks = presentations()
    agree("presentations", len(decks), len({DECK.match(p.name).group(1) for p in decks if DECK.match(p.name)}),
          "distinct lecture numbers in the deck file names")

    # Presentations with interactive pieces: the decks that load a week's pieces
    # script, and the decks that hold at least one data-piece element.
    loads = [p for p in decks if re.search(r'<script src="week\d\d-pieces\.js">', p.read_text(encoding="utf-8"))]
    holds = [p for p in decks if 'data-piece="' in p.read_text(encoding="utf-8")]
    agree("decks with pieces", len(loads), len(holds), "the decks that hold a data-piece element")

    # Labs: the handouts, and the lab tutorials (gitbuilding/lab-NN-*).
    handouts = lab_handouts()
    lab_tutorials = [p for p in tutorials() if re.match(r"lab-\d\d-", p.name)]
    agree("labs", len(handouts), len(lab_tutorials), "the lab tutorials")

    # Project labs: the labs the labs index names in its "The project labs:" sentence;
    # second way, the tutorial slug.
    labs_index = (DOCS / "labs" / "index.md").read_text(encoding="utf-8")
    named = labs_index.split("The project labs:", 1)[-1].split("\n\n", 1)[0] if "The project labs:" in labs_index else ""
    project = sorted({int(n) for n in re.findall(r"\[Lab (\d+)\]", named)} & set(handouts))
    agree("project labs", len(project), len([p for p in lab_tutorials if PROJECT_SLUG.search(p.name)]),
          "tutorial slugs with studio, bazaar or showcase")
    c["finite element labs"] = c["labs"] - c["project labs"]

    # Lab keys: key files for a lab handout; second way, distinct lab numbers among them.
    lab_keys = sorted(WEEKS.glob("week-*/lab-*-key.md"))
    agree("lab keys", len(lab_keys), len({re.match(r"lab-(\d+)-key", p.name).group(1) for p in lab_keys}),
          "distinct lab numbers in the key file names")

    # Tutorials: GitBuilding projects, and the slugs in the tutorial manifest.
    manifest = (GITBUILDING / "tutorials.yaml").read_text(encoding="utf-8")
    agree("tutorials", len(tutorials()), len(set(re.findall(r"^\s+- slug: (\S+)", manifest, re.M))),
          "the slugs in gitbuilding/tutorials.yaml")

    # Homework keys: key files, and the distinct homework numbers in their names.
    keys = sorted(p for p in WEEKS.rglob("homework-*.md") if re.search(r"-(key|solutions)\.md$", p.name))
    agree("homework keys", len(keys), len({re.match(r"homework-(\d+)", p.name).group(1) for p in keys}),
          "distinct homework numbers in the key file names")

    # Exam papers and practice exams in docs/assessments (exam-N.md, exam-N-practice.md; keys not counted).
    assessed = [p.name for p in (DOCS / "assessments").rglob("*.md")]
    c["exam papers"] = len([n for n in assessed if re.fullmatch(r"exam-\d+\.md", n)])
    c["practice exams"] = len([n for n in assessed if re.fullmatch(r"exam-\d+-practice\.md", n)])

    # Learning outcomes: LO labels in the tutorial manifest, and the highest LO named anywhere.
    los = {int(n) for n in re.findall(r'title: "LO(\d+),', manifest)}
    anywhere = set()
    for p in list(DOCS.rglob("*.md")) + [GITBUILDING / "tutorials.yaml"]:
        anywhere |= {int(n) for n in re.findall(r"\bLO ?(\d+)\b", p.read_text(encoding="utf-8", errors="replace"))}
    agree("learning outcomes", len(los), max(anywhere), "the highest LO number named in the pages")
    if len(syllabus_outcomes()) != len(los):
        bad.append(f"learning outcomes: {len(los)} in tutorials.yaml, {len(syllabus_outcomes())} in course/syllabus.md")

    # Revision goals: the numbered items under "## Change", and the highest item number.
    goals_text = (SITE / "REVISION-GOALS.md").read_text(encoding="utf-8").split("## Change", 1)[-1]
    goals = re.findall(r"^(\d+)\. \*\*", goals_text, re.M)
    agree("revision goals", len(goals), max((int(g) for g in goals), default=0), "the highest goal number")

    # Pages a reader can open: ledger rows, and the checker's own page list.
    rows = ledger_rows()
    agree("pages", len(rows), checker_pages(), "the checker's page list")
    c["revised pages"] = sum(r["edition"] == "revised" for r in rows)
    c["pages checked by a person"] = sum(r["checked_by"] != "AI only" for r in rows)

    # Files: tracked in the index, and in the last commit (they differ only before a commit).
    agree("files", git_files(["git", "ls-files", "."]), git_files(["git", "ls-tree", "-r", "--name-only", "HEAD", "."]),
          "the files in the last commit (commit first)")
    return c, bad


# How paper.md states each number. {n} is the number; the phrase must appear verbatim.
PHRASES = {
    "weeks": "{n} weeks",
    "lectures": "{n} lectures",
    "presentations": "{n} interactive presentations",
    "decks with pieces": "{n} of them with practice pieces",
    "labs": "{n} Thursday lab handouts",
    "finite element labs": "{n} for finite element labs",
    "project labs": "{n} for project labs",
    "lab keys": "with keys for {n} of them",
    "tutorials": "{n} step-by-step tutorials",
    "homework keys": "keys for {n} homework sets",
    "learning outcomes": "{n} learning outcomes",
    "revision goals": "{n} revision goals",
    "pages": "Of its {n} pages",
    "revised pages": "{n} have been revised",
}

# Facts about the course that are not counts: the phrase in paper.md, and the
# page in the course that states it (a regular expression that must match there).
FACTS = [
    ("three 50-minute lectures", "docs/course/fall-2026-semester-calendar.md",
     r"Monday, Wednesday and Friday, 12:00 to 12:50 pm"),
    ("a Thursday lab", "docs/course/fall-2026-semester-calendar.md", r"\*\*Labs:\*\* Thursdays"),
    ("at least three distinct machine elements", "docs/project/index.md",
     r"at least \*\*three distinct machine elements\*\*"),
    ("15 dollars or less before tax", "docs/project/index.md", r"\\\$15 or less before tax"),
    ("each student defends orally", "docs/project/oral-defense-rubric.md", r"Every student defends the team's project alone"),
    ("recorded by a teaching assistant", "docs/weeks/week-02/lab-2.md", r"recorded by a teaching assistant"),
    ("Ansys Workbench", "docs/weeks/week-02/lab-2.md", r"Ansys\s+Workbench"),
]

# Facts about how the labs ran in Fall 2026, from the student template on main:
# the phrase in paper.md, the file on main, and a pattern that must match there.
FACTS_MAIN = [
    ("an engine piston in fatigue", "labs/README.md", r"Lab 8, fatigue of an engine piston"),
    ("topology optimization of a beam", "labs/README.md", r"Lab 9 is topology optimization of a beam"),
    ("a gear pair with a slider-crank", "labs/README.md", r"Lab 11, moving parts: a gear pair and a slider-crank"),
    ("not reassembled into working order", "project/README.md", r"not reassembled into a working tool"),
]
# "From Lab 5 on, the finite element labs ... followed a walkthrough video and handed in screenshots."
SHORT_FORM_LABS = (5, 8, 9, 11, 12, 13)

# The same account of how the labs ran is on the home page ("Two editions"); the two must agree.
FACTS += [
    ("From Lab 5 on, the finite element labs ran in a shorter form", "docs/index.md",
     r"From Lab 5 on,\s+the finite element labs ran in a shorter form"),
    ("an engine piston in fatigue", "docs/index.md", r"an engine piston in fatigue"),
    ("topology optimization of a beam", "docs/index.md", r"topology optimization of a beam"),
    ("a gear pair with a slider-crank", "docs/index.md", r"a gear pair and a slider-crank"),
    ("walkthrough video", "docs/index.md", r"walkthrough\s+video"),
]


def check_paper(c: dict) -> list[str]:
    text = re.sub(r"\s+", " ", PAPER.read_text(encoding="utf-8"))
    bad = []
    for name, phrase in PHRASES.items():
        want = phrase.format(n=f"{c[name]:,}")
        if want not in text:
            stated = re.findall(re.escape(phrase).replace(r"\{n\}", r"([\d,]+)"), text)
            bad.append(f"{name}: counted {c[name]:,}, paper.md says {stated or 'nothing'} (phrase '{phrase}')")
    if c["exam papers"] == 0 and c["practice exams"] == 0:
        wants = ["no exam papers"]
    else:
        wants = [f"{c[k]} {word}{'' if c[k] == 1 else 's'}"
                 for k, word in (("exam papers", "exam paper"), ("practice exams", "practice exam")) if c[k]]
    for want in wants:
        if want not in text:
            bad.append(f"exams: counted {c['exam papers']} exam papers and {c['practice exams']} practice exams, "
                       f"paper.md does not say '{want}'")
    for label in syllabus_outcomes() or ["(no labels found in course/syllabus.md)"]:
        plain = label.lower().replace("shear/moment", "shear and moment").replace("loadings", "loading")
        if plain not in text.lower():
            bad.append(f"learning outcome '{label}': paper.md does not say '{plain}'")
    chapters = {int(n) for n in re.findall(r"§(\d+)-", (DOCS / "topics" / "index.md").read_text(encoding="utf-8"))}
    if f"chapters {number_list(chapters)}" not in text:
        bad.append(f"the By topic page cites Shigley chapters {number_list(chapters)}; paper.md does not say so")
    decks = [p.name for p in presentations()]
    if "Before every lecture after the first" in text and not (
            c["presentations"] == c["lectures"] - 1 and not any(DECK.match(d).group(1) == "1" for d in decks)
            and all("pre-class" in d for d in decks)):
        bad.append("'Before every lecture after the first': the decks are no longer one pre-class deck per lecture from L2 on")
    log = subprocess.run(["git", "log", "--all", "--format=%B"], cwd=SITE, capture_output=True, text=True).stdout
    models = sorted(set(re.findall(r"Claude Opus \d+\.\d+", log)), key=lambda m: [int(x) for x in m.split()[-1].split(".")])
    if " and ".join(models) not in text:
        bad.append(f"commits name {' and '.join(models)}; paper.md does not say so")
    for phrase, source, pattern in FACTS_MAIN:
        page = git_show(source)
        if phrase not in text:
            bad.append(f"fact: paper.md no longer says '{phrase}'; remove it from FACTS_MAIN or restore it")
        elif page is None:
            bad.append(f"fact: cannot check '{phrase}': fetch the main branch (git fetch origin main)")
        elif not re.search(pattern, page):
            bad.append(f"fact: '{phrase}' is no longer stated in {source} on main")
    for n in SHORT_FORM_LABS:
        page = git_show(f"labs/lab-{n:02d}/README.md") or ""
        if not (re.search(r"walkthrough video", page, re.I) and re.search(r"screenshot", page, re.I)):
            bad.append(f"Lab {n}: labs/lab-{n:02d}/README.md on main no longer has a walkthrough video and screenshots")
    n = c["pages checked by a person"]
    checked = "no page has a recorded check by a person" if n == 0 else f"{n} pages have a recorded check by a person"
    if checked not in text:
        bad.append(f"pages checked by a person: counted {n}, paper.md does not say '{checked}'")
    for phrase, source, pattern in FACTS:
        page = SITE / source
        if phrase not in text:
            bad.append(f"fact: paper.md no longer says '{phrase}'; remove it from FACTS or restore it")
        elif not page.exists() or not re.search(pattern, page.read_text(encoding="utf-8")):
            bad.append(f"fact: '{phrase}' is no longer stated in {source}; find its new home or change the paper")
    if not re.search(r"[Cc]ounted on \d{1,2} \w+ \d{4}", text):
        bad.append("paper.md does not say what date the numbers were counted ('counted on D Month YYYY')")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--counts", action="store_true", help="print the counts and stop")
    args = ap.parse_args()
    c, bad = count()
    for name, value in c.items():
        print(f"{name:>26}: {value:,}")
    if not args.counts:
        bad += check_paper(c)
    for b in bad:
        print("MISMATCH", b)
    print(f"{len(bad)} mismatch(es)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
