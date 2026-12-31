#!/usr/bin/env python3
"""Build the multi-tutorial GitBuilding site for ME EN 372.

Reads tutorials.yaml, runs `gitbuilding build-html` in every tutorial project
directory, assembles the results under gitbuilding/_site/<slug>/, generates the
landing page (index.html) from the manifest, writes Netlify _redirects for the
old root-level ruler-buckling URLs, and post-processes every generated page.

The landing page is a thumbnail gallery with two orderings of the same cards:

  * **By sequence** (default): grouped by exam window, then by the course week
    the activity is first used. This is the student reading order.
  * **By learning outcome**: the LO groups from tutorials.yaml.

Both orderings are rendered server-side and toggled with a class on <body>, so
the page needs no framework. Card thumbnails come from the down-selected video
inventory (outputs/video-candidates/thumbnails/) via the hero video each
tutorial embeds, with per-tutorial overrides in tutorials.yaml (`thumbnail:`).

Every generated tutorial page also gets a hub bar injected at the top of the
body. GitBuilding's own nav only knows about the project it is inside, which
left students on a tutorial with no way back to the index except the browser
back button.

GitBuilding emits relative links, so each project works unchanged from its
/<slug>/ subdirectory.

Usage (also the Netlify build command, see the repo-root netlify.toml):
  python build_site.py [--skip-pdf] [--only SLUG] [--skip-bom-check]
                       [--strict-bom]

Every build first runs scripts/check_tutorial_boms.py, which is Edison finding
C-12's build step: a numbered step must not call for a tool, fixture,
consumable or worksheet that the project's own Parts.yaml does not provide. It
reports and continues; `--strict-bom` makes it fail the build instead, which is
what netlify.toml should pass once the reported list is empty.

PDF extras (ruler-buckling only) need weasyprint; they are skipped with a
warning if it is missing, so a plain `pip install gitbuilding pyyaml` is
enough for a local HTML-only build.

A full build ends with tools/check_links.py over the site the Pages workflow
uploads (the MkDocs pages in ../../_site, with these tutorials copied in) and
fails on a broken link. Run `mkdocs build -d ../_site` in open-course/ first.
"""

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml
from PIL import Image as PILImage

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
SITE = ROOT / "_site"
THUMB_SOURCE = REPO / "outputs" / "video-candidates" / "thumbnails"
VIDEO_MAP = ROOT / "_shared" / "videos.yaml"

COLOR_SCHEME_META = '<head>\n    <meta name="color-scheme" content="light">'

# Old root-level ruler-buckling URLs (the site used to be that single project
# at the top level) -> new /ruler-buckling/ locations. 301s preserve
# bookmarks and any links already shared with students.
LEGACY_REDIRECTS = [
    ("/01-pre-lab.html", "/ruler-buckling/01-pre-lab.html"),
    ("/02-setup.html", "/ruler-buckling/02-setup.html"),
    ("/03-test-pinned-pinned.html", "/ruler-buckling/03-test-pinned-pinned.html"),
    ("/04-test-fixed-fixed.html", "/ruler-buckling/04-test-fixed-fixed.html"),
    ("/05-test-fixed-pinned.html", "/ruler-buckling/05-test-fixed-pinned.html"),
    ("/06-test-fixed-free.html", "/ruler-buckling/06-test-fixed-free.html"),
    ("/07-analysis.html", "/ruler-buckling/07-analysis.html"),
    ("/ruler-buckling-lab.pdf", "/ruler-buckling/ruler-buckling-lab.pdf"),
    ("/ruler-buckling-worksheet.pdf", "/ruler-buckling/ruler-buckling-worksheet.pdf"),
    # Lab 2 was the Ansys 2D truss until 2026-09-04, when the chalk-in-torsion
    # lab replaced it. The old slug was already on Canvas and in the L3 deck,
    # so every old page lands on the new lab's index.
    ("/lab-02-2d-truss/*", "/lab-02-chalk-torsion/"),
    # Lab 3 was the plate with a hole until 2026-09-15 (issue 308), when the
    # shear-versus-bending beam lab replaced it; the old slug is on the L6
    # and L7 decks and on Canvas pages that were already pushed.
    ("/lab-03-plate-with-hole/*", "/lab-03-shear-versus-bending/"),
    # ansys-guided-tutorials retired 2026-09-03 (issue 244); the Thursday lab
    # track carries the Ansys walkthroughs, so old deep links land on the hub.
    ("/ansys-guided-tutorials/*", "/"),
    # Lab 6 (beam elements) was dropped on 2026-09-24, when Exam 1 Part 1 took
    # its Thursday slot; its old links land on the hub.
    ("/lab-06-beam-elements/*", "/"),
    # Lab 7 (combined loading) was replaced on 2026-10-12 by a project studio
    # in the same Th Oct 15 slot; its slug is on Canvas and the Week 7 pages.
    ("/lab-07-combined-loading/*", "/lab-07-project-studio/"),
]

# Course week of every lecture and lab meeting, derived from
# calendar/example-schedules/schedule-d-lecture-by-lecture-consolidated.md
# (week 1 = the week of Mon Aug 31 2026; classes start Wed Sep 2).
WEEK_OF = {
    "L1": 1, "L2": 1, "L3": 2, "L4": 2, "L5": 3, "L6": 3, "L7": 3,
    "L8": 4, "L9": 4, "L10": 4, "L11": 5, "L12": 5, "L13": 5,
    "L14": 6, "L15": 6, "L16": 6, "L17": 7, "L18": 7, "L19": 7,
    "L20": 8, "L21": 8, "L22": 8, "L23": 9, "L24": 9, "L25": 9,
    "L26": 10, "L27": 10, "L28": 10, "L29": 11, "L30": 11, "L31": 11,
    "L32": 12, "L33": 12, "L34": 12, "L35": 13,
    "L36": 14, "L37": 14, "L38": 14, "L39": 15, "L40": 15,
    "Lab 1": 1, "Lab 2": 2, "Lab 3": 3, "Lab 4": 4, "Lab 5": 5,
    "Lab 7": 7, "Lab 8": 8, "Lab 9": 9, "Lab 10": 10,
    "Lab 11": 11, "Lab 12": 12, "Lab 13": 14, "Lab 14": 15,
}

# Exam windows from Schedule D. Each block owns a contiguous run of weeks; the
# label is what students actually plan around.
EXAM_BLOCKS = [
    (1, 5, "Weeks 1 to 5 · certified by Exam 1 (Part 1 in the lab Thu Oct 8, Part D take-home Oct 8 to 10)",
     "Loads and reactions, shear-moment diagrams, stress basics, Mohr's circle for plane stress, deflection."),
    (6, 10, "Weeks 6 to 10 · certified by Exam 2 (Testing Center, Wed Nov 18 to Sat Nov 21)",
     "Stress transformation, static failure theories, the fatigue unit."),
    (11, 15, "Weeks 11 to 15 · certified by Exam 3, the final (Sat Dec 12 to Thu Dec 17)",
     "Pressure vessels, press fits, curved beams, bolted joints, buckling, FEA credibility."),
]

