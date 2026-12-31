"""Checks for the project brief, the rubric, the deliverable pages and the
project labs.

1. The deliverables named in the brief's deliverables table and the ones the
   rubric scores (its headings and its summary table) must be the same list.
2. In the rubric, the items of each row add up to the row's points, the rows add
   up to the deliverable's points, and the deliverables add up to the team
   total. The oral defense levels are checked the same way.
3. Every deliverable page links the brief and the rubric.
4. Every number stated in a project lab key is recomputed here, checked a second
   way, and found on the page where it is written.
5. The word count of the brief and of each deliverable page is printed.

Exits non-zero on any failure.

Run from anywhere:  python check_project.py
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEEKS = HERE.parent / "weeks"
BRIEF, RUBRIC, DEFENSE = HERE / "index.md", HERE / "rubric.md", HERE / "oral-defense-rubric.md"
P_PAGES = ["p1-product-selection.md", "p2-teardown.md", "p3-analysis.md",
           "p4-report-and-video.md"]
failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def section(text: str, heading: str) -> str:
    level = heading.split(" ", 1)[0]
    m = re.search(rf"^{re.escape(heading)}[^\n]*\n(.*?)(?=^{level} |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def table_rows(text: str) -> list[list[str]]:
    """Body rows of every markdown table in text, as lists of cell strings."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def name(cell: str) -> str:
    """'[P1, product selection](p1.md)' or '**P1, product selection (10 points)**'
    -> 'P1, product selection'."""
    cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    cell = re.sub(r"[*_]", "", cell)
    cell = re.sub(r"\s*\(.*?\)\s*$", "", cell)
    return cell.split(",")[0].strip().lower()


def words(text: str) -> int:
    """Words a reader sees: no front matter, comments, link targets, image alt
    text, HTML tags, attribute lists or the Shigley link block."""
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    text = text.split("<!-- shigley-links -->")[0]
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\{[^}]*\}", " ", text)
    return sum(1 for tok in text.split() if re.search(r"[A-Za-z0-9]", tok))


# ------------------------------------------------ 1. the two deliverable lists
brief_rows = table_rows(section(read(BRIEF), "## The deliverables"))
brief_list = [name(r[0]) for r in brief_rows[1:]]
rubric_text = read(RUBRIC)
heads = re.findall(r"^## (.+)$", rubric_text, re.M)
rubric_heads = [name(h) for h in heads]
summary = table_rows(rubric_text.split("\n## ", 1)[0])[1:]
rubric_summary = [name(r[0]) for r in summary if not r[0].startswith("**")]
print("Deliverables named in the brief: ", ", ".join(brief_list))
print("Deliverables scored in the rubric:", ", ".join(rubric_heads))
if sorted(brief_list) != sorted(rubric_heads):
    fail(f"brief and rubric headings differ: {sorted(set(brief_list) ^ set(rubric_heads))}")
if sorted(rubric_summary) != sorted(rubric_heads):
    fail(f"rubric summary table and headings differ: {sorted(set(rubric_summary) ^ set(rubric_heads))}")

# ------------------------------------------------ 2. the rubric's arithmetic
totals = {}
for r in summary:
    m = re.match(r"(\d+)", r[1].strip("* "))
    if m and not r[0].startswith("**"):
        totals[name(r[0])] = int(m.group(1))
team_total = sum(v for k, v in totals.items() if k.startswith("p"))
stated_total = int(re.search(r"\*\*Team total\*\*\s*\|\s*\*\*(\d+)\*\*", rubric_text).group(1))
print(f"\nTeam deliverables: {team_total} points (stated {stated_total})")
if team_total != stated_total:
    fail(f"team deliverables add to {team_total}, the table says {stated_total}")
for head in heads:
    key = name(head)
    if not key.startswith("p"):
        continue
    stated = int(re.search(r"\((\d+) points\)", head).group(1))
    rows = table_rows(section(rubric_text, "## " + head))[1:]
    row_sum = 0
    for label, items in rows:
        pts = int(re.search(r"\((\d+)\)\s*$", label).group(1))
        item_pts = [int(x) for x in re.findall(r"\((\d+)(?:, all or nothing)?\)", items)]
        row_sum += pts
        if sum(item_pts) != pts:
            fail(f"{head}: row {label!r} items add to {sum(item_pts)}, not {pts}")
    print(f"  {head}: rows add to {row_sum}")
    if row_sum != stated or totals.get(key) != stated:
        fail(f"{head}: rows add to {row_sum}; heading {stated}; summary {totals.get(key)}")

