[FEA workstation]:Parts.yaml#FEAWorkstation
[PLA filament]:Parts.yaml#PLAFilament
[project worksheet]:Parts.yaml#ProjectWorksheet

# 3D-Printed FEA Validation Mini-Project: Design, Predict, Break

**Course:** ME EN 372, Machine Design  
**Activity:** 7.3 (= Cross-Cutting Activity 3) · Builds: defensible finite element analysis, alongside deflection, failure-theory, and structured-method skills · Shigley [Ch. 4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/164[data-uuid-ee61bd98efdd41e19eec3e781557ff76]!/4), [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), Ch. 5, Ch. 19  
**Duration:** 2-3 class sessions plus homework (Session 1: design & analysis, 50 min · between sessions: print · Session 2: test & compare, 50 min)  
**Group size:** teams of 3-4

## Background

Every FEA activity so far verified simulation against *theory*. This project
closes the loop against *reality*: your team designs a small PLA bracket in
SolidWorks, predicts its stiffness and strength three ways, hand
calculation, FEA on the [FEA workstation]{Qty: 1, Cat: tool}, and a signed,
committed number, then 3D-prints it from [PLA filament]{Qty: 1, Cat: part},
clamps it to a bench, hangs a known load on it, and pulls it to failure.
Design-Build-Test workflows like this are among the most impactful
activities in the FEA-education literature: Bailey (2015) measured
statistically significant gains in students' ability to *apply and evaluate*
FEA results after fabricating and testing physical prototypes, and Paudel
et al. (2015) showed that 3D-printed specimens let students learn "through
failure" cheaply and early.

The workflow follows the standardized **prediction, test, diagnose** structure:
committed predictions signed *before* printing, required mesh-convergence
and boundary-condition checks, percent-error diagnosis with a one-change
revision, and a class-pooled predicted-vs-measured plot at the end.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/GHjopp47vvQ" title="Understanding the Finite Element Method" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Understanding the Finite Element Method](https://www.youtube.com/watch?v=GHjopp47vvQ). The Efficient Engineer.* What the solver is actually doing between "Solve" and a colored plot, and therefore which of its answers you are entitled to trust without a hand check.

### More on this

- [Introduction to Simulations (FEA)](https://www.youtube.com/watch?v=CQ9Dff4TOfs). SolidWorks With Aryan: driving the software, click by click.
- [Validate Your 3D Printed Parts with Simulation](https://www.youtube.com/watch?v=67-2ts70srE). Hawk Ridge Systems: a worked model-vs-measurement validation.


## What you will build / measure

You will build a **clamped cantilever bracket** (envelope ≤ 120 × 40 ×
15 mm, ≤ 20 g) that carries a 2 kg service load hung from a 5 mm hole, and
measure two numbers against your predictions: **tip deflection at the
service load** (expect on the order of ~1 mm for a sensible design) and
**failure load** (expect tens of newtons up to ~100 N). The learning goal is
the three-way comparison, hand calculation vs. FEA vs. physical test, 
which teaches *when and why FEA is necessary*, and what all simulations
inherit from their material properties and boundary conditions.

## Steps in this guide

1. [.](01-design-the-bracket.md){step}
2. [.](02-predict-hand-and-fea.md){step}
3. [.](03-print-the-part.md){step}
4. [.](04-load-test.md){step}
5. [.](05-compare-and-diagnose.md){step}

## As a semester project (Cross-Cutting Activity 3)

This mini-project doubles as **Cross-Cutting Activity 3: FEA Validation
Mini-Project**. A single artifact that exercises most of the course in one
arc. Instructors running it in the larger role should grade each phase
against the matching learning outcome:

| Phase (step page) | Learning outcomes exercised |
|---|---|
| Hand deflection & stiffness prediction (step 2) | you can estimate deflection |
| Failure-load prediction & failure-location call (steps 2, 4) | you can apply static failure theories at a stress concentration |
| FEA model, convergence and BC checks (step 2) | you can defend an FEA model and its decisions |
| Percent-error diagnosis and one-change revision (step 5) | you can diagnose with the structured method |
| Team report + class-pooled plot (step 5) | you can write the analysis up like practice does |

Semester-scale extensions: iterate the one-change revision through a second
print-and-test cycle; run both FDM and SLA versions to isolate process
effects; CNC-machine one metal bracket as a class demonstration of material
effects. Budget stays modest either way: fixtures \$50, \$150 one-time,
filament \$20, $80/semester (~$1-5 per printed part).

---

**Cheapest variant:** the instructor prints **one benchmark bracket** for
the whole class (identical geometry for every team, ~\$5 total). Teams still
do their own hand calcs, FEA, and signed predictions, then watch the single
class test and diagnose their errors against it. The
[project worksheet]{Qty: 1, Cat: tool} works unchanged, and identical
geometry makes the class-pooled plot a true precision study.

**Prerequisite activities:** the Thursday Ansys lab track (start at
<a href="/lab-01-fea-onboarding/">Lab 1</a>) or
<a href="/solidworks-model-exploration/">SolidWorks Pre-Built Model
Exploration</a> (7.2). This project assumes you can already build, mesh,
converge, and question a static study.
