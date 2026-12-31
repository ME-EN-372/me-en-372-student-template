---
# DRAFT for the Journal of Open Source Education (JOSE). Not submitted.
# On 31 December 2026, https://jose.theoj.org/ said that JOSE is not accepting
# submissions while its board deliberates on eligibility changes (see also
# https://github.com/openjournals/jose/issues/36). This draft is written to be
# ready when JOSE reopens. Before it is submitted:
#   - the instructor confirms the authors, affiliations and ORCID iDs below;
#   - BYU confirms the licenses (LICENSE-CONTENT.md and LICENSE-CODE.md are PROPOSED);
#   - fetch the main branch (the script reads how the labs ran from it), rerun
#     `python open-course/paper/count_course.py`, and on a mismatch update the
#     numbers it names and the count date in "Learning objectives and content";
#   - the authors complete the AI usage disclosure, and add the affirmation it
#     asks for only if it is true;
#   - "Experience of use" restates how the labs ran from the "Two editions"
#     section of docs/index.md; count_course.py checks that the two agree;
#   - the evaluation placeholder stays as it is unless BYU's IRB has made a
#     determination on the study;
#   - the release is archived (for example on Zenodo) and its DOI added;
#   - the authors add acknowledgements if they want them (no student names).
title: 'ME EN 372 Machine Design: an open course that pairs hand calculations with finite element models'
tags:
  - machine design
  - mechanical engineering
  - finite element analysis
  - product teardown
  - open educational resources
authors:
  - name: Sterling G. Baird  # TO CONFIRM (instructor): author list, order and ORCID iDs
    affiliation: 1
affiliations:
  - name: Brigham Young University, Provo, Utah, United States  # TO CONFIRM (instructor)
    index: 1
date: 31 December 2026
bibliography: paper.bib
---

# Summary

ME EN 372, Mechanical System Design Fundamentals, is a junior machine design
course at Brigham Young University (BYU) on the loads a component carries, the
stresses and deflections they cause, and whether it fails by yielding,
fracture, fatigue or buckling. This repository publishes its lectures,
homework keys, finite element labs with tutorials and keys, and product
teardown project as an open course. It follows Shigley's *Mechanical
Engineering Design* [@nisbett2024shigley], citing it by section and printed
page. One edition is the Fall 2026 materials, frozen as a git tag; the other
is being revised page by page. The revised edition is published at
<https://me-en-372.github.io/me-en-372-student-template/>.

# Statement of need

An instructor who teaches machine design from Shigley needs lectures, problems
and computer labs to go with the book. Open materials exist, such as MIT
OpenCourseWare's Elements of Mechanical Design, under a license that excludes
commercial use [@culpepper2009]. This is a complete course to adapt:
plain-text pages in a public repository, proposed for CC BY 4.0 with code
under MIT, and built with MkDocs [@mkdocs; @mkdocsmaterial]. Week 2, revised
first as the model, draws its parts with CadQuery [@cadquery] and its diagrams
with matplotlib [@hunter2007], and recomputes every number it states with a
script.

# Learning objectives and content

The course has 9 learning outcomes: free-body and shear and moment diagrams;
static and fatigue combined loading; deflection of structural members; static
failure theories; stress analysis of components; buckling prediction; finite
element analysis; structured problem solving; and real-world applications and
technical communication. Topics follow Shigley chapters 1 to 8, 11, 14 and
19; chapters 11 and 14, on bearings and gears, supply one section each.

Counted on 31 December 2026 by `paper/count_course.py`, the open copy covers
15 weeks: 40 lectures with 39 interactive presentations, 25 of them with
practice pieces; 13 Thursday lab
handouts (8 for finite element labs and 5 for project labs), with keys for 13
of them; 44 step-by-step tutorials; and keys for 12 homework sets. It holds 2
practice exams with their keys but no exam papers. Of its 416 pages, 277 have
been revised.

# Instructional design