levels = table_rows(section(read(DEFENSE), "## Rubric"))[1:]
top = 0
for row in levels:
    pts = [int(x) for x in re.search(r"\(([\d, ]+)\)", row[0]).group(1).split(",")]
    top += pts[0]
    for lvl, p in zip((4, 3, 2, 1, 0), pts):  # each level is lvl/4 of the row
        if p * 4 != pts[0] * lvl:
            fail(f"oral defense row {row[0]!r}: level {lvl} is {p}, not {pts[0] * lvl / 4}")
print(f"  Oral defense: six rows, top levels add to {top}")
if top != 100 or len(levels) != 6:
    fail(f"oral defense rows add to {top} over {len(levels)} rows")
if re.search(r"level 3 on the 20-point row is 15 points", read(DEFENSE)) and 20 * 3 / 4 != 15:
    fail("oral defense example")

# ------------------------------------------------ 3. P pages link brief and rubric
for page in P_PAGES:
    text = read(HERE / page)
    for target in ("index.md", "rubric.md"):
        if f"]({target}" not in text:
            fail(f"{page} does not link {target}")

# ------------------------------------------------ 4. numbers in the lab keys
rows_out = []


def find_line(path: Path, text: str):
    for n, line in enumerate(read(path).splitlines(), 1):
        if text in line:
            return n
    return None


def check(label: str, path: Path, text: str, written: float, computed: float, decimals: int):
    """written: the number as printed; computed: recomputed here; the tolerance
    is half the last printed digit."""
    line = find_line(path, text)
    ok = line is not None and abs(written - computed) <= 0.5 * 10 ** (-decimals) + 1e-9
    rows_out.append((label, f"{path.relative_to(HERE.parent).as_posix()}:{line or '??'}",
                     written, round(computed, decimals + 2), "ok" if ok else "MISMATCH"))
    if not ok:
        fail(f"{label}: {path.name} line {line} says {written}, recomputed {computed:.4g}")


def second(label: str, value: float, expected: float, rel: float = 1e-9):
    """A second-way check that does not read any page."""
    ok = math.isclose(value, expected, rel_tol=rel, abs_tol=1e-12)
    rows_out.append((label, "(second way)", round(value, 6), round(expected, 6),
                     "ok" if ok else "MISMATCH"))
    if not ok:
        fail(f"{label}: {value} against {expected}")


