---
week: 8
title: Fatigue, the endurance limit, notches and the Goodman diagram
as_taught: Mon Oct 19 to Fri Oct 23, 2026
meetings:
  - {day: Mon, item: "L20: fatigue, S-N curves and the endurance limit", page: l20-fatigue-sn-curves.md}
  - {day: Wed, item: "L21: Marin factors and notch sensitivity", page: l21-marin-notch.md}
  - {day: Thu, item: "Lab 8: shaft with a keyway, the stress-concentration factor from finite element analysis", page: lab-8.md}
  - {day: Fri, item: "L22: fluctuating stresses and the Goodman diagram", page: l22-goodman.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L20, L21 and L22 presentations", required: true}
  - {day: Wed, time: "17:00", item: "Lab 7 submission", page: ../week-07/lab-7.md, required: true}
  - {day: Fri, time: "17:00", item: "Homework 7", page: homework-7.md, required: true}
---

# Week 8: Fatigue, the endurance limit, notches and the Goodman diagram

## By the end of the week you can

- estimate how long a steel part lasts under a stress that repeats, from its
  ultimate strength and the S-N diagram, and say when its life has no end;
- correct the endurance limit for a real part's surface, size, loading and
  reliability, and correct the stress for a notch;
- find the fatigue factor of safety of a part whose stress swings about a
  mean, and check it against yielding on the first cycle.

## Read before class

- For L20 (required): Shigley [§6-1, p. 298][S6-1], introduction to fatigue;
  [§6-7, p. 314][S6-7], the stress-life method and the S-N diagram; and
  [§6-8, p. 316][S6-8], the idealized S-N diagram for steels.
- For L21 (required): Shigley [§6-9, p. 321][S6-9], the endurance limit
  modifying factors, and [§6-10, p. 332][S6-10], stress concentration and
  notch sensitivity. The stress-concentration charts are in
  [Table A-15, p. 1060][TA-15].
- For L22 (required): Shigley [§6-11, p. 337][S6-11], fluctuating stresses;
  [§6-12, p. 339][S6-12], the fluctuating-stress diagram; and
  [§6-13, p. 345][S6-13], fatigue failure criteria.

Symbols for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L20: Fatigue, S-N curves and the endurance limit](l20-fatigue-sn-curves.md):
  why a part cracks under a stress well below yield, and how long it lasts.
  Pre-class presentation:
  [L20 presentation](slides/l20-fatigue-sn-pre-class.html){target=_blank}.
- [L21: Marin factors and notch sensitivity](l21-marin-notch.md): the
  endurance limit of a real part, and what a notch does to it in fatigue.
  Pre-class presentation:
  [L21 presentation](slides/l21-marin-notch-pre-class.html){target=_blank}.
- [L22: Fluctuating stresses and the Goodman diagram](l22-goodman.md): a
  stress that swings about a mean, and the factor of safety against fatigue
  and against yield. Pre-class presentation:
  [L22 presentation](slides/l22-goodman-pre-class.html){target=_blank}.

## Homework

- [Homework 7](homework-7.md): three problems on the life of a feeder spring,
  the size of a vibrating screen's hanger rod and the safety of a tractor
  spindle.
  [Key](homework-7-key.md).

## Lab

- [Lab 8: Shaft with a keyway](lab-8.md): the stress-concentration factor of
  a keyway from a finite element model, against the chart value. Clicks are in
  the [step-by-step tutorial](../../lab-08-shaft-keyway-kt/index.html).
  [Key](lab-8-key.md) and [model writeup](lab-8-model-writeup.md).

<!-- shigley-links -->
[S6-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4
[S6-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/248[data-uuid-ba00d66f046c4fd396ea5d4e7e85ebb5]!/4
[S6-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/250[data-uuid-e09ad60674fe4764801475114468a18e]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[S6-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/254[data-uuid-8ce6afad177b482199b0a720276d73e1]!/4
[S6-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/256[data-uuid-1d7b185dd4c242aba29c6642e38325a7]!/4
[S6-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/258[data-uuid-e94b054cc8b146b7942dcc1fd61c5e09]!/4
[S6-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
