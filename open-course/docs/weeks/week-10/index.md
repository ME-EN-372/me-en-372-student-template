---
week: 10
title: Reliability and statistics in design; pressure vessels and thick-walled cylinders
as_taught: Mon Nov 2 to Fri Nov 6, 2026
meetings:
  - {day: Mon, item: "L26: reliability and statistics in design", page: l26-reliability.md}
  - {day: Wed, item: "L27: pressure vessels, thin and thick walls", page: l27-pressure-vessels.md}
  - {day: Thu, item: "Lab 10: finite element analysis studio (project lab 3)", page: lab-10.md}
  - {day: Fri, item: "L28: thick-walled cylinders", page: l28-thick-walled-cylinders.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L26, L27 and L28 presentations", required: true}
  - {day: Wed, time: "17:00", item: "Lab 9 submission", page: ../week-09/lab-9.md, required: true}
  - {day: Thu, time: "17:00", item: "Lab 10 submission", page: lab-10.md, required: true}
  - {day: Fri, time: "17:00", item: "Homework 9", page: homework-9.md, required: true}
---

# Week 10: Reliability and statistics in design; pressure vessels and thick-walled cylinders

## By the end of the week you can

- estimate the fraction of parts that will fail from the scatter in their
  strength and their load, and choose a design factor or a reliability factor
  $k_e$ that meets a target;
- find the stresses in the wall of a pressurized cylinder, and decide whether
  the thin-wall formulas are close enough or the thick-wall (Lamé) equations
  are needed;
- check a pressurized cylinder against yielding at its bore, and say what a
  thicker wall can and cannot buy.

## Read before class

- For L26 (required): Shigley [§1-12, p. 18][S1-12], reliability and
  probability of failure; [§1-13, p. 22][S1-13], relating the design factor to
  reliability; and [§2-2, p. 46][S2-2], the statistical significance of
  material properties. The reliability factor $k_e$ is in
  [§6-9, p. 321][S6-9], with its values in [Table 6-4, p. 329][T6-4].
- For L27 and L28 (required): Shigley [§3-14, p. 138][S3-14], stresses in
  pressurized cylinders. Optional review: [§3-8, p. 112][S3-8], elastic
  strain, and [§5-5, p. 261][S5-5], the distortion-energy theory.

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L26: Reliability and statistics in design](l26-reliability.md): strength
  and stress as distributions, reliability from their interference, and the
  design factor and $k_e$ for a target. Pre-class presentation:
  [L26 presentation](slides/l26-reliability-pre-class.html){target=_blank}.
- [L27: Pressure vessels, thin and thick walls](l27-pressure-vessels.md): hoop
  and longitudinal stress from equilibrium, strain in the wall, and when a
  wall stops being thin. Pre-class presentation:
  [L27 presentation](slides/l27-pressure-vessels-pre-class.html){target=_blank}.
- [L28: Thick-walled cylinders](l28-thick-walled-cylinders.md): the Lamé
  equations for internal and external pressure, and the yield check at the
  bore. Pre-class presentation:
  [L28 presentation](slides/l28-thick-walled-cylinders-pre-class.html){target=_blank}.

## Homework

- [Homework 9](homework-9.md): four problems on reliability, a thin-walled
  shell, a thick-walled tube and fatigue at a stated reliability.
  [Key](homework-9-key.md).

## Lab

- [Lab 10: Finite element analysis studio](lab-10.md): each team's
  preliminary finite element model of its project component, with a mesh it
  can defend. Clicks are in the
  [step-by-step tutorial](../../lab-10-fea-studio/index.html).
  [Key](lab-10-key.md) and [model writeup](lab-10-model-writeup.md).

<!-- shigley-links -->
[S1-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/56[data-uuid-17c146aefb0e4d8c8bc4215ff068ebb4]!/4
[S1-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/58[data-uuid-d65c09d11a10416eb223feabe538927f]!/4
[S2-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/76[data-uuid-1b7286ba3db04ca091e8d596900bda9c]!/4
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-8]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/136[data-uuid-05073590fdd842b5a7d846d6b4a0245b]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
[S6-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4
[T6-4]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/252[data-uuid-ef4a1c97405e476f90b30a44a7335c3d]!/4/2[data-uuid-95c0a2d9672b44f4b7cc44dc0a2e0e6e]/26[data-uuid-45fb686d6e2d4f3b844e1f8b4879e98e]/12[data-uuid-54a79d56c1a845f68671acb9e2d3e920]/2[data-uuid-dc081fbb4e134e5787cc39ec62731f62]/2[data-uuid-3e7ec3410249428abe10dcce65f4b99e]/2/2/4[data-uuid-cabbb6f3fb1546c389bbea13651608b8]