A typical week has three 50-minute lectures and a Thursday lab. Before every
lecture after the first, students step through a browser presentation that
hides each answer until a click. Homework follows one format: given, find,
sketch, assumptions, equations, solution and sanity check.

Lab 1 introduces the software. From Lab 2 on, each finite element lab handout
has students work a hand calculation, build the model in Ansys Workbench and
compare the two, as machine design courses have done before [@ryan2004];
several first ask for a prediction. As the revision goals ask of every lab,
the revised Lab 2 gives a reason for each step, leaves the clicks to a
GitBuilding tutorial [@gitbuilding] and a video recorded by a teaching
assistant, and asks students to defend one modeling decision.

The project is a product teardown, close to the disassemble, analyze and
assemble activities studied in design education [@ogot2008; @dalrymple2011],
though the product is not reassembled into working order. Teams buy a used
product with at least three distinct machine elements for 15 dollars or less
before tax, take it apart on video, analyze one idealized component by hand,
model it with finite elements, and reconcile the two in a final package that
each student defends orally.

# How the materials were made

The course was taught in Fall 2026 from a private repository. Artificial
intelligence (AI) coding agents, Claude models run through Claude Code and its
GitHub Action [@claudecode; @claudecodeaction], drafted most of the materials
at the instructor's request through GitHub issues and pull requests. People
steered the work, reviewed some of it and corrected what they found; there is
no record that a person read every page before students saw it. A publication
filter copied the course here, leaving out student data and grades, exams
awaiting a person's decision, the third exam, and textbook text and figures,
among other things. A checker flags banned phrasing, links into private
systems, and pages missing from the review ledger, where every page starts as
"AI only".

# Revision goals

The revised edition follows 9 revision goals kept in the repository, such as
explaining each concept before any worked example and giving each kind of
information one home. These are goals for the materials, not findings about
students.

# Adopting the course

An instructor forks the repository with all its branches and works in the
`open-course/` folder of the `open-course` branch, where `pip install -r
requirements.txt` and `mkdocs serve` build the site and the included GitHub
Pages workflow publishes it. The labs use Ansys Workbench; the Week 2 lab
model is also solved with the open-source CalculiX [@dhondt2004]. The keys are
public and can be removed from a fork, and third-party images keep their own
licenses.

# Experience of use

These materials were used to teach the course at BYU in Fall 2026, and several
labs ran differently from their handouts. From Lab 5 on, the finite element
labs ran in a shorter form, with a walkthrough video and screenshots handed
in, and Labs 8, 9 and 11 changed exercise, to an engine piston in fatigue,
topology optimization of a beam, and a gear pair with a slider-crank. The
student template on the `main` branch keeps the instructions students used.

**[Placeholder: evaluation with students. To be written only after BYU's
Institutional Review Board (IRB) has made a determination on the study, and
only with the data that determination allows.]**

# AI usage disclosure

This journal's documentation has no AI policy, so this section follows the
policy of the Journal of Open Source Software [@jossai].

- **Course materials.** Claude models from Anthropic, in Claude Code and its
  GitHub Action, drafted most of the pages, presentations, keys, tutorials,
  figure scripts and site tools. Commits in the public repository name Claude
  Opus 5.5 and Claude Opus 5.6.
  **[To confirm by the authors: every model and version used in the private
  repository during Fall 2026.]**
- **This paper.** Claude Opus 5.5 (`claude-opus-5-5`), in one Claude Code
  run, drafted the text, `paper.bib` and `count_course.py`, made the counts,
  and checked the references.
- **Human review.** On the count date, no page has a recorded check by a
  person in the review ledger.
- **[To be completed by the authors, only if it is true: the affirmation that
  people thoroughly reviewed, modified and validated all AI-generated content
  and made the primary design decisions.]**

# Ethics statement

This paper describes teaching materials and how they were made; it reports no
student feedback, survey results or grades. BYU policy does not allow the
results of human subject research done without IRB review and approval to be
published [@byuhrpp], so any evaluation with students will go to BYU's IRB
first.

# References
