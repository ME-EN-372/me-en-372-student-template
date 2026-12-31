# Lab Sheets: ME EN 372 Hands-On Activities

This folder contains **full, classroom-ready lab handouts** for selected activities from `./hands-on-activities.md`. Each handout is a single self-contained Markdown file with embedded SVG figures and is designed to be:

- **Printable** (renders cleanly to PDF via `pandoc`, Marp, or browser print)
- **Copy-distributable** (each student or each group gets one)
- **Self-contained** (a student with the handout, the listed materials, and the cited prerequisite reading should be able to complete the activity without supplemental instruction)

> **Thursday lab sessions:** handouts for the 13 Thursday labs of the adopted Fall 2026
> schedule (9 FEA computer labs + 4 teardown-project labs; Lab 6 was dropped on
> 2026-09-24 for Exam 1 Part 1, per
> Schedule D)
> live in `thursday-labs/`. The sheets below are the
> lecture-embedded hands-on activity handouts.

## Available lab sheets

| File | Activity in master doc | LO | Duration | Format |
|---|---|---|---|---|
| [`graham-cracker-bending-lab.md`](graham-cracker-bending-lab.md) | New (per Beth Hess), graham cracker 3-pt vs. 4-pt bending | LO1, LO3, LO4 | 50 min | Small group of 3 |
| [`ruler-buckling-lab.md`](ruler-buckling-lab.md) | Activity 6.3, Ruler Column Buckling (End Conditions) | LO6 | 50 min (long form) or 15 min (short form) | Pairs |
| [`fea-validation-bracket-lab.md`](fea-validation-bracket-lab.md) | Activity 7.3, 3D-Printed FEA Validation (Edison Round-3 High-wow; standardized prediction, test, diagnose variant) | LO3, LO7, LO8 | 2 × 50 min | Groups of 3 |
| [`design-build-test-mini-competition-lab.md`](design-build-test-mini-competition-lab.md) | Activity 9.1, Design-Build-Test Mini Competition (Edison Round-3 High-wow; scaffolded bracket-challenge variant) | LO1, LO4, LO7, LO8, LO9 | 2 × 50 min + at-home build | Groups of 3-4 |
| [`design-build-test-competition-lab.md`](design-build-test-competition-lab.md) | Cross-Cutting Activity 2, Design-Build-Test Competition (Edison Round-3 High-wow; scaffolded prediction-to-failure variant) | LO1, LO3, LO4, LO6, LO7, LO8, LO9 | Semester-long, 50-min test day | Groups of 5-6 |
| [`paper-clip-fatigue-lab.md`](paper-clip-fatigue-lab.md) | Activity 2.1, Paper Clip Fatigue (Edison Round-3 fixes: honest "not an S-N curve" framing, controlled amplitude, no in-class torch) | LO2 | 50 min (long) / 25 min (short) | Pairs |
| [`chalk-tootsie-roll-failure-lab.md`](chalk-tootsie-roll-failure-lab.md) | Activities 2.2 & 4.1, Failure-Plane Challenge (Edison Round-3 variant: class vote, measured fracture angles, real-metal reconciliation, yield-criterion caution) | LO2, LO4 | 50 min (long) / 15 min (demo) | Groups of 3 |
| [`bolted-joint-clamping-lab.md`](bolted-joint-clamping-lab.md) | Activity 5.2, Bolted-Joint Prediction Challenge (Edison Round-3 format: projected instrumented station, repeated tightenings, per-team bolt kits) | LO5 | 50 min | Teams of 3-4 + one projected station |
| [`castigliano-z-bar-lab.md`](castigliano-z-bar-lab.md) | **RETIRED** with Castigliano's theorem (Aug 2026, issue 78). Kept so the catalog link still resolves. Was Activity 3.4, Z-Bar Segment Summation (new July 2026, from GitHub issue No. 70: "move the wall" partial sums + sleeve isolation of individual integrals) | LO3 | 50 min (long) or 20 min (demo) | Teams of 3-4 + front-of-room unit |

## Figures

All figures are author-original SVGs in `figures/`. They are released under the same license as the rest of this repository (see `./LICENSE`) and can be edited with any vector-graphics tool (Inkscape, Illustrator, or a text editor, SVG is XML).