# Week dates, from canvas-weekly/canvas-sync-config.json. They are duplicated
# here rather than read across, for the same reason EXAM_BLOCKS is: this file has
# to build from the `gitbuilding` base directory on Netlify with nothing above it
# guaranteed to be present. If the semester moves, both tables move together.
WEEK_DATES = {
    1: "Aug 31 to Sep 4", 2: "Sep 7 to Sep 11", 3: "Sep 14 to Sep 18",
    4: "Sep 21 to Sep 25", 5: "Sep 28 to Oct 2", 6: "Oct 5 to Oct 9",
    7: "Oct 12 to Oct 16", 8: "Oct 19 to Oct 23", 9: "Oct 26 to Oct 30",
    10: "Nov 2 to Nov 6", 11: "Nov 9 to Nov 13", 12: "Nov 16 to Nov 20",
    13: "Nov 23 to Nov 27", 14: "Nov 30 to Dec 4", 15: "Dec 7 to Dec 11",
}

REFERENCE_BLOCK = (
    "Not scheduled in Fall 2026: reference and enrichment",
    "Each card says what it is here for. Most support the teardown project: "
    "welds, springs, bearings and gears are Shigley Ch. 9 to 14, which this course "
    "points at rather than teaches, but you will find all four inside the "
    "product you take apart.",
)

# On the course site {home} is the course home page, which reaches every
# tutorial through its week's lab; the tutorial gallery page is not published.
HUB_BAR = (
    '<div class="hub-bar">'
    '<a href="{home}">&#8592; ME EN 372 course home</a>'
    "</div>"
)

HUB_BAR_CSS = """
<style>
.hub-bar{background:#002E5D;color:#fff;font:600 0.85rem/1.2 "Segoe UI",Helvetica,Arial,sans-serif;padding:0.55rem 1rem;}
.hub-bar a{color:#fff;text-decoration:none;}
.hub-bar a:hover{text-decoration:underline;}
</style>
"""

# GitBuilding ships no math engine, so a tutorial written with the repository's
# `$ ... $` notation published the LaTeX source: students met the buckling
# tutorial's `$1/(KL)^2$` as those literal characters. MathJax is injected only
# into pages that contain math, because it is a large script and most tutorial
# pages are prose and photographs.
#
# MathJax is deliberately NOT told that `$` opens an equation. Prices reach a
# built page from two directions, and only one of them can be escaped: prose in
# a markdown file can be written `\\$3.78`, but a price in a `Parts.yaml` BOM is
# a data field, and writing `\\$3.78` there would publish the backslash. If `$`
# meant mathematics here, a bill of materials listing two parts would render
# everything between their prices as an equation.
#
# So the equations are marked up before MathJax ever sees the page: the same
# scripts/math_markdown.py that Canvas uses finds the real spans and rewrites
# them as `\\( ... \\)`, and MathJax is configured to accept only that. One
# definition of "equation" for both surfaces, and a price can never match it.
MATHJAX = """
<script>
window.MathJax = {
  tex: {
    inlineMath: [['\\\\(', '\\\\)']],
    displayMath: [['\\\\[', '\\\\]']]
  },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
  }
};
</script>
<script id="MathJax-script" async
        src="{home}assets/vendor/mathjax/tex-mml-chtml.js"></script>
</head>"""

# MathJax is served from the course site itself (docs/assets/vendor/mathjax/,
# published by MkDocs at /assets/vendor/mathjax/), and the theme's web font is
# left to the reader's own fonts, so a tutorial page asks no other server for
# anything. copy_vendor() also puts MathJax in _site/ for a tutorials-only build.
MATHJAX_SRC = REPO / "docs" / "assets" / "vendor" / "mathjax"
WEB_FONT_IMPORT = re.compile(r"""@import\s+url\(["']?https://fonts\.googleapis\.com/[^)]*\)\s*;?\n?""")

# Text that means a page needs the math engine. Deliberately the same span
# definition scripts/math_markdown.py uses, imported rather than re-guessed, so
# the website and Canvas never disagree about what counts as an equation.
sys.path.insert(0, str(ROOT.parent / "scripts"))
import math_markdown  # noqa: E402


def run(cmd, cwd):
    print(f"$ {' '.join(cmd)}  (in {cwd.relative_to(ROOT)})", flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def build_project(slug: str) -> bool:
    proj = ROOT / slug
    if not (proj / "buildconf.yaml").exists():
        print(f"warning: {slug}/ has no buildconf.yaml, skipped", file=sys.stderr)
        return False
    run(["gitbuilding", "build-html"], cwd=proj)
    out = proj / "_site"
    dest = SITE / slug
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(out, dest)
    return True


def copy_handouts():
    """Publish the printable handout PDFs at /handouts/.

    The lab tutorials and the Canvas criteria-sheet page link
    /handouts/product-selection-criteria-sheet.pdf; until this copy existed
    those links 404ed on the built site (Week 1 walkthrough, E-02).
    """
    source = ROOT.parent / "lab-sheets" / "handouts"
    dest = SITE / "handouts"
    dest.mkdir(parents=True, exist_ok=True)
    for pdf in sorted(source.glob("*.pdf")):
        shutil.copy(pdf, dest / pdf.name)
        print(f"handout: {pdf.name}")


def copy_static():
    """Publish gitbuilding/_shared/static/ verbatim at /static/.

    Canvas pages mirrored under canvas-live/ cannot carry repository images
    (their push renders markdown only), so a figure a Canvas page needs is
    committed here and referenced by its absolute site URL. Generators (*.py)
    stay in the repository and are not published.
    """
    source = ROOT / "_shared" / "static"
    if not source.exists():
        return
    dest = SITE / "static"
    for path in sorted(source.rglob("*")):
        if path.is_dir() or path.suffix == ".py":
            continue
        target = dest / path.relative_to(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(path, target)
        print(f"static: {path.relative_to(source).as_posix()}")


def build_ruler_buckling_pdfs(skip_pdf: bool):
    """The ruler-buckling exemplar ships two PDFs; other tutorials are HTML-only."""
    proj = ROOT / "ruler-buckling"
    dest = SITE / "ruler-buckling"
    if skip_pdf:
        print("skipping PDF extras (--skip-pdf)")
        return
    try:
        run(["gitbuilding", "build-pdf"], cwd=proj)
        shutil.copy(proj / "_pdf" / "Documentation.pdf", dest / "ruler-buckling-lab.pdf")
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"warning: ruler-buckling lab PDF not built: {exc}", file=sys.stderr)
    try:
        run(
            [
                "weasyprint",
                str(proj / "worksheet" / "ruler-buckling-worksheet.html"),
                str(dest / "ruler-buckling-worksheet.pdf"),
            ],
            cwd=proj,
        )
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"warning: worksheet PDF not built: {exc}", file=sys.stderr)


