---
week: 9
title: Fatigue under combined loading, fatigue design of shafts, and cumulative damage
as_taught: Mon Oct 26 to Fri Oct 30, 2026
meetings:
  - {day: Mon, item: "L23: fatigue under combined loading", page: l23-combined-fatigue.md}
  - {day: Wed, item: "L24: fatigue design of a shaft", page: l24-shaft-fatigue-design.md}
  - {day: Thu, item: "Lab 9: analysis studio (project lab 2)", page: lab-9.md}
  - {day: Fri, item: "L25: cumulative damage and Miner's rule", page: l25-miners-rule.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L23, L24 and L25 presentations", required: true}
  - {day: Wed, time: "17:00", item: "Lab 8 write-up", page: ../week-08/lab-8.md, required: true}
  - {day: Thu, time: "17:00", item: "Lab 9 submission", page: lab-9.md, required: true}
  - {day: Fri, time: "17:00", item: "Homework 8", page: homework-8.md, required: true}
---

# Week 9: Fatigue under combined loading, fatigue design of shafts, and cumulative damage

## By the end of the week you can

- combine bending, axial and torsional stresses at a notch into von Mises
  alternating and midrange stresses, and find the fatigue and first-cycle
  yield factors of safety;
- check every stress raiser along a shaft, name the one that governs, and size
  a shaft for a required factor of safety;
- predict the life of a part under a mix of load levels with Miner's rule, and
  say how far to trust the prediction.

## Read before class

- For L23 (required): Shigley [§6-16, p. 359][S6-16], combinations of loading
  modes. Review the modified Goodman line in [§6-13, p. 345][S6-13].
- For L24 (required): Shigley [§7-4, p. 392][S7-4], shaft design for stress,
  with the first-pass stress-concentration factors in
  [Table 7-1, p. 398][T7-1].
- For L25 (required): Shigley [§6-17, p. 363][S6-17], cumulative fatigue
  damage. Review the S-N line between $10^3$ and $10^6$ cycles in
  [§6-8, p. 316][S6-8].

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L23: Fatigue under combined loading](l23-combined-fatigue.md): von Mises
  alternating and midrange stresses, the yield check, and two parts worked
  through. Pre-class presentation:
  [L23 presentation](slides/l23-combined-fatigue-pre-class.html){target=_blank}.
- [L24: Fatigue design of a shaft](l24-shaft-fatigue-design.md): checking
  every feature, and sizing a shaft for a factor of safety. Pre-class
  presentation:
  [L24 presentation](slides/l24-shaft-fatigue-design-pre-class.html){target=_blank}.
- [L25: Cumulative damage and Miner's rule](l25-miners-rule.md): life under a
  load history, and how far to trust it. Pre-class presentation:
  [L25 presentation](slides/l25-miners-rule-pre-class.html){target=_blank}.

## Homework

- [Homework 8](homework-8.md): four problems on combined-loading fatigue,
  shaft checks and sizing, and Miner's rule. [Key](homework-8-key.md).

## Lab

- [Lab 9: Analysis studio (project lab 2)](lab-9.md): the team idealizes its
  project component for hand analysis. Clicks are in the
  [step-by-step tutorial](../../lab-09-analysis-studio/index.html).
  [Key](lab-9-key.md) and [model write-up](lab-9-model-writeup.md).

<!-- shigley-links -->
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[S6-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/266[data-uuid-1ced23a29182485cb0b939378295e4f7]!/4
[S6-17]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/268[data-uuid-ef6db0f2aaeb4d5389fb2f87c30c725d]!/4
[S7-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4
[T7-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/286[data-uuid-efe1f0910b4d4bef8ff2a750e3871c03]!/4/2[data-uuid-a6e988fe7a39420e9e4941e3ecff63f0]/8[data-uuid-c95c6a41d85446cda0cdfad764471f38]/26[data-uuid-c6d586a3282b4b838e7c85e0bc07ab8d]/2[data-uuid-e3b4241f4f934700a15ed4c2e174a153]
