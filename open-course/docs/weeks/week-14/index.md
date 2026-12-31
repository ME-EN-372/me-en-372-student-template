---
week: 14
title: Columns and buckling
as_taught: Mon Nov 30 to Fri Dec 4, 2026
meetings:
  - {day: Mon, item: "L36: Euler columns and end conditions", page: l36-euler-columns.md}
  - {day: Wed, item: "L37: intermediate columns and eccentric loads", page: l37-intermediate-columns.md}
  - {day: Thu, item: "Lab 13: buckling finite element analysis", page: ../week-13/lab-13.md}
  - {day: Fri, item: "L38: buckling design", page: l38-buckling-design.md}
due:
  - {day: Mon, time: "12:00", item: "Pre-class check-in on the L36, L37 and L38 presentations", required: true}
  - {day: Fri, time: "17:00", item: "Homework 12", page: homework-12.md, required: true}
---

# Week 14: Columns and buckling

## By the end of the week you can

- find the load at which a slender part in compression buckles, and choose
  the end-condition constant that matches how its ends are really held;
- decide whether a column is long (Euler) or intermediate (Johnson), and find
  the largest stress when the load sits off the column's axis;
- size a column for a design factor, from a stock size, and check every axis
  it can buckle about.

## Read before class

- For L36 (required): Shigley [§4-11, p. 218][S4-11], compression members,
  and [§4-12, pp. 218 to 221][S4-12], long columns with central loading,
  including the end-condition constants of Table 4-3, p. 219.
- For L37 (required): [§4-13, p. 221][S4-13], intermediate columns, and
  [§4-14, p. 223][S4-14], columns with eccentric loading. Optional:
  [§4-15, p. 226][S4-15], struts.
- For L38 (required): the round-column design equations at the end of
  [§4-12, p. 221][S4-12] and in [§4-13, p. 222][S4-13]. Optional:
  [§4-16, p. 228][S4-16], elastic stability of thin walls and plates.

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L36: Euler columns and end conditions](l36-euler-columns.md): why a
  slender column fails by stiffness, the Euler load, the end-condition
  constant and the slenderness ratio. Pre-class presentation:
  [L36 presentation](slides/l36-euler-columns-pre-class.html){target=_blank}.
- [L37: Intermediate columns and eccentric loads](l37-intermediate-columns.md):
  Johnson's parabola, the transition slenderness ratio, and the secant
  formula. Pre-class presentation:
  [L37 presentation](slides/l37-johnson-columns-pre-class.html){target=_blank}.
- [L38: Buckling design](l38-buckling-design.md): sizing a round column from
  stock, and checking both axes of a link. Pre-class presentation:
  [L38 presentation](slides/l38-buckling-design-pre-class.html){target=_blank}.

## Homework

- [Homework 12](homework-12.md): four problems on long, intermediate and
  eccentrically loaded columns, and a column design.
  [Key](homework-12-key.md).

## Lab

- [Lab 13: Buckling finite element analysis](../week-13/lab-13.md): an
  eigenvalue buckling model checked against the Euler load, and a nonlinear
  model of an imperfect column. Clicks are in the
  [step-by-step tutorial](../../lab-13-buckling-fea/index.html).
  [Key](../week-13/lab-13-key.md). The write-up is due in
  [Week 15](../week-15/index.md).

<!-- shigley-links -->
[S4-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]
[S4-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4
[S4-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4
[S4-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4
[S4-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/194[data-uuid-c10fccc87b4b41b69b21bd6ffed3af82]!/4
[S4-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/196[data-uuid-415e3b7bdfe14968b14bdc00dfff92bb]!/4