# ---------------------------------------------------------------------------
# Manifest interpretation
# ---------------------------------------------------------------------------

def lo_key(group_title: str) -> str:
    """'LO3, Estimating Deflection' -> 'lo3'; the ME group -> 'lome'."""
    match = re.match(r"LO(\d)", group_title)
    return f"lo{match.group(1)}" if match else "lome"


def lo_label(group_title: str) -> str:
    match = re.match(r"(LO\d)", group_title)
    return match.group(1) if match else "ME"


def first_placement(tutorial: dict) -> tuple[int | None, str]:
    """Earliest course week an activity is used, plus a short human placement.

    The week comes from the manifest's `placements` list and from nothing else.
    This used to scan the free text of `course_use` for anything shaped like a
    lecture number, which is Edison finding C-29: an aside reading "props at
    L15" filed the week 14 buckling tutorial under week 6, and a placement
    written "Labs 4, 9, 10 & 14" was not read at all, so the card took its week
    from a showcase mentioned later in the same sentence. Prose is prose now.
    `scripts/check_tutorial_boms.py --check --only placement` keeps the list and
    the sentence from drifting apart.
    """
    course_use = tutorial.get("course_use")
    if not course_use or course_use == "reference":
        return None, ""
    weeks = [WEEK_OF[key] for key in tutorial.get("placements", []) if key in WEEK_OF]
    return (min(weeks) if weeks else None), course_use


def usable_image(path: Path) -> bool:
    """True if `path` is an image a browser will actually render.

    Existence is not enough: the repo has picked up placeholder files that are
    a few bytes of error text with an image extension (a failed download saved
    as "Not Found"). Those copy cleanly and then render as a broken-image icon
    on the landing page, so decode them here instead.
    """
    if not path.exists() or path.stat().st_size < 1024:
        return False
    try:
        with PILImage.open(path) as image:
            image.verify()
        return True
    except Exception:
        return False


def thumbnail_for(slug: str, tutorial: dict, hero_ids: dict) -> tuple[Path, str] | None:
    """(source file, destination filename) for a card thumbnail, or None."""
    override = tutorial.get("thumbnail")
    if override:
        source = ROOT / slug / override
        if usable_image(source):
            return source, f"{slug}{source.suffix}"
        print(f"warning: {slug} thumbnail {override} missing or not a readable "
              f"image, falling back to the hero video thumbnail", file=sys.stderr)
    video_id = hero_ids.get(slug)
    if video_id:
        source = THUMB_SOURCE / f"{video_id}.jpg"
        if usable_image(source):
            return source, f"{slug}.jpg"
    return None


def card_html(tutorial: dict, group_title: str, thumbs: dict, show_week: bool,
              anchor: str = "", kind: str = "activity") -> str:
    slug = tutorial["slug"]
    week, placement = first_placement(tutorial)
    anchor_attr = f' id="{html.escape(anchor)}"' if anchor else ""

    thumb_name = thumbs.get(slug)
    if thumb_name:
        thumb = (
            f'<img class="thumb" loading="lazy" src="assets/thumbs/{thumb_name}" '
            f'alt="">'
        )
    else:
        thumb = '<div class="thumb"></div>'

    # The kind chip leads, because "is this a lab I attend or a demo I can do
    # on my own?" is the first question the card has to answer. It is paired
    # with the border color rather than replaced by it.
    chips = [
        f'<span class="chip kind-{kind}">'
        f'{"Thursday lab" if kind == "lab" else "Hands-on activity"}</span>',
        f'<span class="chip {lo_key(group_title)}">{html.escape(lo_label(group_title))}</span>',
    ]
    if show_week and week:
        chips.append(f'<span class="chip week">Week {week}</span>')
    if not week:
        chips.append('<span class="chip reference">Reference</span>')
    if tutorial.get("status") != "published":
        chips.append('<span class="chip draft">Draft</span>')

    # The card's first line of prose is what the activity is, written to the
    # student choosing one. The scheduling text below it is where it sits in the
    # course plan, which is what an instructor needs; a card that leads with
    # "the Thursday FEA lab spine (Labs 1, 2, 3, 5 ...)" is answering the wrong
    # person's question.
    blurb = ""
    if tutorial.get("blurb"):
        blurb = f'<p class="blurb">{html.escape(tutorial["blurb"])}</p>'

    meta = f'Activity {html.escape(str(tutorial["activity"]))}'
    if placement:
        meta += f' · {html.escape(placement)}'
    elif tutorial.get("reference_role"):
        # An unscheduled card still has a reason to exist. Saying what it is
        # beats a bare "Reference" chip, which reads as "nobody placed this".
        meta += f' · {html.escape(tutorial["reference_role"])}'

    return (
        f'<li class="card card-{kind}"{anchor_attr}>{thumb}<div class="card-body">'
        f'<h3><a href="{html.escape(slug)}/">{html.escape(tutorial["title"])}</a></h3>'
        f'{blurb}'
        f'<p class="meta">{meta}</p>'
        f'<div class="chips">{"".join(chips)}</div>'
        f"</div></li>"
    )


def sequence_view(entries: list[tuple[dict, str]], thumbs: dict) -> str:
    """Cards grouped by exam window, then ordered by week: the student order."""
    blocks = []
    for low, high, title, subtitle in EXAM_BLOCKS:
        listed = sorted(
            (e for e in entries if (w := first_placement(e[0])[0])
             and low <= w <= high),
            key=lambda e: (first_placement(e[0])[0], e[0]["title"]),
        )
        if not listed:
            continue
        # Each week gets its own heading inside the window, so week 1 reads as
        # separate from week 2 the way the Canvas modules do. The heading, not
        # the first card, carries the id="wk<N>" anchor, so the Canvas
        # "Week N Hands-On Tutorials" module item lands on a visible heading
        # rather than mid-list.
        weeks: dict[int, str] = {}
        for tutorial, group, kind in listed:
            week = first_placement(tutorial)[0]
            weeks.setdefault(week, "")
            weeks[week] += card_html(tutorial, group, thumbs, show_week=False,
                                     kind=kind)
        body = ""
        for week, cards in sorted(weeks.items()):
            dates = WEEK_DATES.get(week)
            label = f"Week {week}" + (f" · {dates}" if dates else "")
            body += (
                f'<h3 class="week-head" id="wk{week}">{html.escape(label)}</h3>'
                f'<ul class="gallery">{cards}</ul>'
            )
        blocks.append(
            f'<section class="block"><h2>{html.escape(title)}</h2>'
            f'<p class="block-sub">{html.escape(subtitle)}</p>'
            f'{body}</section>'
        )

    unscheduled = sorted(
        (e for e in entries if not first_placement(e[0])[0]),
        key=lambda e: e[0]["title"],
    )
    if unscheduled:
        title, subtitle = REFERENCE_BLOCK
        cards = "".join(card_html(t, g, thumbs, show_week=False, kind=k)
                        for t, g, k in unscheduled)
        blocks.append(
            f'<section class="block"><h2>{html.escape(title)}</h2>'
            f'<p class="block-sub">{html.escape(subtitle)}</p>'
            f'<ul class="gallery">{cards}</ul></section>'
        )
    return "".join(blocks)


