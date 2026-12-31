"""Checks for the project brief, the rubric, the deliverable pages and the
project labs.

1. The deliverables named in the brief's deliverables table and the ones the
   rubric scores (its headings and its summary table) must be the same list.
2. In the rubric, the items of each row add up to the row's points, the rows add
   up to the deliverable's points, and the deliverables add up to the team
   total. The oral defense levels are checked the same way.
3. Every deliverable page links the brief and the rubric.
4. Every number stated in a project lab key or on the oral defense pages is
   recomputed here, checked a second way, and found on the page where it is
   written. The Lab 10 and Lab 14 keys' model values come from
   ccx_lab10_crank_arm.json, which ccx_lab10_crank_arm.py writes from CalculiX.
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


def lab10() -> None:
    """Lab 10 key: the crank-arm checkpoint, against the CalculiX results that
    ccx_lab10_crank_arm.py wrote, and against beam theory."""
    import json
    key = WEEKS / "week-10" / "lab-10-key.md"
    run = json.loads(read(HERE / "ccx_lab10_crank_arm.json"))
    F, L, w, t, x = 60.0, 40.0, 8.0, 3.0, 8.0          # N, mm
    E, nu = 200_000.0, 0.3                               # MPa
    I, Z = t * w ** 3 / 12, t * w ** 2 / 6
    check("Lab 10 hand stress at the root (MPa)", key, r"$\sigma = Mc/I = 75.0$ MPa", 75.0, F * L / Z, 1)
    second("Lab 10 root stress agrees with the Lab 9 key's 75.0 MPa", F * L * (w / 2) / I, 75.0)
    s_hand = F * (L - x) * (w / 2) / I
    check("Lab 10 hand stress at x = 8 mm (MPa)", key, r"hand value is $\sigma = 60.0$ MPa", 60.0, s_hand, 1)
    second("Lab 10 stress at x = 8 mm, M/Z", F * (L - x) / Z, s_hand)
    meshes = run["meshes"]
    labels = {160: "| 1 | 2 mm | 160 |", 1280: "| 2 | 1 mm | 1280 |", 10240: "| 3 | 0.5 mm | 10 240 |"}
    for m in meshes:
        tag = labels.get(m["elements"])
        if tag is None:
            continue
        line = next((ln for ln in read(key).splitlines() if ln.startswith(tag)), "")
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 7:
            fail(f"Lab 10 key: no table row for the {m['elements']}-element mesh")
            continue
        check(f"Lab 10 sigma_x at x = 8 mm, {m['elements']} elements (MPa)", key, tag,
              float(cells[3].split()[0]), m["sigma_xx_read_MPa"], 1)
        check(f"Lab 10 von Mises at the root corner, {m['elements']} elements (MPa)", key, tag,
              float(cells[5].split()[0]), m["vm_root_corner_MPa"], 1)
        second(f"Lab 10 the corner node is on the fixed face, x = 0, {m['elements']} elements",
               m["root_corner_at_mm"][0] + 1.0, 1.0)
        if "change_read_pct" in m:
            check(f"Lab 10 change at x = 8 mm, {m['elements']} elements (%)", key, tag,
                  float(cells[4].split()[0]), m["change_read_pct"], 2)
            check(f"Lab 10 change at the root corner, {m['elements']} elements (%)", key, tag,
                  float(cells[6].split()[0]), m["change_corner_pct"], 0)
        second(f"Lab 10 CalculiX against beam theory at x = 8 mm, {m['elements']} elements (within 0.1 %)",
               float(abs(m["sigma_xx_read_MPa"] - s_hand) / s_hand < 1e-3), 1.0)
        second(f"Lab 10 reaction balances the 60 N, {m['elements']} elements", -m["reaction_N"][1], F, 1e-6)
        second(f"Lab 10 reaction moment balances F L, {m['elements']} elements", -m["reaction_moment_z_Nmm"], F * L, 1e-5)
    coarse = meshes[0]
    check("Lab 10 largest von Mises on the coarsest mesh (MPa)", key, "the largest (76.9 MPa) sits one element in",
          76.9, coarse["vm_peak_MPa"], 1)
    second("Lab 10 that largest value is one element (2 mm) in from the root", coarse["vm_peak_at_mm"][0], coarse["size_mm"])
    second("Lab 10 on the finer meshes the largest value is the root corner (1 if so)",
           float(all(m["vm_peak_MPa"] == m["vm_root_corner_MPa"] for m in meshes[1:])), 1.0)
    peaks = [m["vm_root_corner_MPa"] for m in meshes]
    second("Lab 10 the root corner climbs at every refinement (1 if so)",
           float(all(b > a for a, b in zip(peaks, peaks[1:]))), 1.0)
    fine = [m for m in meshes if m["elements"] == 10240][0]
    check("Lab 10 reaction force (N)", key, r"The reactions are 60.0 N and 2400 N mm", 60.0, -fine["reaction_N"][1], 1)
    check("Lab 10 reaction moment (N mm)", key, r"The reactions are 60.0 N and 2400 N mm", 2400, -fine["reaction_moment_z_Nmm"], 0)
    check("Lab 10 tip displacement, CalculiX (mm)", key, r"moves 0.0511 mm", 0.0511, fine["tip_uy_mm"], 4)
    tb = F * L ** 3 / (3 * E * I)
    ts = F * L / (5 / 6 * E / (2 * (1 + nu)) * w * t)
    check("Lab 10 tip displacement, bending (mm)", key, r"$FL^3/(3EI) = 0.0500$ mm", 0.0500, tb, 4)
    check("Lab 10 tip displacement, shear (mm)", key, r"plus 0.0016 mm", 0.0016, ts, 4)
    second("Lab 10 CalculiX tip within 2 % of beam bending plus shear",
           float(abs(fine["tip_uy_mm"] - (tb + ts)) / (tb + ts) < 0.02), 1.0)
    d = (abs(fine["sigma_xx_read_MPa"]) - s_hand) / s_hand * 100
    check("Lab 10 Delta_% at x = 8 mm", key, r"$\Delta_\% = 0.0$ percent", 0.0, d, 1)


def lab14() -> None:
    """Lab 14 key: the screening arithmetic and the example findings row."""
    import json
    key = WEEKS / "week-14" / "lab-14-key.md"
    text = read(key)
    block, headline, change = 22 * 60, 15, 5            # s
    check("Lab 14 screening block (s)", key, "The screening runs 22 minutes, 1320 seconds", 1320, block, 0)
    for n in range(10, 15):
        cap = block // n - (headline + change)
        total = n * (cap + headline + change)
        m = re.search(rf"^\| {n} \| (\d+) s \| (\d+) s \|$", text, re.M)
        if not m:
            fail(f"Lab 14 key: no screening row for {n} teams")
            continue
        check(f"Lab 14 highlight for {n} teams (s)", key, m.group(0), int(m.group(1)), cap, 0)
        check(f"Lab 14 screening total for {n} teams (s)", key, m.group(0), int(m.group(2)), total, 0)
        second(f"Lab 14 {n} teams fit in the block, and one more second each would not (1 if so)",
               float(total <= block < n * (cap + 1 + headline + change)), 1.0)
    two_min = 12 * (120 + headline + change)
    check("Lab 14 two-minute highlights, 12 teams (s)", key, "140 s a team, 1680 s in all", 1680, two_min, 0)
    second("Lab 14 two-minute highlights overrun the block (1 if so)", float(two_min > block), 1.0)
    run = json.loads(read(HERE / "ccx_lab10_crank_arm.json"))
    meshes = run["meshes"]
    hand_x8, hand_root = run["hand"]["sigma_read_MPa"], run["hand"]["sigma_root_MPa"]
    check("Lab 14 example, hand value (MPa)", key, "| Hand value | 60.0 MPa |", 60.0, hand_x8, 1)
    check("Lab 14 example, model value (MPa)", key, "| Model value, finest mesh | 60.0 MPa |", 60.0,
          meshes[-1]["sigma_xx_read_MPa"], 1)
    d = (abs(meshes[-1]["sigma_xx_read_MPa"]) - hand_x8) / hand_x8 * 100
    check("Lab 14 example, Delta_%", key, "| $\\Delta_\\%$ | 0.0 percent |", 0.0, d, 1)
    check("Lab 14 example, hand value at the root (MPa)", key, "the hand value at the root, 75.0 MPa", 75.0, hand_root, 1)
    second("Lab 14 root value, 60 N x 40 mm / (3 x 8^2 / 6)", 60 * 40 / (3 * 8 ** 2 / 6), hand_root)
    for k, written in enumerate((73, 91, 117)):
        check(f"Lab 14 example, root corner on mesh {k + 1} (MPa)", key, "(73, 91, 117 MPa)", written,
              meshes[k]["vm_root_corner_MPa"], 0)


def defense() -> None:
    """Oral defense: the timing of one appointment and the Fall 2026 slot count."""
    page, notes = DEFENSE, HERE / "oral-defense-examiners.md"
    rows = table_rows(section(read(page), "## The questions"))[1:]
    minutes = [float(r[1].split()[0]) for r in rows]
    asked = sum(minutes)
    check("Oral defense, minutes of questions", page, "about nine and a half of them questions", 9.5, asked, 1)
    second("Oral defense, 2 + 5 x 1.5 minutes", 2 + 5 * 1.5, asked)
    second("Oral defense, the questions fit in 12 minutes (1 if so)", float(asked < 12), 1.0)
    slots = 4 * (3 * 60 // 12) * 2
    check("Oral defense, Fall 2026 slots", notes, "120 slots for a cohort of about 96", 120, slots, 0)
    second("Oral defense slots, 4 blocks x 3 h x 2 pairs / 0.2 h", 4 * 3 * 2 / (12 / 60), slots)
    second("Oral defense, slots cover the cohort of 96 (1 if so)", float(slots >= 96), 1.0)


LAB_CHECKS = [lab9, lab10, lab14, defense]  # one function per key with numbers
for fn in LAB_CHECKS:
    fn()

if rows_out:
    print("\nNumbers in the lab keys and the defense pages")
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
