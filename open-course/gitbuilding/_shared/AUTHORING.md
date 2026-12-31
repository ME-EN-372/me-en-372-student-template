# Authoring conventions for ME EN 372 GitBuilding tutorials

Every hands-on tutorial is its own GitBuilding project at `gitbuilding/<slug>/`,
built into `gitbuilding/_site/<slug>/` by `gitbuilding/build_site.py` and listed
on the landing page via `gitbuilding/tutorials.yaml`. The exemplar project is
[`gitbuilding/ruler-buckling/`](./ruler-buckling/), copy its patterns.

**Read [`docs/writing-style-guide.md`](../../docs/writing-style-guide.md) before writing any
prose.** These pages are student-facing, so the same rules apply: no em or en
dashes, nothing that sounds pretentious or generated, terms defined before use,
no unexpanded acronyms, real dates rather than "tomorrow", and never write as
though the reader intends to cheat. Check with
`python scripts/check_style.py gitbuilding`.

## Required files per project

- `buildconf.yaml`, copy the ruler-buckling one; change `Title:`; keep the BYU
  colors, `Fussy: False`, `PageBOMTitle`, license `CC-BY-4.0`.
- `index.md`, the overview page (see structure below). Must be the GitBuilding
  landing page and link every step page in order with
  `[.](01-foo.md){: .navigation}`-free plain GitBuilding step links:
  `1. [.](01-prep.md)` style stepwise links (see ruler-buckling `index.md`
  bottom: a numbered list of `[](NN-name.md)` links makes GitBuilding treat
  them as steps and build prev/next navigation).
- `NN-*.md` step pages (2-6 of them): numbered, kebab-case.
- `Parts.yaml`, every physical part/tool referenced with `[part name]{Qty: N, Cat: part|tool}`
  syntax on first use in a step. Include `Name`, `Description`, `Specs`, and
  `Suppliers` with **real links only** (Amazon/McMaster/Uline/manufacturer).
  If unsure a link is real, give the supplier and search text instead of a URL.
  Supplier data for a part in the shared catalog is **not** edited here, see
  "The bill of materials is checkable" below.
- `assets/byu-theme.css` and `assets/byu-monogram-white.svg`, copy verbatim
  from `gitbuilding/ruler-buckling/assets/` (GitBuilding auto-links every CSS
  file in `assets/`).
- `.gitignore`, copy from ruler-buckling (`_build/`, `_site/`).

## index.md structure (match ruler-buckling)

1. H1 title.
2. Metadata block: **Course**, **Activity** (id + LO + Shigley section),
   **Duration**, **Group size**.
3. `## Background`, short conceptual intro. Embed 1-2 relevant YouTube videos
   with the `youtube-nocookie.com/embed/` iframe pattern from ruler-buckling
   **only if the video id appears in `hands-on-activities/hands-on-activities.md`**
   (Video Resources section or the activity's own entry), never invent ids.
4. `## What you will build / measure`, one paragraph + the learning goal.
5. One plain sentence on the hazard, with no heading, only where a real one
   exists (a load released on purpose, a preloaded spring, heat, a blade).
   Foam, chalk, paper and sponges get no safety text at all.
6. Numbered list of links to the step pages.

## Step page structure

- H1, then the work: concrete numbered instructions, expected observations,
  data-recording prompts (tables where useful), and a short "What this shows"
  connection to theory. Equations are LaTeX, `$...$` inline and `$$...$$` on
  their own line, never italics with `<sup>` tags: the site loads MathJax on
  any page that carries one (`build_site.py`), `scripts/math_markdown.py` is
  the one definition of what counts, and `scripts/check_equations.py` fails the
  build when a typed equation is added. Money is written `\$15` so it is never
  read as math. Rule and examples: `docs/writing-style-guide.md`, section 5.
- Reference parts with `[part]{Qty: .}` on first use so the BOM builds.

## Content source of truth

All pedagogy content (objective, materials, cost, procedure summary,
assessment ideas, Shigley alignment, video suggestions) comes from
`hands-on-activities/hands-on-activities.md`, expand it into full
step-by-step instructions; do not contradict it. Supplier links from
`hands-on-activities/hands-on-activities-bill-of-materials.md` may also be
used.

## The bill of materials is checkable

A student is told to run these activities from the listed bill of materials and
nothing else, so the BOM has to be able to carry them. Edison finding C-12 was
147 places where it could not: a numbered step reaching for a catch box, a
collection cup, zip ties, a spacer or a worksheet that no `Parts.yaml` line
provided. Rather than fix those one at a time, the rule is enforced:

```
python scripts/check_tutorial_boms.py --check
python scripts/check_tutorial_boms.py --check --project spaghetti-truss
```

Five things it will tell you about, and what each one wants:

- **refs**, an inline `[alias]{Qty: ...}` with no `[alias]:Parts.yaml#Key`
  definition on the same page, or one pointing at a key `Parts.yaml` does not
  have. Add the definition, or fix the key.
- **steps**, a numbered step naming something the course stocks as a part
  somewhere and this project does not stock at all. Add the `Parts.yaml` line
  and mark the mention up. If the item genuinely is not needed, rewrite the
  step so it does not ask for it. Only ordered-list items are read, and only
  where the term is used as a noun, so "hook a shock cord to the beam" is not
  a demand for a hook.
- **basis**, a quantity that does not say what it is a quantity of. `Qty: 1`
  next to a sentence handing a marker to every student orders one marker
  for a section of ninety. Write `Qty: '1 per student'`. Per team, per
  station, per section, per kit and per class are all fine where they are true;
  personal protective equipment has to be per person.
- **catalog**, supplier data in `Parts.yaml` that has drifted from
  `gitbuilding/_shared/parts-catalogue.yaml`. **Correct the catalog, not the
  `Parts.yaml`**, then run `python scripts/sync_tutorial_boms.py --write`.
  29 of the 32 projects are synced, and a hand edit to a synced line is
  reverted the next time anyone syncs, silently.
- **placement**, an activity in `tutorials.yaml` whose `placements:` list is
  missing or disagrees with its `course_use` prose.

`scripts/sync_tutorial_boms.py --check` is the narrower gate for the catalog
alone and is the one wired into the ordering workflow.

## Verify before you're done

From the project directory run `gitbuilding build-html` and confirm it exits 0
and `_site/index.html` exists. Never commit `_build/` or `_site/`. Then run
`python scripts/check_tutorial_boms.py --check --project <slug>` and expect no
findings for your project.
