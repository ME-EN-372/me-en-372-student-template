---
week: 4
title: "Combined loading: the critical point, principal stresses and three-dimensional stress"
as_taught: Mon Sep 21 to Fri Sep 25, 2026
meetings:
  - {day: Mon, item: "L8: combined loading I, the critical point", page: l8-critical-point.md}
  - {day: Wed, item: "L9: combined loading II, from the machine's loads to the critical point", page: l9-full-pipeline.md}
  - {day: Thu, item: "Lab 4: teardown bazaar", page: lab-4.md}
  - {day: Fri, item: "L10: combined loading III, the general stress state and every load at once", page: l10-three-dimensional-stress.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L8, L9 and L10 presentations", required: true}
  - {day: Wed, time: "17:00", item: "Lab 3 report", page: ../week-03/lab-3.md, required: true}
  - {day: Thu, time: "17:00", item: "Lab 4 submission", page: lab-4.md, required: true}
  - {day: Fri, time: "17:00", item: "Homework 3", page: homework-3.md, required: true}
---

# Week 4: Combined loading: the critical point, principal stresses and three-dimensional stress

## By the end of the week you can

- find the critical point of a machine part that carries bending, torsion,
  axial and shear loads at once, by comparing the outer fiber with the
  neutral axis at the critical section;
- turn the stresses there into the three principal stresses and the largest
  shear stress, and say when the largest shear acts through the thickness
  rather than in the surface;
- run the whole chain, from a machine's power, gear forces and thrust to the
  stress at the critical point;
- find the principal stresses of a general three-dimensional stress state,
  such as one inside a part, from the invariants of the stress tensor.

## Read before class

- For L8 (required): Shigley [§3-5, p. 101][S3-5], Cartesian stress
  components, and [§3-7, p. 109][S3-7], general three-dimensional stress,
  with the three Mohr's circles of [Figure 3-14, p. 110][F3-14].
- For L9 (required): Shigley [§3-12, p. 126][S3-12] again, for torque and
  power. Optional: [§13-14, p. 727][S13-14], the forces at a spur-gear mesh.
- For L10 (required): Shigley [§3-7, p. 109][S3-7], with worked
  [Example 3-6, p. 111][X3-6].

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L8: Combined loading I: the critical point and the largest shear
  stress](l8-critical-point.md): where each stress peaks on a section, the
  stress element at a surface point, and the three Mohr's circles, on a
  go-kart axle and a compressor tank. Pre-class presentation:
  [L8 presentation](slides/l8-combined-loading-critical-point-pre-class.html){target=_blank}.
- [L9: Combined loading II: from the machine's loads to the critical
  point](l9-full-pipeline.md): the five-step pipeline, worked on a
  front-loading washer's drum shaft and a pump shaft with axial thrust.
  Pre-class presentation:
  [L9 presentation](slides/l9-combined-loading-worked-pre-class.html){target=_blank}.
- [L10: Combined loading III: the general stress state and every load at
  once](l10-three-dimensional-stress.md): the stress tensor and its
  invariants, on the pressurized bore of a hydraulic rotary actuator and a
  motorcycle countershaft where the neutral axis governs. Pre-class
  presentation:
  [L10 presentation](slides/l10-stub-shaft-3d-stress-pre-class.html){target=_blank}.

## Homework

- [Homework 3](homework-3.md): four problems on stress concentration and
  combined loading: a lug wrench, an oil hole in a gearbox shaft, a street
  sign in the wind and a point inside a crank web.
  [Key](homework-3-key.md).

## Lab

- [Lab 4: Teardown bazaar](lab-4.md): the first project lab. Steps are in the
  [step-by-step tutorial](../../lab-04-teardown-bazaar/index.html).
  [Key](lab-4-key.md).

<!-- shigley-links -->
[F3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/14[data-uuid-7772f7e9cc254d22b99df521ea8f95ea]/4/2[data-uuid-e01b6261ae9e493b983b3e5682be0c70]/4/1:5[hr%E2%80%99%2Cs%20c]
[S13-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/472[data-uuid-c468f7d57fe2418b942c89705c92866b]!/4
[S3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[X3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]