def outcome_view(manifest: dict, built: set, thumbs: dict) -> str:
    blocks = []
    for group in manifest["groups"]:
        listed = [t for t in group["tutorials"] if t["slug"] in built]
        if not listed:
            continue
        cards = "".join(
            card_html(t, group["title"], thumbs, show_week=True,
                      kind=group.get("kind", "activity"))
            for t in listed
        )
        blocks.append(
            f'<section class="block"><h2>{html.escape(group["title"])}</h2>'
            f'<ul class="gallery">{cards}</ul></section>'
        )
    return "".join(blocks)




# ---------------------------------------------------------------------------
# The everyday-examples guide as a first-class site page (2026-08-21).
# The guide lived only as a Canvas page, which the instructor found strange:
# it belongs beside the tutorials it feeds. Headings carry two ids: the
# GitHub-style slug, so the guide's own table of contents keeps working, and
# a stable short anchor (sec-8, field-labs, ...) that the course schedule and
# the deck specs can deep-link without depending on heading wording.
# ---------------------------------------------------------------------------
EVERYDAY_SRC = REPO / "everyday-examples" / "README.md"
EVERYDAY_IMG_SRC = REPO / "everyday-examples" / "sources"

EVERYDAY_CSS = """
body{font:400 1.02rem/1.55 Georgia,'Times New Roman',serif;color:#222;margin:0;}
.guide{max-width:52rem;margin:0 auto;padding:1rem 1.2rem 4rem;}
.guide h1{font:700 1.9rem/1.2 'Segoe UI',Helvetica,Arial,sans-serif;color:#002E5D;}
.guide h3{font:600 1.08rem/1.3 'Segoe UI',Helvetica,Arial,sans-serif;color:#155a8a;}
.guide table{border-collapse:collapse;width:100%;font-size:.9rem;}
.guide td,.guide th{border:1px solid #cfd8e3;padding:.32rem .5rem;text-align:left;}
.guide th{background:#f0f4f9;}
.guide a{color:#155a8a;}
.chipnav{position:sticky;top:0;background:#fff;border-bottom:1px solid #e3e8ef;
  padding:.5rem .2rem;display:flex;flex-wrap:wrap;gap:.35rem;z-index:5;}
.chipnav a{font:600 .78rem/1 'Segoe UI',Helvetica,Arial,sans-serif;color:#002E5D;
  background:#eef3f9;border:1px solid #c9d6e8;border-radius:999px;
  padding:.38rem .6rem;text-decoration:none;white-space:nowrap;}
.chipnav a:hover{background:#dbe7f5;}
details.sec{border:1px solid #dbe3ee;border-radius:.5rem;margin:.6rem 0;
  background:#fff;overflow:hidden;}
details.sec>summary{cursor:pointer;list-style:none;display:flex;align-items:center;
  gap:.7rem;padding:.65rem .8rem;background:#f5f8fc;
  font:600 1.05rem/1.3 'Segoe UI',Helvetica,Arial,sans-serif;color:#002E5D;}
details.sec>summary::-webkit-details-marker{display:none;}
details.sec>summary .secno{flex:0 0 auto;background:#002E5D;color:#fff;
  border-radius:.4rem;font-size:.85rem;padding:.25rem .5rem;}
details.sec>summary::after{content:"+";margin-left:auto;color:#8aa2c0;
  font:700 1.2rem/1 'Segoe UI',sans-serif;}
details.sec[open]>summary::after{content:"\2212";}
details.sec>.secbody{padding:.2rem 1rem 1rem;}
.hero{margin:.6rem 0 .2rem;}
.hero img{width:100%;max-height:340px;object-fit:cover;border-radius:.4rem;display:block;}
.hero .credit{font:400 .72rem/1.4 'Segoe UI',Helvetica,Arial,sans-serif;
  color:#8a8a8a;margin:.25rem 0 0;}
"""

EVERYDAY_JS = """
<script>
function openTarget(){
  var h=location.hash.replace('#','');
  if(!h)return;
  var el=document.getElementById(h);
  if(!el)return;
  var d=el.closest('details');
  if(d)d.open=true;
  el.scrollIntoView();
}
window.addEventListener('hashchange',openTarget);
window.addEventListener('DOMContentLoaded',openTarget);
</script>
"""


def _gh_slug(text):
    s = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s]+", "-", s).strip("-")


# Hand-picked hero per section: a photograph of the thing, never a diagram
# (instructor, 2026-08-21: cropped diagrams looked weird as heroes; the
# transparent-PNG-on-black conversion bug is fixed below by compositing on
# white). Filename must exist in the section's images/ dir; anything not
# listed falls back to the first usable candidate.
HERO_PICK = {
    1: "whale-tails-sculpture-de-akkers.jpg",      # the buffer-stop cantilever
    2: "i-beam-002.jpg",
    3: "al-tensile-test.jpg",
    4: "pedalarm-bruch.jpg",                        # fatigue-broken pedal crank
    5: "buckled-model-columns.jpg",
    6: "boiler-explosion-narrow-gauge-locomotive.jpg",
    7: "heidelberg-funicular-wheelset.jpg",
    8: "crankshaft-of-an-engine.jpg",
    9: "craftsman-click-torque-wrench.jpg",
    10: "brazed-transition-joints-1-unbrazed-assembly-2-brazed-pipe-joints-nara.jpg",
    11: "leaf-spring-on-hot-rod-truck-4847601036.jpg",
    12: "tapered-roller-bearing-photo.jpg",
    13: "worm-drive.jpg",
    14: "bike-disc-brake-caliper.jpg",
    15: "multiple-v-belt-drive-001.jpg",
}