def lab9() -> None:
    """Lab 9 key: the load examples and the pencil-sharpener crank shaft."""
    key = WEEKS / "week-09" / "lab-9-key.md"
    P, rpm = 120.0, 1500.0                     # W, rev/min
    T_motor = P / (rpm * 2 * math.pi / 60)     # N m
    check("Lab 9 nameplate torque (N m)", key, r"$T = P/\omega = 0.764$", 0.764, T_motor, 3)
    second("Lab 9 nameplate torque, T = 9.549 P/n", 60 / (2 * math.pi) * P / rpm, T_motor)
    W = 4.2 * 9.81
    check("Lab 9 handle load (N)", key, r"$4.2 \times 9.81 = 41.2$", 41.2, W, 1)
    check("Lab 9 design load, factor 2 (N)", key, r"the design load is $82.4$", 82.4, 2 * W, 1)

    F, R, a, L, d, dr, b = 60.0, 45.0, 20.0, 30.0, 6.0, 5.4, 4.0   # N, mm
    T = F * R
    Rn, Rf = F * (a + L) / L, F * a / L
    Mb, Mg = F * a, F * (a - b)
    check("Lab 9 torque (N mm)", key, r"= 2700\ \text{N mm}$", 2700, T, 0)
    check("Lab 9 near reaction (N)", key, r"60(50)/30 = 100$ N", 100, Rn, 0)
    check("Lab 9 far reaction (N)", key, r"60(20)/30 = 40$ N", 40, Rf, 0)
    second("Lab 9 vertical equilibrium, R_near - R_far - F", Rn - Rf - F, 0.0)
    check("Lab 9 moment at near bushing (N mm)", key, r"$M = Fa = 1200$ N mm", 1200, Mb, 0)
    check("Lab 9 moment at groove (N mm)", key, r"$M = 60(20 - 4) = 960$ N mm", 960, Mg, 0)
    check("Lab 9 groove moment, far side (N mm)", key, r"$40(34) - 100(4) = 960$", 960,
          Rf * (L + b) - Rn * b, 0)
    second("Lab 9 groove moment, both sides agree", Rf * (L + b) - Rn * b, Mg)

    def stresses(M, dia):
        k = math.pi * dia ** 3
        sig, tau = 32 * M / k, 16 * T / k
        return sig, tau, math.sqrt(sig ** 2 + 3 * tau ** 2), 16 / k * math.sqrt(4 * M ** 2 + 3 * T ** 2)

    sg, tg, vg, vg2 = stresses(Mg, dr)
    _, _, vb, vb2 = stresses(Mb, d)
    check("Lab 9 bending stress at groove (MPa)", key, r"= 62.1$ MPa", 62.1, sg, 1)
    check("Lab 9 shear stress at groove (MPa)", key, r"= 87.3$ MPa", 87.3, tg, 1)
    check("Lab 9 von Mises at groove (MPa)", key, r"3\tau^2} = 164$ MPa", 164, vg, 0)
    check("Lab 9 von Mises in the table (MPa)", key, r"$\sigma' = 164$ MPa at the groove root", 164, vg, 0)
    second("Lab 9 von Mises at groove, (16/pi d^3) sqrt(4M^2 + 3T^2)", vg2, vg)
    check("Lab 9 von Mises at bushing face (MPa)", key, r"the same formula gives $124$ MPa", 124, vb, 0)
    second("Lab 9 von Mises at bushing, second formula", vb2, vb)
    second("Lab 9 the groove governs (1 if so)", float(vg > vb), 1.0)
    n = 250 / vg
    check("Lab 9 factor of safety", key, r"$n = S_y/\sigma' = 250/164 = 1.5$", 1.5, n, 1)
    check("Lab 9 factor of safety in the table", key, r"$n = 1.5$ with the assumed", 1.5, n, 1)
    check("Lab 9 n at S_y = 170 MPa", key, r"from 1.0 to 2.4", 1.0, 170 / vg, 1)
    check("Lab 9 n at S_y = 400 MPa", key, r"from 1.0 to 2.4", 2.4, 400 / vg, 1)
    second("Lab 9 n scales with S_y: n(400)/n(170)", (400 / vg) / (170 / vg), 400 / 170)
    M_arm, t, w = F * 40, 3.0, 8.0
    Z = t * w ** 2 / 6
    check("Lab 9 crank arm moment (N mm)", key, r"$M = 2400$ N mm", 2400, M_arm, 0)
    check("Lab 9 crank arm section modulus (mm^3)", key, r"$32\ \text{mm}^3$", 32, Z, 0)
    check("Lab 9 crank arm stress (MPa)", key, r"$\sigma = 75.0$ MPa", 75.0, M_arm / Z, 1)
    second("Lab 9 crank arm stress, Mc/I", M_arm * (w / 2) / (t * w ** 3 / 12), M_arm / Z)


LAB_CHECKS = [lab9]  # one function per lab key with numbers
for fn in LAB_CHECKS:
    fn()

if rows_out:
    print("\nNumbers in the lab keys")
    w = max(len(r[0]) for r in rows_out)
    for r in rows_out:
        print(f"  {r[0]:<{w}}  {r[1]:<34} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")

# ------------------------------------------------ 5. word counts
print("\nWords a reader sees")
for page in ["index.md"] + P_PAGES:
    n = words(read(HERE / page))
    flag = "  (over the 1,000 the brief aims for)" if page == "index.md" and n > 1000 else ""
    print(f"  {page:<28} {n:>5}{flag}")

if failures:
    print("\nFAILED")
    for f in failures:
        print("  " + f)
    sys.exit(1)
print("\nAll checks passed.")
