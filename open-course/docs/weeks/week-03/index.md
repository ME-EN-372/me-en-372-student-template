---
week: 3
title: Bending stress, transverse shear and stress concentrations
as_taught: Mon Sep 14 to Fri Sep 18, 2026
meetings:
  - {day: Mon, item: "L5: bending stress", page: l5-bending-stress.md}
  - {day: Wed, item: "L6: transverse shear", page: l6-transverse-shear.md}
  - {day: Thu, item: "Lab 3: shear against bending", page: lab-3.md}
  - {day: Fri, item: "L7: stress concentrations", page: l7-stress-concentrations.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L5, L6 and L7 presentations", required: true}
  - {day: Wed, time: "17:00", item: "Lab 2 report", page: ../week-02/lab-2.md, required: true}
  - {day: Fri, time: "17:00", item: "Homework 2", page: homework-2.md, required: true}
  - {day: Fri, time: "17:00", item: "Project P1: product selection", page: ../../project/p1-product-selection.md, required: true}
---

# Week 3: Bending stress, transverse shear and stress concentrations

## By the end of the week you can

- find the critical section and the critical point of a machine part in
  bending, including a section that is not symmetric and a part whose section
  changes along its length, and compute the stress there;
- find the transverse shear stress in a part and the force on the joints of a
  built-up part, and decide whether bending or shear limits it;
- explain why a hole, a groove or a shoulder raises the stress, find the peak
  from a stress-concentration factor, and say when the peak matters.

## Read before class

- For L5 (required): Shigley [§3-10, p. 114][S3-10], normal stresses for
  beams in bending, including the stress distribution in
  [Figure 3-18, p. 114][F3-18].
- For L6 (required): Shigley [§3-11, p. 118][S3-11], shear stresses for beams
  in bending, with the largest values for common sections in
  [Table 3-1, p. 121][T3-1].
- For L7 (required): Shigley [§3-13, p. 136][S3-13], stress concentration,
  with the plate and hole of [Figure 3-34, p. 136][F3-34]; the charts are in
  [Table A-15, p. 1060][TA-15].

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L5: Bending stress](l5-bending-stress.md): where the critical section and
  the critical point of a part in bending are, sections that are not
  symmetric, and two machine parts worked through. Pre-class presentation:
  [L5 presentation](slides/l5-bending-stress-pre-class.html){target=_blank}.
- [L6: Transverse shear](l6-transverse-shear.md): where the shear stress
  peaks, when it limits a part, and the force on the joints of a built-up
  part. Pre-class presentation:
  [L6 presentation](slides/l6-transverse-shear-pre-class.html){target=_blank}.
- [L7: Stress concentrations](l7-stress-concentrations.md): why a hole or a
  shoulder raises the stress, how a stress-concentration chart is read, and
  when the peak matters. Pre-class presentation:
  [L7 presentation](slides/l7-stress-concentrations-pre-class.html){target=_blank}.

## Homework

- [Homework 2](homework-2.md): four problems on bending stress and transverse
  shear. [Key](homework-2-key.md). Lecture 7 is practiced in
  [Homework 3](../week-04/homework-3.md).

## Lab

- [Lab 3: Shear against bending](lab-3.md): finite element models of a
  cantilever from very short to very long, to find how short a beam has to be
  before its shear stress matters. Clicks are in the
  [step-by-step tutorial](../../lab-03-shear-versus-bending/index.html).
  [Key](lab-3-key.md).

<!-- shigley-links -->
[F3-18]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4/2[data-uuid-fc57dc125e9b44ddb3e2b958ae26edd0]/28[data-uuid-2e03b7ce21b8452da29ad7847b3fa62d]/4/2[data-uuid-8ceabc0f1f054df992254166aa893e40]/4/1:21[cco%2Crdi]
[F3-34]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/22[data-uuid-5a6841ae6b4d49a88acc478bf8d1eb76]/4/2[data-uuid-bcc43b26c8d34b9a846f2ba53ed8ab2f]/4/1:19[nsi%2Con%20]
[S3-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4
[S3-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[T3-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