def _hero_for_section(num: int):
    """(site-relative src, credit html) for the section's first curated image."""
    dirs = sorted(EVERYDAY_IMG_SRC.glob(f"{num:02d}-*"))
    if not dirs:
        return None
    imgdir = dirs[0] / "images"
    manifest = imgdir / "IMAGES.md"
    if not manifest.exists():
        return None
    text = manifest.read_text(encoding="utf-8")
    entries = [(m.group(1).strip(), m.group(2)) for m in
               re.finditer(r"^## (.+?)$\n(.*?)(?=^## |\Z)", text, re.M | re.S)]
    pick = HERO_PICK.get(num)
    if pick:
        entries.sort(key=lambda e: e[0] != pick)
    for fname, block in entries:
        src = imgdir / fname
        if not src.exists():
            continue
        def field(name):
            fm = re.search(rf"\*\*{name}:\*\* (.+)$", block, re.M)
            return fm.group(1).strip() if fm else ""
        author = re.sub(r"No machine-readable.*", "", field("Author")).strip() or "unknown author"
        license_ = re.sub(r"\s*\(\[license link\]\([^)]*\)\)", "", field("License")).strip()
        source = field("Source")
        out_dir = SITE / "everyday-examples" / "img"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_name = f"sec{num:02d}-{re.sub(r'[^a-z0-9.-]', '', fname.lower())}"
        out = out_dir / re.sub(r"\.(png|jpeg)$", ".jpg", out_name)
        try:
            im = PILImage.open(src)
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA")
                bg = PILImage.new("RGB", im.size, (255, 255, 255))
                bg.paste(im, mask=im.split()[-1])
                im = bg
            else:
                im = im.convert("RGB")
            if im.width > 900:
                im = im.resize((900, int(im.height * 900 / im.width)))
            im.save(out, "JPEG", quality=82)
        except Exception as exc:  # a bad file: try the section's next image
            print(f"  everyday hero {fname}: {exc}")
            continue
        credit = html.escape(f"{author}, {license_}".strip(", "))
        if source:
            credit += f' &middot; <a href="{html.escape(source)}">source</a>'
        return f"img/{out.name}", credit
    return None






def build_review_decks():
    """The web-first deck iteration loop's review surface (2026-08-21).

    Every deck spec renders to /decks/L<N>/ through
    scripts/ppt/spec_to_html.py, the same renderer as the L3 pilot: KaTeX
    equations from the spec's own LaTeX, and the clips as YouTube embeds
    carrying the exact start/end from clips.yaml, so the videos are visible
    during review with no editor boot and no download. A /decks/ index lists
    all 40 with size stats so review effort goes where the rot is.
    Deliberately unlinked from the student landing page: the decks students
    open stay the PowerPoint files; this is the team's iteration mirror.
    """
    import importlib.util as ilu
    import json as json_mod

    ppt = REPO / "scripts" / "ppt"
    spec_mod = ilu.spec_from_file_location("spec_to_html", ppt / "spec_to_html.py")
    s2h = ilu.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(s2h)

    out_root = SITE / "decks"
    rows = []
    for spec_path in sorted((ppt / "specs").glob("L*.json"),
                            key=lambda q: int(re.sub(r"\D", "", q.stem))):
        key = spec_path.stem
        data = json_mod.loads(spec_path.read_text(encoding="utf-8"))
        html_text = s2h.render(key)
        dest = out_root / key
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(html_text, encoding="utf-8")
        n_slides = len(data.get("slides", [])) + 1
        n_clips = sum(1 for s in data.get("slides", []) if s.get("video"))
        n_eqs = sum(len(s.get("equations") or []) for s in data.get("slides", []))
        words = len(json_mod.dumps(data).split())
        title = data.get("title_slide", {}).get("title", "")
        rows.append((key, title, n_slides, n_clips, n_eqs, words))

    cells = "".join(
        f'<tr><td><a href="{k}/">{k}</a></td><td>{html.escape(ti)}</td>'
        f"<td>{sl}</td><td>{cl}</td><td>{eq}</td><td>{wo}</td></tr>"
        for k, ti, sl, cl, eq, wo in rows)
    page = (
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="robots" content="noindex">'
        "<title>Deck review mirror, ME EN 372</title><style>"
        "body{font:15px/1.5 'Segoe UI',Helvetica,Arial,sans-serif;margin:2rem;}"
        "table{border-collapse:collapse}td,th{border:1px solid #ccd;padding:.3rem .6rem}"
        "th{background:#f0f4f9}</style>" + HUB_BAR_CSS + "</head><body>"
        + HUB_BAR.format(home="../")
        + "<h1>Deck review mirror</h1><p>Rendered from scripts/ppt/specs/. "
        "The decks students open are the PowerPoint files; this mirror exists "
        "so content iteration happens at page-reload speed with the clips "
        "visible. Edit the spec, rebuild, reload.</p>"
        f"<table><tr><th>Deck</th><th>Title</th><th>Slides</th><th>Clips</th>"
        f"<th>Equations</th><th>Words</th></tr>{cells}</table></body></html>")
    (out_root / "index.html").write_text(page, encoding="utf-8")
    print(f"review decks: {len(rows)} rendered to /decks/")


