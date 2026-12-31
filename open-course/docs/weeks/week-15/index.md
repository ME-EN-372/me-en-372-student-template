---
week: 15
title: Trusting a finite element result; course review
as_taught: Mon Dec 7 to Fri Dec 11, 2026
meetings:
  - {day: "Mon to Thu", item: "Oral defense appointments, by sign-up", page: ../../project/oral-defense-rubric.md}
  - {day: Mon, item: "L39: trusting a finite element result", page: l39-fea-credibility.md}
  - {day: Wed, item: "L40: course review and what comes next", page: l40-course-review.md}
  - {day: Thu, item: "Lab 14: project showcase, part 2, and the finite element wrap-up", page: ../week-14/lab-14.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L39 and L40 presentations", required: true}
  - {day: Wed, time: "17:00", item: "Lab 13 write-up", page: ../week-13/lab-13.md, required: true}
  - {day: Wed, time: "17:00", item: "P4a: showcase video", page: ../../project/p4-report-and-video.md#p4a-the-showcase-video, required: true}
  - {day: Thu, time: "17:00", item: "Lab 14 submission", page: ../week-14/lab-14.md, required: true}
  - {day: Fri, time: "17:00", item: "P4: final analysis package", page: ../../project/p4-report-and-video.md#p4-the-final-analysis-package, required: true}
---

# Week 15: Trusting a finite element result; course review

## By the end of the week you can

- show that a finite element result has converged, and recognize a peak
  stress that cannot converge;
- check a finite element result by hand, and say which questions only a
  measurement of the real part can settle;
- name the limit that governs a part (strength, stiffness, stability or
  fatigue life), and find a ball bearing's rating life.

## Read before class

- For L39 (required): Shigley [§19-1, p. 976][S19-1], the finite element
  method; [§19-4, p. 982][S19-4], mesh generation;
  [§19-6, p. 985][S19-6], boundary conditions; and [§19-7, p. 986][S19-7],
  modeling techniques. Optional: §19-3, p. 979, the solution process (no
  link available).
- For L40 (required): [§1-17, p. 30][S1-17], design topic
  interdependencies. Optional: [§11-1, p. 591][S11-1] to
  [§11-3, p. 594][S11-3], rolling bearings and their life.

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L39: Trusting a finite element result](l39-fea-credibility.md):
  verification and validation, mesh convergence, stress singularities, hand
  checks and restraints, all on CalculiX models. Pre-class presentation:
  [L39 presentation](slides/l39-fea-credibility-pre-class.html){target=_blank}.
- [L40: Course review and what comes next](l40-course-review.md): one
  pipeline and four limits, the five relations the course rests on, and the
  machine elements that come next. Pre-class presentation:
  [L40 presentation](slides/l40-course-review-pre-class.html){target=_blank}.

## Homework

No homework this week.

## Lab

- [Lab 14: Project showcase, part 2, and the finite element wrap-up](../week-14/lab-14.md):
  each team's finite element model set against its hand calculation, and
  the showcase videos. Clicks are in the
  [step-by-step tutorial](../../lab-14-showcase-fea-wrap/index.html).
  [Key](../week-14/lab-14-key.md).
- The [Lab 13](../week-13/lab-13.md) write-up, from Week 14, is due this
  week.

## Project

- P4a, the showcase video, and P4, the final analysis package, are due this
  week: see [P4a and P4](../../project/p4-report-and-video.md) and the
  [design project](../../project/index.md).
- The [oral defense](../../project/oral-defense-rubric.md) is a short
  appointment for each student, scheduled separately. Its sign-up is
  announced at least two weeks before the first appointment.

<!-- shigley-links -->
[S1-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/66[data-uuid-dad5838a8380414784fb2e6609bc94c8]!/4
[S11-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/384[data-uuid-fabc2997fd18481390a931d5e250933d]!/4
[S11-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/388[data-uuid-7456b326324741b59c8504900398ab26]!/4
[S19-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/622[data-uuid-320ba27ce8ad4f548ad4022ed77f0b0d]!/4
[S19-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/628[data-uuid-654e61a9c91943fe89c43ff5335b1315]!/4
[S19-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/632[data-uuid-22cf9d5c07394cc2bb6604ae9918a5cc]!/4/2[data-uuid-04035d2df3d6491dbd01a039424f016d]/6[data-uuid-94c7ab2c4c2449d2abc912415c8875c6]/1:783[upp%2Cort]
[S19-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/634[data-uuid-6c5cc71416a145ef8c52a86aa96ad5ff]!/4
