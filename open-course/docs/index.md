# ME EN 372: Machine Design, an open course

Welcome. These are the materials of ME EN 372, Mechanical System Design
Fundamentals, a junior course at Brigham Young University (BYU) for students
who have passed statics and mechanics of materials. It follows Shigley's
*Mechanical Engineering Design* and covers stress analysis, deflection, static
failure, fatigue, shafts, pressure vessels and press fits, bolted joints and
buckling. Most weeks have a Thursday finite element analysis (FEA) lab, and a
semester-long project takes a used product apart and analyzes one of its
components.

## Two editions

- **Fall 2026, as taught:** the course's pages as they stood in Fall 2026,
  frozen. Dates, links and logistics refer to that semester at BYU.
- **Revised:** the same course, revised page by page after Fall 2026. Each
  page says at the top which edition it is in and whether a person has checked
  it. [Week 2](weeks/week-02/index.md) was the first revised week and is the
  model for the rest. Every week has since been revised.

Several labs ran differently from their handouts in Fall 2026. From Lab 5 on,
the finite element labs ran in a shorter form: students followed a walkthrough
video and handed in screenshots. Labs 8, 9 and 11 also changed exercise.
Lab 8 modeled an engine piston in fatigue in place of the keyed shaft, Lab 9
was topology optimization of a beam in place of the analysis studio, and
Lab 11 modeled a gear pair and a slider-crank in place of the pressure vessel
and press fit. The student template keeps the
[lab instructions students used](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/labs).

## How the site is organized

- **[By week](weeks/index.md):** the semester in order. Each week has its
  Shigley reading and its lectures and, when the week had them, its homework
  with the key and its lab with the tutorial and the key.
- **[By topic](topics/index.md):** the same material grouped by subject, with
  the Shigley sections each topic follows.
- **[Thursday labs](labs/index.md):** every lab's handout, the finite element
  labs' keys and tutorials, and the format of a lab report.
- **[Hands-on activities](activities/index.md):** short experiments with cheap
  materials, each with a prediction to write down before the test.
- **[Design project](project/index.md):** the product teardown project and its
  assignments.
- **[Assessments](assessments/index.md):** the exams' format and coverage, the
  practice exams with keys, the equation sheet and the rubrics.
- **[Course](course/index.md):** policies, notation and the schedule.
- **[For instructors](instructors/adapt.md):** how to reuse and adapt the
  course, how pages are checked, how the course was made, the options for
  hosting it and for a course assistant, and the demonstrations still to
  film.

## What each item is

| Item | What you will find |
|---|---|
| Lecture | A page that explains the idea before the worked examples, and an interactive presentation that runs in the browser (arrow keys step through it, and each question hides its answer until you click); L1 has only its page |
| Homework | The problem set and the key, with figures |
| Lab | The handout, the step-by-step tutorial, and the key with the reference results |
| Project | The product teardown project and its rubrics |
| Rubrics and exams | How homework, pre-class check-ins and lab reports were graded; the [assessments page](assessments/index.md) also has the exam material the open copy holds |

## Working through it on your own

You need no account. Start at [Week 1](weeks/week-01/index.md) and go in
order.

- **Your progress stays in your browser.** Every week has at least one
  presentation with interactive pieces: slides that wait for your prediction
  or answer, some with numbers set by your own problem number. Those
  presentations save your answers, and their "Your progress" panel exports,
  imports and resets them. Course pages offer to take you back
  to the page or presentation you opened last. Your progress is not sent
  anywhere.
- **Do:** the lectures and their presentations, the homework (each week page
  links the key; check your work against it after you have done it), and the
  labs if you have Ansys Workbench (each tutorial shows every click). Its
  free version, Ansys Student, runs on Windows, limits a structural model to
  128K nodes or elements, and now goes only to verified students and
  educators ([Ansys Student](https://ansys.synopsys.com/academic/students/ansys-student),
  read 31 December 2026).
- **Skip or adapt:** the pre-class check-ins, Assignment 0, the course
  repository and its AI assistant, the oral defense, and the submission links
  and due times. They belonged to the class enrolled in Fall 2026. Where a
  page asks you to hand something in, keep it for yourself and compare it
  with the key. The design project, written for a team, can be done alone
  and checked against its [rubric](project/rubric.md).
- **The textbook links** open the publisher's reader through BYU and need a
  BYU login. Each one also gives the section and page, so you can find the
  same place in any copy of Shigley.

## Build it or adapt it

The site is built from markdown files in a public repository. To build it on
your own computer:

```bash
git clone --branch open-course https://github.com/ME-EN-372/me-en-372-student-template.git
cd me-en-372-student-template/open-course
pip install -r requirements.txt
mkdocs serve
```

To teach from it, fork the repository with all its branches.
[Reusing and adapting the course](instructors/adapt.md) says what to change
first and how to publish your copy.

## License (proposed)

Course content is proposed for [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
you may reuse and adapt it with credit. Code is proposed for the MIT license.
Third-party images keep their own licenses, credited where they appear. The
BYU name and marks are not licensed. See [License and credits](instructors/license.md).
