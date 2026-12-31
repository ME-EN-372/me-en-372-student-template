# Week 5 Lecture


## Week 5, Mon Sep 28 to Fri Oct 2

| When | What | Links |
|---|---|---|
| Mon Sep 28, 12:00 to 12:50 pm | L11, Deflection by integration and superposition | presentation{target="_blank" rel="noopener"} |
| Wed Sep 30, 12:00 to 12:50 pm | L12, Superposition continued; worked deflection examples | presentation{target="_blank" rel="noopener"} |
| Thu Oct 1, 2:00 or 3:00 pm, your section's slot | Lab 5, Mesh-Convergence Study | [tutorial page](../../../lab-05-mesh-convergence/), writeup submission |
| Fri Oct 2, 12:00 to 12:50 pm | L13, Exam 1 review | presentation{target="_blank" rel="noopener"} |

**Deadlines:** pre-class check-in Mon Sep 28 at 12:00 noon (required); HW 4 Fri Oct 2 at 5:00 pm (required).


Work through the three interactive presentations below, then submit the check-in quiz. Both are required. Each presentation opens in a new tab: step through it with the right arrow key, and pause on each question before revealing its answer. The hands-on tutorials linked with the demos are optional.

**Exam 1, in class: Thu Oct 8, in your regular lab slot in EB 221** (section 001 from 2:00 to 2:50 pm, section 002 from 3:00 to 3:50 pm). A written, closed-book, closed-AI, proctored exam: 50 minutes, 70 of Exam 1's 100 points. Scope: free-body diagrams, loads and reactions, shear-moment diagrams, Mohr's circle for plane stress ([§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102), and deflection by integration, superposition and [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]), p. 1047. You may bring a non-CAS calculator and one student-prepared single-sided 8.5 by 11 inch reference sheet; the Exam 1 formula sheet, Table A-9 and the material properties are handed out with the exam. Start building your reference sheet now. The Exam 1 take-home, the three problems you do not circle in class (30 points), is open from Thu Oct 8 at 4:00 pm to Sat Oct 10 at 7:00 pm Mountain Time; the only AI allowed on it is Claude through `@claude` comments in your own course repository.

## Pre-class check-in (5 points)

Work through the presentations below, then answer this quiz by **Monday, Sep 28 at 12:00 noon**: ten concept questions from the presentations, plus an ungraded box for the question you want addressed in class. Unlimited attempts before the deadline, highest score kept. The feedback on the concept questions links the Shigley section each came from (the Exam 1 scope question points to the exam page instead). Your two lowest check-in scores are dropped.

## L11: Mon Sep 28: Deflection by integration and superposition

Beam deflection: double integration and superposition (Shigley [Ch. 4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/164[data-uuid-ee61bd98efdd41e19eec3e781557ff76]!/4) opens here: [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182 and [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187). Demo: [pool-noodle deflection shapes](../../../pool-noodle-deflection/). Everyday example: bookshelf sag.

<p style="margin:1em 0 0.4em"><strong>Open the L11 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L11 presentation assignment instead.

**Shigley for this lecture** (each link opens the online reader at that section, which needs your VitalSource access; the section number and page beside it work in any copy):

- [Chapter 4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/164[data-uuid-ee61bd98efdd41e19eec3e781557ff76]!/4), Deflection and stiffness, opens with this lecture.
- [§7-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/288[data-uuid-4b8cc6ed97ee414089cdf1682d891bab]!/4), pp. 403 to 406, Deflection considerations, especially Table 7-2: the gear-shaft limit that motivates the opening case. Chapter 7 comes later; use this section here only to see why stiffness matters.
- [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4), p. 180, Spring rates, and [§4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/168[data-uuid-0f9d708f4a3f42d8852d3a6762e20f19]!/4/2[data-uuid-fb3f960131214b679126d881d15fd9b5]/8[data-uuid-06ab1fd1358e4b6faac03bcae660bccc]/11:62[ing%2C%20co]), p. 181, Tension, compression and torsion: a member's stiffness as a spring rate.
- [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182, Deflection due to bending, with worked [Example 4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]), p. 184: the moment-curvature relation and double integration. [Figure 4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/44[data-uuid-dfbf803c1a984927ba691e9ae01d41c1]/22/2[data-uuid-173e2fc5e1a74247b7dfbd663ad426af]/4/1:12[ppo%2Crte]) (p. 183) is the simply-supported beam with uniform load that illustrates the integral relationships between load, shear, moment, slope and deflection.
- [§4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/172[data-uuid-e7d2f304bc194794b78de135a435ec6a]!/4), p. 186, Beam deflection methods, then [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, Beam deflections by superposition, with worked Examples [4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]) to [4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]), pp. 187 to 189, built on the beam cases tabulated in [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]) (p. 1047) of [Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4). Skip §4-6, singularity functions.

## L12: Wed Sep 30: Superposition continued; worked deflection examples

More superposition, then deflection worked all the way to a design decision (Shigley [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187).

<p style="margin:1em 0 0.4em"><strong>Open the L12 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L12 presentation assignment instead.

**Shigley for this lecture:**

- [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, Beam deflections by superposition, with worked Examples [4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]) to [4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]) (pp. 187 to 189) again and [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]) (p. 1047) in [Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4): superposition carried all the way to a design decision. [Figure 4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/18[data-uuid-30a43377afbd483fbbc4e96f50b0703b]/6[data-uuid-d55d2f7144ce4dbeb34d671770926bc0]/4/2[data-uuid-3bd3837b4533405ea02fdff69e545c20]/4/3:22[ly%20%2Cdis]) (p. 188) is the beam with a uniformly distributed load and an overhang force, solved as the deflections due to the uniform load only, plus the rest.
- [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4), p. 180, Spring rates: reading a stiffness requirement as a spring rate.

## L13: Fri Oct 2: Exam 1 review

Structured review of everything on Exam 1. Bring questions; the in-class Exam 1 follows on Thu Oct 8, in your lab slot.

<p style="margin:1em 0 0.4em"><strong>Open the L13 interactive presentation</strong></p>

It opens in a new tab. If it does not open, use the L13 presentation assignment instead.

**Shigley for this lecture:**

- The sections Exam 1 draws on: [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4), p. 92; [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94; [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102 (Mohr's circle for plane stress); [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112; [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114; [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118; [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126; [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182; [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187. The three-dimensional Mohr's diagram, stress concentration and combined loading ([§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109, and [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136) are held for Exam 2.
- Their worked examples, 3-1 to 3-5, 3-7 to 3-15 and 4-1 to 4-4, are the closest thing the book has to practice problems with answers. The exam allows a prepared reference sheet, so note the equation numbers as you go.