- `3point-bend-setup.svg`, three-point bend test schematic
- `4point-bend-setup.svg`, four-point bend test schematic
- `bending-shear-moment-diagrams.svg`, side-by-side V and M diagrams
- `euler-end-conditions.svg`, the four standard Euler cases with K and P_cr ratios
- `ruler-buckling-setup.svg`, how to physically realize each end condition with a ruler
- `bracket-load-test-setup.svg`, standardized cantilever-bracket load test (clamp, hanging load, fiducial mm scale); shared by FEA-01, DBT-01, DBT-02
- `predict-test-diagnose-cycle.svg`, the five-element individual-accountability cycle (predict → measure → reconcile → exit question, with class-pooled reveal)
- `paperclip-fatigue-cycle.svg`, one full bend cycle definition + the pooled "cycles-to-failure vs. bend amplitude" plot (explicitly labeled *not* an S-N curve)
- `torsion-fracture-planes.svg`, brittle 45° helical vs. ductile transverse fracture in torsion, with the pure-shear stress element and the failure-plane ≠ yield-criterion caution
- `bolted-joint-torque-tension.svg`, bolted-joint cross-section with T = K·F_i·d and typical nut-factor values (Shigley Table 8-15)
- `castigliano-z-bar-demo.svg` (**retired** with the theorem, Aug 2026), the Z-bar with its five strain-energy integrals mapped to segments (bending + torsion), and the three "move the wall" clamp configurations with predicted partial-sum shares

## Lab-sheet template

Every lab sheet follows this section structure for consistency. New sheets should follow the same outline:

1. **Header block**, Lab #, title, course, LO mapping, version date, duration, group size, materials cost
2. **Learning objectives**, 3-5 bullet points, written in student-facing language and tied to course LOs
3. **Background**, short concept review with 1-2 figures; lists prerequisite reading (Shigley sections)
4. **Hand calculations**, 3-6 short items worked in the writeup, with the quick predictions committed to the repository in the session before anything is measured; nothing is due before the session (the before-session assignment was removed 2026-08-28)
5. **Materials**, materials list with quantities per group. A safety line appears only for the real-hazard activities named in gitbuilding/_shared/SAFETY.md, and it is one or two plain sentences
6. **Procedure**, numbered, step-by-step instructions with embedded figures
7. **Data tables**, pre-formatted blank tables to be filled in during the activity
8. **Analysis**, calculation steps and discussion prompts
9. **Deliverables**, what each group/student submits and when
10. **Wrap-up / debrief prompts**, 3-5 instructor-led discussion questions
11. **Instructor notes**, separate section with timing, common errors, scoring rubric, safety/EHS notes, and a parts-cost recap

### Individual-accountability elements (required in every sheet)

The single most repeated improvement across all 29 Edison Round-3 evaluations (see `./hands-on-activities-edison-round3-wow-factor.md`) was one template, regardless of topic. Every lab sheet, existing and new, must therefore include all five of these elements, mapped into the sections above:

- **(a) Individual committed prediction** before touching any hardware, a numeric or sketched prediction committed to the student's own repository (one per student) at the top of the Procedure, before the first measurement. Predictions are never revised after testing.
- **(b) A measured (not just observed) outcome**, the Procedure must yield at least one number per team (load-deflection, angle, count), recorded in the Data tables.
- **(c) A required reconciliation**, at least one Analysis question that forces students to compare their prediction with the measurement and explain the discrepancy (percent error plus a ranked or one-sentence cause).
- **(d) An individual exit question**, one short question each student answers alone in the last ~5 minutes, listed in the Deliverables; it should target the concept most at risk of misconception.
- **(e) A per-pair comparison**, each pair holding its own number against the hand or chart value, with the debrief asking the room. The earlier version of this element, a class-pooled reveal with a shared spreadsheet and a projected histogram, was retired by the instructor on 2026-09-12 ("hard to navigate" live) and is out of every lab sheet.

## Converting to PDF for distribution

```bash
# install once
brew install pandoc librsvg          # macOS; use apt on Ubuntu

# convert any lab sheet to PDF
cd lab-sheets
pandoc graham-cracker-bending-lab.md -o graham-cracker-bending-lab.pdf \
       --pdf-engine=xelatex \
       -V geometry:margin=0.75in \
       -V mainfont="Helvetica"
```

The SVG figures will rasterize via `librsvg`. If you prefer a Word-style handout, replace `--pdf-engine=xelatex` with `-o lab.docx`.

## Adding a new lab sheet

1. Copy one of the existing files as a starting point.
2. Update the header block and section content.
3. Add new SVG figures to `figures/` (or reuse existing ones).
4. Add the new file to the **Available lab sheets** table above.
5. If the lab is for an activity that already has a writeup in `./hands-on-activities.md`, link the new handout from that activity's section.
