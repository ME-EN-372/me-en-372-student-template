---
week: 1
title: "Course introduction; axial and torsional stress, and Mohr's circle"
as_taught: Mon Aug 31 to Fri Sep 4, 2026
meetings:
  - {day: Wed, item: "L1: course introduction, stress, strength and the factor of safety", page: l1-course-introduction.md}
  - {day: Thu, item: "Lab 1: FEA onboarding", page: lab-1.md}
  - {day: Fri, item: "L2: axial and torsional stress, and Mohr's circle", page: l2-axial-torsion-mohr.md}
due:
  - {day: Wed, time: "17:00", item: "Assignment 0, part 1: your GitHub username", required: true}
  - {day: Thu, time: "17:00", item: "Lab 1 submission", page: lab-1.md, required: true}
  - {day: Fri, time: "12:00", item: "Pre-class check-in on L1 and the L2 presentation", required: true}
---

# Week 1: Course introduction; axial and torsional stress, and Mohr's circle

From mechanics of materials you can find the loads on a part and the stress
at a point inside it. This course is about the decision that comes next: is
the part good enough, and how do you know? Answering that takes things
mechanics of materials did not cover. A part that never yields can still
break after two million cycles (fatigue), a strong part can bend too far to
work (stiffness), a slender column collapses below the load its yield
strength suggests (buckling), and bolts, shafts and bearings each fail in
their own way.

## By the end of the week you can

- say what a factor of safety has to cover, and size a part to a design
  factor at its critical section;
- find the axial and torsional stress at the critical point of a machine
  part;
- turn a plane stress element with Mohr's circle to find the principal
  stresses and the stress on a weak plane, such as a weld or the layers of a
  3D print.

## Read before class

- For L1 (required): Shigley [§1-9, p. 13][S1-9], stress and strength;
  [§1-10, p. 15][S1-10], uncertainty; and [§1-11, p. 15][S1-11], design
  factor and factor of safety, with worked [Example 1-1, p. 17][X1-1].
- For L2 (required): Shigley [§3-9, p. 112][S3-9], uniformly distributed
  stresses; [§3-12, p. 126][S3-12], torsion; [§3-5, p. 101][S3-5], Cartesian
  stress components; and [§3-6, p. 102][S3-6], Mohr's circle for plane
  stress. Optional: [§3-7, p. 109][S3-7], general three-dimensional stress.

Symbols and sign conventions for the whole course are on the
[notation page](../../course/notation.md).

## Lectures

- [L1: Course introduction](l1-course-introduction.md): what a factor of
  safety pays for, sizing a part to a design factor at its critical section,
  a winch strap and a jack stand worked through, and the design project. The
  L1 presentation is not part of the open copy.
- [L2: Axial and torsional stress, and Mohr's circle](l2-axial-torsion-mohr.md):
  where the stress is largest in a bar and in a shaft, the stress element,
  Mohr's circle, and a bolt shank and a 3D-printed link worked through.
  Pre-class presentation:
  [L2 presentation](slides/l2-stress-review-pre-class.html){target=_blank}.

## Homework

- No homework is due in Week 1. [Homework 1](../week-02/homework-1.md), due
  in Week 2, covers L1 and L2 together with L3.

## Lab

- [Lab 1: FEA onboarding](lab-1.md): the software, your team, your course
  repository and a first finite element model. Clicks are in the
  [step-by-step tutorial](../../lab-01-fea-onboarding/index.html).
  [Key](lab-1-key.md). [Example submission](lab-1-model-writeup.md).

## Getting set up

- **Assignment 0, part 1 (required, 2 points).** Submit your GitHub username
  on the course's Assignment 0 item in the learning management system. Pick
  one someone can match to a person, such as `first-last`, and put your real
  name and a photo on your GitHub profile, or tell your instructor which
  username is yours. The course builds your
  repository, `me-en-372-<username>`, from it before Lab 1, so a late
  username means no repository in the lab. Part 2, opening the repository
  and asking its AI assistant a first question, is due in Week 2.
- **Your repository** holds your homework, lab writeups and project files.
  Its AI assistant answers comments you leave there; post in your own
  repository, not in the course template. The
  [AI-use policy](../../course/ai-use-policy.md) says what it may be used
  for and how to disclose it.
- **The pre-class check-in (required, 5 points).** Step through the L2
  presentation, spend about five minutes looking through the
  [hands-on activities](../../activities/index.md), then answer the
  check-in's concept questions on L1 and L2. Class time in this course goes
  to activities like those and to problems worked at the board; the
  presentations are done beforehand.
- **The class question (participation).** At the end of every lecture a word
  goes up on the board; type it into that lecture's class question, with
  anything that did or did not make sense.
- **The textbook** is Shigley's *Mechanical Engineering Design*, 2024
  release, read online through VitalSource. Each page cites it by section
  and printed page, so the citation works in any copy; the link opens the
  online reader for those with access.
- **The design project** is briefed in L1. Nothing is due for it in Week 1;
  every deliverable is on the [project page](../../project/index.md).

<!-- shigley-links -->
[S1-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/50[data-uuid-46eae53edf9c4be2a342176ba1495bab]!/4
[S1-10]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/52[data-uuid-aefbedd7724d4af6bf21436d467f1ff3]!/4/2[data-uuid-8f645dc9468743e5af2cb08a379aaacd]/8[data-uuid-b60b8505961042ca8ec652bd0a293f75]/12[data-uuid-cd489263ec754c2a8b22331137d2868e]/2[data-uuid-700b40426034497dbfdb32ce00568d81]
[S1-11]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4
[X1-1]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/54[data-uuid-7bfd6d67c3f44fa0b061110350638fc4]!/4/2[data-uuid-0dabd0efadce4989ae1352cea7ce5059]/36[data-uuid-64e587e5880644ccb2d6660b4ba10d27]/2[data-uuid-e1027eef59454ef8a4a92bcdb1fc0a29]/1:9[e%201%2C%E2%80%931]
[S3-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
[S3-7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4
[S3-9]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