def publish_schedule_thumbs():
    """Tiny topic images for the Canvas course-schedule page (2026-08-21).

    L<N>.jpg is the first figure of lecture N's own deck spec, so the image
    is topic-exact and course-drawn; lab-<N>.jpg is that lab tutorial's card
    thumbnail. Names are deterministic so
    scripts/build_course_schedule_page.py can link them without coordination.

    Every thumbnail is letterboxed onto the same 16:9 white canvas. Fitting
    each figure to 200 px wide instead gave heights from 62 to 120 px,
    because the source figures range from 3.2:1 to 1.7:1, and no two rows
    of the schedule lined up. Letterboxing rather than cropping because
    these are diagrams: a center crop of a wide figure strip cuts out the
    part that carries the meaning.
    """
    import json as json_mod

    def letterbox(im, size=(240, 135)):
        """Fit `im` inside `size` on white, centered, without cropping."""
        im = im.copy()
        im.thumbnail(size, PILImage.LANCZOS)
        canvas = PILImage.new("RGB", size, (255, 255, 255))
        canvas.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2))
        return canvas

    out = SITE / "schedule-thumbs"
    out.mkdir(parents=True, exist_ok=True)
    specs = REPO / "scripts" / "ppt" / "specs"
    figs = REPO / "scripts" / "ppt" / "figures-shared"
    made = 0
    for spec_path in sorted(specs.glob("L*.json")):
        data = json_mod.loads(spec_path.read_text(encoding="utf-8"))
        fig = next((s["figure"]["name"] for s in data.get("slides", [])
                    if s.get("figure")), None)
        if not fig or not (figs / f"{fig}.png").exists():
            continue
        im = PILImage.open(figs / f"{fig}.png")
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bg = PILImage.new("RGB", im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert("RGB")
        letterbox(im).save(out / f"{data['lecture']}.jpg", "JPEG", quality=82)
        made += 1

    manifest = yaml.safe_load((ROOT / "tutorials.yaml").read_text(encoding="utf-8"))
    hero_ids = {}
    if VIDEO_MAP.exists():
        vids = yaml.safe_load(VIDEO_MAP.read_text(encoding="utf-8")) or {}
        hero_ids = {slug: spec["hero"]["id"]
                    for slug, spec in (vids.get("tutorials") or {}).items()
                    if spec.get("hero")}
    for group in manifest.get("groups", []):
        for tut in group.get("tutorials", []):
            m = re.match(r"lab-(\d+)-", tut.get("slug", ""))
            if not m:
                continue
            found = thumbnail_for(tut["slug"], tut, hero_ids)
            if not found:
                continue
            im = PILImage.open(found[0]).convert("RGB")
            letterbox(im).save(out / f"lab-{int(m.group(1))}.jpg", "JPEG",
                               quality=82)
            made += 1
    print(f"schedule thumbs: {made} published")


def build_everyday_guide():
    import markdown as md_mod

    text = EVERYDAY_SRC.read_text(encoding="utf-8")
    body = md_mod.markdown(text, extensions=["tables", "fenced_code"])

    # heading ids: GitHub slug (the guide's own TOC) on every h2/h3
    def head_repl(m):
        level, inner = m.group(1), m.group(2)
        plain = re.sub(r"<[^>]+>", "", inner)
        return f'<h{level} id="{_gh_slug(plain)}">{inner}</h{level}>'

    body = re.sub(r"<h([23])>(.*?)</h\1>", head_repl, body)

    # split on h2 and wrap each numbered section (plus the two named tails)
    parts = re.split(r"(?=<h2 )", body)
    out, chips = [], []
    for part in parts:
        m = re.match(r'<h2 id="([^"]*)">(.*?)</h2>', part)
        if not m:
            out.append(part)
            continue
        slug, inner = m.group(1), m.group(2)
        plain = re.sub(r"<[^>]+>", "", inner)
        num = re.match(r"(\d+)\.", plain.strip())
        named = ("field-labs" if plain.strip().lower().startswith("field-lab")
                 else "references" if plain.strip().lower().startswith("references")
                 else None)
        if not num and not named:
            out.append(part)
            continue
        anchor = f"sec-{num.group(1)}" if num else named
        label = plain.split(".", 1)[1].strip() if num else plain.strip()
        chipno = num.group(1) if num else ("Field labs" if named == "field-labs" else "Refs")
        chips.append(f'<a href="#{anchor}">{("&sect;" + chipno) if num else chipno}</a>')
        content = part[m.end():]
        hero = _hero_for_section(int(num.group(1))) if num else None
        hero_html = ""
        if hero:
            src, credit = hero
            hero_html = (f'<figure class="hero"><img src="{src}" alt="{html.escape(label)}" '
                         f'loading="lazy"><figcaption class="credit">{credit}</figcaption></figure>')
        out.append(
            f'<details class="sec" id="{anchor}"><summary>'
            + (f'<span class="secno">&sect;{num.group(1)}</span>' if num else "")
            + f'<span id="{slug}">{html.escape(label)}</span></summary>'
            f'<div class="secbody">{hero_html}{content}</div></details>'
        )
    chipbar = f'<nav class="chipnav">{"".join(chips)}</nav>'
    assembled = "".join(out)

    out_dir = SITE / "everyday-examples"
    out_dir.mkdir(parents=True, exist_ok=True)
    page = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        '<meta name="color-scheme" content="light">\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>Everyday Examples, ME EN 372</title>\n"
        f"<style>{EVERYDAY_CSS}</style>" + HUB_BAR_CSS + "</head>\n<body>\n"
        + HUB_BAR.format(home="../") + chipbar
        + f'<article class="guide">{assembled}</article>'
        + EVERYDAY_JS + "\n</body>\n</html>\n"
    )
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    sections = len(re.findall(r'id="sec-\d+"', page))
    heroes = len(re.findall(r'class="hero"', page))
    print(f"everyday-examples guide: {sections} sections, {heroes} hero images")
    return sections


