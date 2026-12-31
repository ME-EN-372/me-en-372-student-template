---
# DRAFT for the Journal of Open Source Education (JOSE). Not submitted.
# On 31 December 2026, https://jose.theoj.org/ said that JOSE is not accepting
# submissions while its board deliberates on eligibility changes (see also
# https://github.com/openjournals/jose/issues/36). This draft is written to be
# ready when JOSE reopens. Before it is submitted:
#   - the instructor confirms the authors, affiliations and ORCID iDs below;
#   - BYU confirms the licenses (LICENSE-CONTENT.md and LICENSE-CODE.md are PROPOSED);
#   - rerun `python open-course/paper/count_course.py`; on a mismatch, update
#     the numbers it names and the count date in "Learning objectives and content";
#   - the authors complete the AI usage disclosure, and add the affirmation it
#     asks for only if it is true;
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

ME EN 372, Mechanical System Design Fundamentals, is a junior course at
Brigham Young University (BYU) for students who have passed statics and
mechanics of materials. This repository publishes it as an open course:
lectures, homework keys, finite element labs with tutorials and keys, and a
product teardown project. It follows Shigley's *Mechanical Engineering Design*
[@nisbett2024shigley], cited by section and printed page rather than copied.
One edition is the course as taught in Fall 2026, frozen as a git tag; the
other is revised page by page through pull requests.

# Statement of need

Instructors who teach machine design from Shigley usually write their own
lectures, problems and computer labs. Open materials exist, such as MIT
OpenCourseWare's Elements of Mechanical Design, under a license that excludes
commercial use [@culpepper2009]. This course is for an instructor who would
rather adapt a complete course. Its pages are plain text in a public
repository, proposed for CC BY 4.0 with code under MIT, and built with MkDocs
[@mkdocs; @mkdocsmaterial]. Each lab has a step-by-step tutorial, and each
finite element lab after the first has a hand calculation to check the model
against. Revised weeks
draw parts from CadQuery models [@cadquery] and diagrams with matplotlib
[@hunter2007], keep each script beside its figure, and recompute every number
they state with a script.

# Learning objectives and content

The course has 9 learning outcomes: free-body, shear and moment diagrams;
static and fatigue combined loading; estimating deflection; static failure
theories; stress analysis; buckling prediction; finite element software;
structured problem solving; and real-world applications and lifelong learning.
Topics follow Shigley chapters 1 to 8 and 19.

Counted on 31 December 2026 by `paper/count_course.py`, the open copy covers
15 weeks: 40 lectures with 39 interactive presentations; 13 Thursday labs
(8 finite element labs and 5 project labs), with keys for 11 of them; 44
step-by-step tutorials; and keys for 9 homework sets. It holds no exam papers
yet, and the course's third exam is not part of the open course. The folder
has 2,350 files and 444 pages a reader can open, 22 of them revised.

# Instructional design

A week has three 50-minute lectures and a Thursday lab. Before each lecture,
students step through a browser presentation that hides each answer until a
click. Homework uses one format: given, find, sketch,
assumptions, equations, solution and sanity check.

Lab 1 introduces the software. From Lab 2 on, students in a finite element
lab work a hand calculation, build the model in Ansys Workbench, compare the
two, and defend one modeling decision, such as where to read a stress; many
labs also collect a prediction before the model is solved. A walkthrough
video recorded by a teaching assistant and a GitBuilding tutorial
[@gitbuilding] carry the clicks, so the handout can give the reason for each
step. Machine design courses have paired finite element software with hand
analysis before [@ryan2004]; here the pairing runs through the semester.

The project is a product teardown, a disassemble, analyze and assemble
activity of the kind used in design education [@ogot2008; @dalrymple2011].
Teams buy a used product with at least three machine elements for 15 dollars
or less, take it apart on video, analyze one idealized component by hand,
model it with finite elements, and reconcile the two in a final package and an
oral defense.

# How the materials were made

The instructor and the teaching assistants taught the course in Fall 2026
from a private repository. AI coding agents, Claude models run through Claude
Code and its GitHub Action [@claudecode; @claudecodeaction], drafted most of
the materials at the instructor's request, working through GitHub issues and
pull requests. People steered the work, reviewed some of it and
corrected what they found; there is no record that a person read every page
before students saw it. A publication filter then copied the course into this
repository without student data, exams awaiting a person's decision, the third
exam, other instructors' material, textbook content or passwords. A checker flags banned phrasing, links into
private systems, and pages missing from the review ledger, where every page
starts as "AI only".

# Revision goals

The revised edition follows 9 revision goals kept in the repository, such as
explaining each concept before any worked example, giving each kind of
information one home (a week's dates live only in its front matter), and
having each lab give the reason for every step and leave the student one
decision. Week 2 was rebuilt first, as the model. These are goals for the
materials, not findings about students.

# Adopting the course

An instructor forks the repository with all its branches and works in the
`open-course/` folder of the `open-course` branch (`main` is the student
template). `pip install -r requirements.txt` and `mkdocs serve` build the
site, and a Pages workflow, moved into `.github/workflows/`, publishes it.
Revised weeks keep their dates in front matter, so a new calendar is one edit
per week. The labs are written for Ansys Workbench; the Week 2 lab model is
also solved with the open-source solver CalculiX [@dhondt2004]. The keys are
public and can be removed from a fork. Third-party images keep their own
licenses.

# Experience of use

These materials were used to teach the course at BYU in Fall 2026.

**[Placeholder: evaluation with students. To be written only after BYU's
Institutional Review Board (IRB) has made a determination on the study, and
only with the data that determination allows.]**

# AI usage disclosure

Generative AI drafted most of the course materials and this paper. This
section follows the Open Journals AI policy [@jossai].

- **Course materials.** Claude models from Anthropic, in Claude Code and its
  GitHub Action, drafted most of the lecture pages and presentations, homework
  problems and keys, lab handouts, keys and tutorials, figures and figure
  scripts, and the site hook, checker and review ledger. Commits in the public
  repository name Claude Opus 5.5 and Claude Opus 5.6.
  **[To confirm by the authors: every model and version used in the private
  repository during Fall 2026.]**
- **This paper.** Claude Opus 5.5 (`claude-opus-5-5`), in one Claude Code run
  started from a GitHub issue, drafted the text, `paper.bib` and
  `count_course.py`, made the counts, and checked the references.
- **Human review.** On the count date, no page has a recorded check by a
  person in the review ledger.
- **[To be completed by the authors, only if it is true: the affirmation that
  people reviewed, modified and validated the AI-generated content.]**

# Ethics statement

This paper describes teaching materials and how they were made; it reports
no student feedback, survey results or grades. BYU policy does not allow the
results of human subject research done without IRB review to be published,
and the IRB, not the investigator, decides whether a study is exempt
[@byuhrpp; @byuirb]. Any evaluation will go through that process first.
Student names, grades, comments and work were filtered out before publication.

# References
