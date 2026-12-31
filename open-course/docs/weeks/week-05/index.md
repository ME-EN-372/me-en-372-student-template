---
week: 5
title: Deflection by integration and superposition; designing for stiffness; review
as_taught: Mon Sep 28 to Fri Oct 2, 2026
meetings:
  - {day: Mon, item: "L11: deflection by integration and superposition", page: l11-deflection.md}
  - {day: Wed, item: "L12: deflection carried to a design decision", page: l12-deflection-design.md}
  - {day: Thu, item: "Lab 5: mesh convergence at a groove and at a sharp corner", page: lab-5.md}
  - {day: Fri, item: "L13: review for Exam 1", page: l13-review.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L11 to L13 presentations", required: true}
  - {day: Fri, time: "17:00", item: "Homework 4", page: homework-4.md, required: true}
---

# Week 5: Deflection by integration and superposition; designing for stiffness; review

## By the end of the week you can

- find how far a shaft, arm or beam deflects and how much it tilts at a
  bearing, by integrating the bending moment or by adding standard cases;
- size a part to a deflection limit, and say whether stiffness or strength
  sets its size;
- carry one part from its reactions to its largest stress and its deflection,
  and check each step.

## Read before class

- For L11 (required): Shigley [§4-1, p. 180][S4-1], spring rates;
  [§4-3, p. 182][S4-3], deflection due to bending, with worked
  [Example 4-1, p. 184][X4-1]; and [§4-5, p. 187][S4-5], superposition, with
  the beam cases of [Table A-9, p. 1047][TA-9]. Section 4-6 (singularity
  functions) is not used in this course. Optional: [§7-5, p. 403][S7-5], the
  deflection and slope limits that gears and bearings set on a shaft.
- For L12 (required): [§4-5, p. 187][S4-5] again, with worked
  [Examples 4-2, p. 187][X4-2], [4-3, p. 188][X4-3] and
  [4-4, p. 189][X4-4].
- For L13 (required): the [exams page](../../assessments/index.md), and your
  own notes from Weeks 1 to 5.

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L11: Deflection by integration and superposition](l11-deflection.md):
  stiffness as a requirement, the moment-curvature relation, and a roller and
  a crane boom worked through. Pre-class presentation:
  [L11 presentation](slides/l11-deflection-pre-class.html){target=_blank}.
- [L12: Deflection carried to a design decision](l12-deflection-design.md):
  loads the table does not list, overhangs, and sizing a beam to a deflection
  limit. Pre-class presentation:
  [L12 presentation](slides/l12-worked-deflection-pre-class.html){target=_blank}.
- [L13: Reactions, stress and deflection review](l13-review.md): the review
  for Exam 1, whose day is on the [Week 6 page](../week-06/index.md); one part
  carried from its supports to its stress, deflection and factor of safety,
  and a hollow shaft in torsion. Pre-class presentation:
  [L13 presentation](slides/l13-exam-review-pre-class.html){target=_blank}.

## Homework

- [Homework 4](homework-4.md): four problems on bending stress and deflection,
  by integration and by superposition, and sizing a shelf to a deflection
  limit. [Key](homework-4-key.md).

## Lab

- [Lab 5: Mesh convergence at a groove and at a sharp corner](lab-5.md): refine a finite element mesh until a
  stress stops changing, and recognize a stress that never converges. Clicks
  are in the [step-by-step tutorial](../../lab-05-mesh-convergence/index.html).
  [Key](lab-5-key.md).

<!-- shigley-links -->
[S4-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4
[S4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4
[S4-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4
[S7-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/288[data-uuid-4b8cc6ed97ee414089cdf1682d891bab]!/4
[TA-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]
[X4-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]
[X4-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]
[X4-3]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/18[data-uuid-30a43377afbd483fbbc4e96f50b0703b]/2[data-uuid-3ea347b13dc14927b6fe25026d291dfb]/1:9[e%204%2C%E2%80%933]
[X4-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]