def landing_page(manifest: dict, built: set, thumbs: dict) -> str:
    css = (ROOT / "landing" / "landing.css").read_text(encoding="utf-8")
    entries = [
        (t, group["title"], group.get("kind", "activity"))
        for group in manifest["groups"]
        for t in group["tutorials"]
        if t["slug"] in built
    ]
    title = html.escape(manifest["site_title"])
    tagline = html.escape(manifest["site_tagline"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta name="color-scheme" content="light">
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <style>{css}</style>
</head>
<body class="view-sequence">
<header>
    <div class="header-inner">
        <img src="ruler-buckling/assets/byu-monogram-white.svg" alt="BYU" class="monogram">
        <div>
            <h1>{title}</h1>
            <p class="tagline">{tagline}</p>
        </div>
    </div>
</header>
<main>
    <p class="intro"><strong>New here? This is what class time looks like.</strong> The lectures
    are flipped: the slides and the pre-class check-in are what you do at your desk beforehand, and
    the 50 minutes in the room go to one of the activities below. Scroll until a card catches your
    eye, open it, and give it about five minutes.</p>
    <p class="intro">The <a href="everyday-examples/">everyday-examples guide</a> is the companion field guide: the machine elements around you, organized by course topic, with the equations that apply to each.</p>
    <p class="intro">Prefer to binge? Every lab’s videos — the Stage A walkthroughs and both Stage B orientations — are collected in one <a href="https://www.youtube.com/playlist?list=PLNDp5WSKURZQ">YouTube playlist</a>, in lab order.</p>
    <details class="intro"><summary>Video playlists for the lecture units</summary>
      <!-- Issue No. 76 built one curated playlist per course unit (BYU segments
           interspersed with the best external explainers) to be "a single link
           from Canvas or the course website" -- these are those links. They are
           unlisted, so they do not appear on the channel's playlists tab and
           are unreachable without being linked here. Source of truth:
           outputs/youtube-playlists/live-playlist-ids.json. -->
      <ul>
        <li><a href="https://www.youtube.com/playlist?list=PLF5B-L-zI_IY">ME EN 372 · Unit 1 · Free-Body & Shear-Moment Diagrams</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLECG4QJ67YHo">ME EN 372 · Unit 2 · Stress, Torsion & Mohr's Circle (Combined Loading)</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLACoWV02OlKI">ME EN 372 · Unit 3 · Static Failure — Ductile vs. Brittle</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLVmZT1K72FQw">ME EN 372 · Unit 4 · Fatigue Failure</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLQv6puEAdB64">ME EN 372 · Unit 5 · Buckling of Columns</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLXAjRPlZu_0Q">ME EN 372 · Unit 6 · Thin-Walled Pressure Vessels</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLQe9pzYjdlPc">ME EN 372 · Unit 7 · Press & Interference Fits</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLG7T4L-lwf2o">ME EN 372 · Unit 8 · Bolted Joints & Preload</a></li>
        <li><a href="https://www.youtube.com/playlist?list=PLeqcTc7c-TU8">ME EN 372 · Unit 9 · Stress Concentrations & Photoelasticity</a></li>
      </ul>
    </details>
    <!-- A color system needs a key, and this one is two items long. Without it
         the border colors are decoration that a reader has to reverse-engineer. -->
    <p class="legend">
        <span class="key key-lab"></span> <strong>Thursday lab</strong>, a scheduled
        computer-lab session you attend.
        <span class="key key-activity"></span> <strong>Hands-on activity</strong>, a demo
        you meet in class or can run on your own.
    </p>
    <div class="controls">
        <span class="label">Order by</span>
        <button type="button" id="sort-sequence" aria-pressed="true">Course sequence</button>
        <button type="button" id="sort-outcome" aria-pressed="false">Learning outcome</button>
    </div>
    <div class="view-sequence">
{sequence_view(entries, thumbs)}
    </div>
    <div class="view-outcome">
{outcome_view(manifest, built, thumbs)}
    </div>
</main>
<footer>
    <p>{len(entries)} hands-on tutorials. Each one is a build-and-measure activity you
    can run with the listed bill of materials.</p>
    <p>ME EN 372, Machine Design · Brigham Young University · CC-BY-4.0</p>
</footer>
<script>
(function () {{
    var body = document.body;
    var buttons = {{
        sequence: document.getElementById('sort-sequence'),
        outcome: document.getElementById('sort-outcome')
    }};
    function show(view) {{
        body.className = 'view-' + view;
        Object.keys(buttons).forEach(function (key) {{
            buttons[key].setAttribute('aria-pressed', String(key === view));
        }});
        try {{ localStorage.setItem('meen372-tutorial-order', view); }} catch (e) {{}}
    }}
    Object.keys(buttons).forEach(function (key) {{
        buttons[key].addEventListener('click', function () {{ show(key); }});
    }});
    try {{
        var saved = localStorage.getItem('meen372-tutorial-order');
        if (saved === 'outcome' || saved === 'sequence') {{ show(saved); }}
    }} catch (e) {{}}
}})();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Post-processing of the generated tutorial pages
# ---------------------------------------------------------------------------

def mark_math(html: str) -> str:
    """Rewrite `$ ... $` equations in built HTML as `\\( ... \\)` for MathJax.

    Returns the input unchanged when the page carries no equations, which is
    how the caller decides whether the page needs the math engine at all.

    Working right-to-left keeps the earlier offsets valid as the string is
    edited. The span finder skips code blocks and HTML attributes, so a shell
    variable in a sample command and a `$` inside a `src=` never qualify.
    """
    spans = math_markdown.math_spans(html)
    if not spans:
        return html
    out = html
    for start, end, latex, display in reversed(spans):
        open_d, close_d = (r"\[", r"\]") if display else (r"\(", r"\)")
        out = out[:start] + open_d + latex + close_d + out[end:]
    return out


# Links GitBuilding could not resolve inside a project, and where they
# actually live on the built site. GitBuilding rewrites any `../` link that
# escapes the project to `orphaned_files/<basename>` and logs a warning
# (buildup/url.py). Both of these point at pages `build_site.py` itself
# generates, so no project owns them and no ExternalDir can reach them.
#
# Site-absolute rather than a full URL, so deploy previews resolve too.
ORPHAN_FIXES = {
    'href="orphaned_files/#': 'href="/everyday-examples/#',
    'href="orphaned_files/product-selection-criteria-sheet.pdf"':
        'href="/handouts/product-selection-criteria-sheet.pdf"',
}


# A link written site-absolute ("/everyday-examples/", "/ruler-buckling/")
# leaves the site when it is served from a subpath, as GitHub Pages serves this
# one from /me-en-372-student-template/. post_process_pages() makes each one
# relative to its page, which also works for deploy previews at any path.
SITE_ABSOLUTE = re.compile(r"""(\s(?:href|src)=["'])/(?!/)""")

INTERNAL_PAGE = re.compile(r"(-context|^edison-|^tooling-survey)", re.I)


def unpublish_internal_pages() -> int:
    """Remove the working notes GitBuilding renders alongside a tutorial.

    A project directory holds its *-context.md, Edison feedback and tooling
    survey next to the student pages, and GitBuilding renders every markdown
    file it finds, so ruler-buckling shipped five internal documents to the
    public site (measured 2026-08-28: the context page alone was 30 KB). They
    are removed after the build; scripts/check_built_site.py fails if any is
    still there, and nothing student-facing links to them.
    """
    removed = 0
    for page in list(SITE.rglob("*.html")) + list(SITE.rglob("*.md")):
        if INTERNAL_PAGE.search(page.stem):
            # Two --only builds can run side by side; the other one may have
            # removed the same page between the listing and the unlink.
            page.unlink(missing_ok=True)
            removed += 1
    print(f"removed {removed} internal working pages from the site")
    return removed


def copy_vendor() -> None:
    """Serve MathJax from the site, and drop the theme's Google Fonts import."""
    if MATHJAX_SRC.is_dir():
        dest = SITE / "assets" / "vendor" / "mathjax"
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(MATHJAX_SRC, dest)
    stripped = 0
    for css in SITE.rglob("*.css"):
        text = css.read_text(encoding="utf-8")
        new = WEB_FONT_IMPORT.sub("", text)
        if new != text:
            css.write_text(new, encoding="utf-8")
            stripped += 1
    print(f"removed the web font import from {stripped} style sheets")


def post_process_pages():
    """Add the light color-scheme meta and a hub bar to every generated page.

    GitBuilding's nav is project-local, so without this a student who lands on
    a tutorial has no link back to the index.

    Also repairs the links GitBuilding orphaned. That has to happen here, after
    the build, for the same reason the hub bar does: anything written into the
    markdown gets rewritten by GitBuilding on the way out.
    """
    bars = 0
    mathed = 0
    moneyed = 0
    orphans = 0
    relinked = 0
    for page in SITE.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        # Depth below _site decides how far the site root is: /slug/page.html -> ../
        depth = len(page.relative_to(SITE).parts) - 1
        home = "../" * depth if depth else "./"

        if 'name="color-scheme"' not in text and "<head>" in text:
            text = text.replace("<head>", COLOR_SCHEME_META, 1)

        if "MathJax-script" not in text and "</head>" in text:
            marked = mark_math(text)
            if marked != text:
                text = marked.replace("</head>", MATHJAX.replace("{home}", home), 1)
                mathed += 1

        # Money is written `\$15` in the markdown so it cannot be mistaken for
        # an equation, and markdown leaves the backslash in place because `$`
        # is not one of the characters it escapes. Take it out here, after
        # mark_math, so the escape has already done its one job.
        unescaped = math_markdown.unescape_currency(text)
        if unescaped != text:
            text = unescaped
            moneyed += 1

        if "hub-bar" not in text and "<body>" in text:
            text = text.replace(
                "<body>", "<body>\n" + HUB_BAR.format(home=home), 1
            ).replace("</head>", HUB_BAR_CSS + "</head>", 1)
            bars += 1

        if "orphaned_files/" in text:
            for broken, fixed in ORPHAN_FIXES.items():
                text = text.replace(broken, fixed)
            orphans += 1

        text, n = SITE_ABSOLUTE.subn(lambda m: m.group(1) + home, text)
        relinked += 1 if n else 0

        page.write_text(text, encoding="utf-8")
    print(f"injected hub bar into {bars} pages")
    print(f"loaded the math engine on {mathed} pages carrying equations")
    print(f"unescaped the currency convention on {moneyed} pages")
    print(f"repaired GitBuilding-orphaned links on {orphans} pages")
    print(f"made site-absolute links relative on {relinked} pages")


def copy_thumbnails(manifest: dict, built: set) -> dict:
    """Copy one thumbnail per built tutorial into _site/assets/thumbs/."""
    hero_ids = {}
    if VIDEO_MAP.exists():
        video_config = yaml.safe_load(VIDEO_MAP.read_text(encoding="utf-8"))
        # A lab can have its Stage B orientation videos before its Stage A
        # walkthrough exists -- the reference solves land in whatever order the
        # models cooperate, and the Stage A hero is often last. The sibling
        # comprehension in build_index() already guards for that; this one did
        # not, so adding Lab 7's orientation entry took the whole site build
        # down with KeyError: 'hero' (2026-08-31).
        hero_ids = {
            slug: spec["hero"]["id"]
            for slug, spec in (video_config.get("tutorials") or {}).items()
            if spec.get("hero") and spec["hero"].get("id")
        }

    dest_dir = SITE / "assets" / "thumbs"
    dest_dir.mkdir(parents=True, exist_ok=True)
    thumbs = {}
    for group in manifest["groups"]:
        for tutorial in group["tutorials"]:
            slug = tutorial["slug"]
            if slug not in built:
                continue
            found = thumbnail_for(slug, tutorial, hero_ids)
            if not found:
                print(f"warning: no thumbnail for {slug}", file=sys.stderr)
                continue
            source, name = found
            shutil.copy(source, dest_dir / name)
            thumbs[slug] = name
    print(f"copied {len(thumbs)} card thumbnails")
    return thumbs


def check_boms(strict: bool) -> int:
    """Run the bill-of-materials check as part of the build.

    Edison finding C-12 asked for exactly this: fail the site build when a
    numbered step names an item no Parts.yaml line provides, rather than fixing
    the 147 instances by hand and waiting for the next one. It reports by
    default and only fails the build under `--strict-bom`, because a deploy that
    refuses to publish is worse than one that publishes with a known list while
    the tutorials are being worked through. Turn `--strict-bom` on in
    netlify.toml once the list is empty.
    """
    checker = REPO / "scripts" / "check_tutorial_boms.py"
    if not checker.exists():
        print(f"warning: {checker} is missing, BOM check skipped", file=sys.stderr)
        return 0
    print("$ check_tutorial_boms.py --check", flush=True)
    result = subprocess.run([sys.executable, str(checker), "--check"], cwd=REPO)
    if result.returncode and not strict:
        print("BOM check reported problems (not fatal without --strict-bom)",
              file=sys.stderr)
        return 0
    return result.returncode


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skip-pdf", action="store_true")
    ap.add_argument("--only", help="build a single tutorial slug (for local iteration)")
    ap.add_argument("--skip-bom-check", action="store_true",
                    help="do not run scripts/check_tutorial_boms.py")
    ap.add_argument("--strict-bom", action="store_true",
                    help="fail the build when the BOM check reports anything")
    args = ap.parse_args()

    if not args.skip_bom_check and check_boms(args.strict_bom):
        return 1

    manifest = yaml.safe_load((ROOT / "tutorials.yaml").read_text(encoding="utf-8"))
    slugs = [t["slug"] for g in manifest["groups"] for t in g["tutorials"]]
    if args.only:
        slugs = [s for s in slugs if s == args.only]

    SITE.mkdir(exist_ok=True)
    built = set()
    failed = []
    for slug in slugs:
        try:
            if build_project(slug):
                built.add(slug)
        except subprocess.CalledProcessError as exc:
            failed.append(slug)
            print(f"ERROR: build failed for {slug}: {exc}", file=sys.stderr)

    if "ruler-buckling" in built:
        build_ruler_buckling_pdfs(args.skip_pdf)

    copy_handouts()

    build_everyday_guide()

    publish_schedule_thumbs()
    copy_static()

    if (REPO / "scripts" / "ppt" / "spec_to_html.py").exists():
        build_review_decks()
    thumbs = copy_thumbnails(manifest, built)
    (SITE / "index.html").write_text(
        landing_page(manifest, built, thumbs), encoding="utf-8"
    )
    (SITE / "_redirects").write_text(
        "".join(f"{old} {new} 301\n" for old, new in LEGACY_REDIRECTS), encoding="utf-8"
    )
    post_process_pages()
    copy_vendor()
    unpublish_internal_pages()
    print(f"built {len(built)}/{len(slugs)} tutorials into {SITE}")

    # The link check, over the site as the Pages workflow uploads it: the MkDocs
    # pages it has already built into ../../_site, with these tutorials copied
    # in. A broken link fails this step, so the deploy waits for the fix.
    mkdocs_site = REPO.parent / "_site"
    if args.only:
        pass
    elif mkdocs_site.is_dir():
        sys.path.insert(0, str(REPO / "tools"))
        import check_links  # noqa: E402
        if check_links.main([str(mkdocs_site), str(SITE)]):
            failed.append("the link check (tools/check_links.py)")
    else:
        print(f"link check skipped: no MkDocs build at {mkdocs_site} (run mkdocs build -d ../_site first)")
    if failed:
        print(f"FAILED: {', '.join(failed)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
