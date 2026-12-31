#!/usr/bin/env python3
"""Figures for the DI teardown design-project brief (assessments/final-design-project.md).

The Canvas page for this project was a wall of text with no visual anchor. These
three figures give it the structure Doumont argues for: each one carries a single
message, stated as the text caption under the image in final-design-project.md
(captions are text, never pixels: PR 80, PR 98), and the page reads top-down as
what-you-do -> when -> what-you-are-looking-for.

  project-arc.png     the four phases, what each produces, which LO it serves
  project-gantt.png   the semester timeline against exam windows and lab slots
  element-map.png     the machine elements a typical teardown exposes

Milestone and lab dates come from
calendar/example-schedules/schedule-d-lecture-by-lecture-consolidated.md and must
stay in step with the deliverable table in final-design-project.md.

Usage:
    python assessments/figures/make_project_figures.py
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent

NAVY = "#002E5D"
ROYAL = "#0047BA"
TINT = "#D8E4F0"
WARM = "#8A4B00"
GRAY = "#5c5c5c"
RULE = "#c9c9c9"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": RULE,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "figure.facecolor": "white",
    }
)


# ---------------------------------------------------------------------------
# 1. The project arc
# ---------------------------------------------------------------------------

PHASES = [
    (
        "1 · Choose",
        "Weeks 2-3",
        "Buy one product at DI\nthat holds three or more\nmachine elements",
        "Deliverable P1",
        "LO 9",
    ),
    (
        "2 · Tear down",
        "Weeks 3-6",
        "Open it on video, name and\nphotograph every element,\ndraw the load path",
        "Deliverable P2",
        "LO 1, 9",
    ),
    (
        "3 · Analyze",
        "Weeks 7-11",
        "Idealize one component,\nhand-calculate its critical\nsection, build the first\nFEA model at Lab 10",
        "Deliverable P3",
        "LO 2-6, 7, 8",
    ),
    (
        "4 · Validate",
        "Weeks 12-15",
        "Converge the mesh, reconcile\nagainst the hand calc,\nexplain the disagreement",
        "Deliverables P4a, P4",
        "LO 7, 8, 9",
    ),
]


def project_arc():
    fig, ax = plt.subplots(figsize=(11, 3.5))
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1)
    ax.axis("off")

    for i, (name, when, body, deliverable, los) in enumerate(PHASES):
        left = i + 0.04
        width = 0.92
        ax.add_patch(
            mpatches.FancyBboxPatch(
                (left, 0.12),
                width,
                0.74,
                boxstyle="round,pad=0.012,rounding_size=0.03",
                facecolor="white",
                edgecolor=ROYAL if i % 2 == 0 else NAVY,
                linewidth=1.4,
            )
        )
        cx = left + width / 2
        ax.text(cx, 0.775, name, ha="center", fontsize=11.5, fontweight="bold", color=NAVY)
        ax.text(cx, 0.705, when, ha="center", fontsize=8.5, color=GRAY)
        ax.text(cx, 0.44, body, ha="center", va="center", fontsize=9, color="#141414")
        ax.text(cx, 0.235, deliverable, ha="center", fontsize=9, fontweight="bold", color=ROYAL)
        ax.text(cx, 0.165, los, ha="center", fontsize=8, color=WARM)

        if i < len(PHASES) - 1:
            ax.annotate(
                "",
                xy=(i + 1.03, 0.49),
                xytext=(i + 0.97, 0.49),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.8),
            )

    fig.savefig(OUT / "project-arc.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 2. Semester Gantt
# ---------------------------------------------------------------------------

D = dt.date

PHASE_BARS = [
    ("Choose the product", D(2026, 9, 8), D(2026, 9, 18), ROYAL),
    ("Tear it down (video required)", D(2026, 9, 18), D(2026, 10, 14), ROYAL),
    ("Idealize + hand calculations", D(2026, 10, 12), D(2026, 11, 13), NAVY),
    ("Build the FEA model", D(2026, 11, 5), D(2026, 11, 13), NAVY),
    ("Converge + reconcile", D(2026, 11, 13), D(2026, 12, 11), NAVY),
]

MILESTONES = [
    ("P1", D(2026, 9, 18), "Selection sheet + memo"),
    ("P2", D(2026, 10, 14), "Teardown package"),
    ("P3", D(2026, 11, 13), "Hand calcs + first FEA model"),
    ("P4a", D(2026, 12, 9), "Showcase video"),
    ("P4", D(2026, 12, 11), "Final analysis package"),
]

SUPPORT = [
    ("Lab 4, teardown bazaar", D(2026, 9, 24)),
    ("Lab 7, project studio", D(2026, 10, 15)),
    ("Lab 9, idealization scope posted", D(2026, 10, 29)),
    ("Lab 10, FEA studio", D(2026, 11, 5)),
    ("L35, showcase, part 1", D(2026, 11, 23)),
    ("Lab 14, showcase, part 2", D(2026, 12, 10)),
]

EXAMS = [
    ("Exam 1", D(2026, 10, 8), D(2026, 10, 10)),
    ("Exam 2", D(2026, 11, 6), D(2026, 11, 7)),
    ("Exam 3", D(2026, 12, 12), D(2026, 12, 17)),
]


def gantt():
    """Phases as labeled rows, deadlines and support sessions on their own rows.

    Bar labels sit outside the bars (left gutter) rather than inside them: a
    short bar cannot hold its own caption, and text spilling past the bar edge
    onto white is unreadable.
    """
    fig, ax = plt.subplots(figsize=(12, 5.8))

    n = len(PHASE_BARS)
    milestone_y = -2.0
    support_y = -1.0

    # Exam windows as background bands, so the pile-ups are visible at a glance.
    for label, start, end in EXAMS:
        ax.axvspan(start, end + dt.timedelta(days=1), color="#F6E7C7", zorder=0)
        ax.text(
            start + dt.timedelta(days=0.6),
            n - 0.35,
            label,
            fontsize=8.5,
            color=WARM,
            ha="left",
            va="bottom",
            fontweight="bold",
        )

    for i, (label, start, end, color) in enumerate(PHASE_BARS):
        y = n - 1 - i
        ax.barh(y, (end - start).days, left=start, height=0.44, color=color,
                alpha=0.9, zorder=2)

    # Deadlines. Labels alternate above/below so P4a and P4 (48 h apart) do not
    # collide; the legend under the axes carries the full names.
    for i, (tag, day, _) in enumerate(MILESTONES):
        ax.plot([day], [milestone_y], marker="D", markersize=9, color="#B3242B",
                zorder=4, clip_on=False)
        ax.annotate(
            tag,
            xy=(day, milestone_y),
            xytext=(0, -17 if i % 2 == 0 else 11),
            textcoords="offset points",
            ha="center",
            va="top" if i % 2 == 0 else "bottom",
            fontsize=9.5,
            fontweight="bold",
            color="#B3242B",
        )

    for i, (label, day) in enumerate(SUPPORT):
        ax.plot([day], [support_y], marker="^", markersize=8, color=GRAY,
                zorder=4, clip_on=False)
        ax.annotate(
            label,
            xy=(day, support_y),
            xytext=(0, 9 if i % 2 == 0 else -8),
            textcoords="offset points",
            ha="center",
            va="bottom" if i % 2 == 0 else "top",
            fontsize=7.6,
            color=GRAY,
        )

    ax.set_yticks(list(range(n))[::-1] + [support_y, milestone_y])
    ax.set_yticklabels(
        [b[0] for b in PHASE_BARS] + ["Class sessions", "Graded deadlines"],
        fontsize=9.5,
    )
    for tick, color in zip(
        ax.get_yticklabels(), [NAVY] * n + [GRAY, "#B3242B"]
    ):
        tick.set_color(color)
        tick.set_fontweight("bold")

    ax.set_ylim(milestone_y - 0.85, n - 0.3)
    ax.set_xlim(D(2026, 8, 31), D(2026, 12, 19))
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%B"))
    ax.xaxis.set_minor_locator(mdates.WeekdayLocator(byweekday=mdates.MO))
    ax.grid(axis="x", which="minor", color="#f0f0f0", zorder=0)
    ax.grid(axis="x", which="major", color=RULE, zorder=0)
    ax.tick_params(axis="y", length=0)
    for spine in ("left", "right", "top"):
        ax.spines[spine].set_visible(False)

    legend = "     ".join(f"{tag}: {what}" for tag, _, what in MILESTONES)
    fig.text(0.01, -0.04, legend, fontsize=8.4, color=GRAY)

    fig.savefig(OUT / "project-gantt.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3. What counts as a machine element
# ---------------------------------------------------------------------------

ELEMENTS = [
    ("Gears", "ratio, tooth bending,\nsurface durability", "Ch. 13-14", ROYAL),
    ("Shafts & keys", "combined bending +\ntorsion, stress risers", "Ch. 7", NAVY),
    ("Bearings\n& bushings", "load rating, life,\nfits", "Ch. 11", ROYAL),
    ("Springs", "rate, surge,\nfatigue", "Ch. 10", NAVY),
    ("Fasteners\n& joints", "preload, joint\nstiffness, bolt fatigue", "Ch. 8", ROYAL),
    ("Housings\n& brackets", "load path, section\nproperties, deflection", "Ch. 3-4", NAVY),
]


def element_map():
    fig, ax = plt.subplots(figsize=(11, 2.9))
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 1)
    ax.axis("off")

    for i, (name, what, chapter, color) in enumerate(ELEMENTS):
        left = i + 0.05
        ax.add_patch(
            mpatches.FancyBboxPatch(
                (left, 0.1),
                0.9,
                0.8,
                boxstyle="round,pad=0.012,rounding_size=0.04",
                facecolor=TINT if i % 2 == 0 else "white",
                edgecolor=color,
                linewidth=1.3,
            )
        )
        cx = left + 0.45
        ax.text(cx, 0.76, name, ha="center", va="center", fontsize=10, fontweight="bold", color=NAVY)
        ax.text(cx, 0.44, what, ha="center", va="center", fontsize=8.2, color="#141414")
        ax.text(cx, 0.185, chapter, ha="center", fontsize=8, color=WARM, style="italic")

    fig.savefig(OUT / "element-map.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 4. Preview of the printed criteria sheet
# ---------------------------------------------------------------------------
# Holden's review, 12:28: "if we have something that mentions the selection
# criteria sheet, we should have screenshots of that on this page." The sheet is
# a real printed artifact, so the preview is rendered from the handout PDF
# rather than mocked up. Re-run this after lab-sheets/handouts/make_handouts.py
# or the preview goes stale without anything noticing.

CRITERIA_SHEET_PDF = (
    OUT.parent.parent / "lab-sheets" / "handouts" / "product-selection-criteria-sheet.pdf"
)


def criteria_sheet_preview():
    try:
        import pymupdf
    except ImportError:
        print("skipped criteria-sheet-preview.png: pip install pymupdf")
        return
    if not CRITERIA_SHEET_PDF.exists():
        print(f"skipped criteria-sheet-preview.png: {CRITERIA_SHEET_PDF.name} not built")
        return
    with pymupdf.open(CRITERIA_SHEET_PDF) as doc:
        # 150 dpi keeps the criteria table legible when a student clicks the
        # thumbnail to full size, which is the point of putting it here.
        doc.load_page(0).get_pixmap(dpi=150).save(OUT / "criteria-sheet-preview.png")
    print("wrote criteria-sheet-preview.png")


# ---------------------------------------------------------------------------
# 5. The drill photograph, with the three machine elements labeled
# ---------------------------------------------------------------------------
# From-scratch walkthrough, video 1 at 09:43: reading the caption "a spur
# pinion, a deep-groove ball bearing, and the press fit", neither reviewer
# could point at all three, and they searched for "spur pinion" to find out.
# The labels say the plain words too, so the photo teaches the terms rather
# than assuming them.

PHOTO = OUT / "teardown-example-elements.jpg"
INK, WARM = "#0E2841", "#B0533A"

# (label, where the leader points, where the label box sits), in the
# photograph's own 1280 x 1280 pixels. Targets were read off the image: the
# pinion's teeth at the top, the bearing's outer ring on its left flank, and
# the joint where the pinion hub disappears into the bearing bore, which is
# where the press fit is.
CALLOUTS = [
    ("spur pinion\n(the small gear)", (835, 205), (1060, 120)),
    ("deep-groove\nball bearing", (350, 640), (150, 560)),
    ("press fit: the bearing's\ninner race grips the shaft", (752, 500), (1000, 430)),
]


def labeled_elements():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(PHOTO).convert("RGB")
    draw = ImageDraw.Draw(im)
    for face in ("segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            font = ImageFont.truetype(face, 40)
            break
        except OSError:
            font = None
    if font is None:
        font = ImageFont.load_default()

    for text, target, anchor in CALLOUTS:
        # text box
        box = draw.multiline_textbbox(anchor, text, font=font, anchor="ma",
                                      spacing=6, align="center")
        pad = 16
        rect = (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)
        draw.rounded_rectangle(rect, radius=12, fill="white", outline=INK, width=3)
        # leader from the nearest edge of the box to the target
        cx = min(max(target[0], rect[0]), rect[2])
        cy = min(max(target[1], rect[1]), rect[3])
        draw.line([(cx, cy), target], fill=WARM, width=6)
        r = 12
        draw.ellipse((target[0] - r, target[1] - r, target[0] + r, target[1] + r),
                     fill=WARM, outline="white", width=3)
        draw.multiline_text(anchor, text, font=font, fill=INK, anchor="ma",
                            spacing=6, align="center")
    im.save(OUT / "teardown-example-elements-labeled.png", optimize=True)
    print("wrote teardown-example-elements-labeled.png")


if __name__ == "__main__":
    project_arc()
    gantt()
    element_map()
    criteria_sheet_preview()
    labeled_elements()
    print(f"wrote project-arc.png, project-gantt.png, element-map.png to {OUT}")
