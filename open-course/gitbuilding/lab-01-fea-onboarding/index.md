# Lab 1: Finite Element Onboarding: Teams, Tools, and a First Look at Stress

**Duration:** 50 min  
**Format:** computer lab; individual stations, the bracket model built in pairs; teardown teams formed in the session (within your lab section)  
**Shigley:** [Chapter 1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/32[data-uuid-c7add5e4cc504d288381dabb8d5baa65]!/4) (p. 3, skim, the design process); [§19-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/622[data-uuid-320ba27ce8ad4f548ad4022ed77f0b0d]!/4) (the finite element method, p. 976, skim)  
**Handout:** the hand values, what you hand in, the open decision and the scoring are on the [Lab 1 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-01/lab-1.html); this tutorial has the clicks.

> *The first of the Thursday computer labs. It is setup and orientation, and it runs simpler than the labs that follow: the first fifteen minutes make sure GitHub is set up for every student, and the rest of the session is a guided Ansys walkthrough in which you load a supplied computer-aided design (CAD) file and run basic stress and deformation tests on it. Teardown teams are formed at the end of the session.*

Read this page before your section meets. Nothing for this lab is due before the session.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/gONKzxTlIh8" title="ME EN 372 Lab 1 - FEA Onboarding: Cantilever Bracket in Ansys Mechanical [Human-narrated]" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[ME EN 372 Lab 1 - FEA Onboarding: Cantilever Bracket in Ansys Mechanical [Human-narrated]](https://www.youtube.com/watch?v=gONKzxTlIh8). BYU Machine Design.* A teaching assistant doing the whole session live, in the order you will do it: log in at a lab station, pull the start file out of your own course repository, build and solve the bracket, probe the stress at 75 mm and the tip deflection, then halve the element size and watch the number move. Step 18 refines the fixed end face only, twice, instead of halving the element size everywhere.

*All the lab videos, in lab order: the [ME EN 372 Lab Tutorials playlist](https://www.youtube.com/playlist?list=PLNDp5WSKURZQ).*


## Materials & Safety

**Software and accounts needed at your station:** Ansys Workbench (Mechanical), SolidWorks, a browser for GitHub and Canvas, your CAEDM login, your GitHub login. Start file: [`labs/geometry/lab01-onboarding-bracket.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab01-onboarding-bracket.step), already in your course repository under `labs/geometry/`; step 5 says how to fetch it.

- No food or drink at the workstations.
- Save work to your network home directory or a personal USB or cloud folder, **not** the local `C:` drive, which is wiped between logins.

---

## Learning Objectives

By the end of this session you can:

1. Launch Ansys and SolidWorks with working licenses.
2. Say what a finite element model is.
3. Build, solve, and read a stress model.
4. Open your course repository, commit a file to it, and ask `@claude` a first question.
5. Know your teardown team and its first deadline.

---

## Background

_Read before lab._

Finite element analysis (FEA) chops a part into many small, simple pieces (elements), writes the stiffness equations for each, assembles and solves them, and reports fields, stress and deflection, everywhere in the part. What comes out of it depends on four choices the analyst makes: the geometry idealization, the mesh, the material data, and the boundary conditions. From Lab 2 on, each finite element lab pairs the software result with a hand calculation you work yourself. In this session the hand values are worked for you on the [Lab 1 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-01/lab-1.html), so that you can check your model against them.

**The bracket model.** A supplied STEP file ([`labs/geometry/lab01-onboarding-bracket.step`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/labs/geometry/lab01-onboarding-bracket.step) in your course repository) of a flat cantilever bracket plate:

| Property | Value |
|---|---|
| Plate | 120 mm long × 40 mm wide × 6 mm thick |
| Hole | 12 mm diameter, on the centerline, 30 mm from the fixed edge |
| Support | the 40 mm × 6 mm end face at the left end, fixed in all three translations |
| Load | 100 N total, downward and out-of-plane, distributed over the 40 mm × 6 mm end face at the right end |
| Material | structural steel, E = 200 GPa, ν = 0.30 |

![Interactive 3D preview of lab01-onboarding-bracket.step](models/lab01-onboarding-bracket.glb)

_Drag to rotate, scroll to zoom. For Ansys, use the STEP file linked above, not the preview mesh._

![The bracket plate, with regions A to D and probe points 1 to 3](figures/lab01-bracket-regions-probes.png)

*The bracket in top view, dimensions in mm, axes as in the start file. Regions: **A**, the fixed end face, and **D**, the loaded end face, both seen edge-on and drawn heavy; **B**, the edge of the hole; **C**, the top face; points **1**, **2**, **3** are where you probe the model (step 16). Point 1 is on the top face at the edge of the hole, at the place you choose (the handout's decision). The load points into the page, downward. Course figure, drawn by [make_lab01_figures.py](https://me-en-372.github.io/me-en-372-student-template/labs/figures/make_lab01_figures.py).*

**Optional video support** (legacy BYU ME 372 channel):

- [Intro to FEA](https://www.youtube.com/watch?v=L-vrt7bklBQ) (3:08), what the method does, in plain terms
- [IntroTo FEA and Ansys Total](https://www.youtube.com/watch?v=dOez2dlEz9Q) (15:26), a first walk through the Workbench interface
- [Start2](https://www.youtube.com/watch?v=nkMddlPmv7s) (2:24), starting a project from scratch

---

## Before you come

_Optional; none of this is handed in._

**P-1.** Your GitHub username reaches the course through Assignment 0, Part 1, due the day before this lab (the [Week 1 page](https://me-en-372.github.io/me-en-372-student-template/weeks/week-01/index.html) lists when). If you don't have an account, create one first (free). Your organization invite and your course repository are built from that username overnight, and this lab opens that repository first. If you miss it, submit as soon as you can and tell a teaching assistant at the start of lab; step 2 has a catch-up path.

**P-2.** Confirm you can log in to a CAEDM account at [caedm.et.byu.edu](https://caedm.et.byu.edu/). If you have never had an account, create one there. Optional, and worth doing at home: a login that fails in the session costs you most of it. **You do not need to bring a laptop:** Ansys, SolidWorks, and the bracket model are all on the lab machines.

**P-3.** Read the [Lab 1 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-01/lab-1.html): it has the hand values your model should reproduce and the decision you make at the end. The videos above are the best preview of the session.

---

## Steps in this lab

1. [.](01-github-setup-for-everyone.md){step}
2. [.](02-launch-ansys-and-check-licenses.md){step}
3. [.](03-build-the-bracket-model.md){step}
4. [.](04-solve-then-read-stress-and-deformation.md){step}
5. [.](05-teardown-teams-then-wrap-up.md){step}
6. [.](06-record-your-data.md){step}
7. [.](07-what-to-hand-in.md){step}
