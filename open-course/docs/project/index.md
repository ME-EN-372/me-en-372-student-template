# The teardown project

Welcome to the project. Your team buys a used product with several machine
elements in it, takes it apart, and picks one component that carries load. You
analyze that component by hand, model the same component with finite element
analysis (FEA), and explain why the two answers differ.

This page is the whole brief. The points are in the [project rubric](rubric.md),
the project's share of the grade is in the
[syllabus](../course/syllabus.md#assessment), and each due day is on its week's
page. Teams have four or five students from one lab section; one member hands
in each team deliverable for the whole team, where your instructor says (in
Fall 2026, on Canvas). The oral defense is individual.

## The product

A **machine element** is a standard part that carries or transmits load: a
shaft, gear, bearing, spring, threaded fastener, power screw, clutch, brake,
belt or chain, each with its own Shigley chapter from
[Chapter 7, p. 385][C7] on. The product must meet all four criteria:

1. It contains at least **three distinct machine elements** from three
   different families. Four screws are one family.
2. It **comes apart with hand tools**. A welded, riveted or sealed housing does
   not.
3. It costs **\$15 or less before tax**.
4. It has a **load path you can trace**: where a force enters, which parts
   carry it, and where it leaves. In a hand mixer the food resists the beaters,
   the beaters twist their shafts, the shafts load the gears, and the housing
   carries the reaction to your hand. Nothing in a digital clock carries more
   than its own weight, so it does not qualify.

![A spur pinion and a deep-groove ball bearing pressed onto the motor shaft of a cordless drill](figures/teardown-example-elements-labeled.png){ width="320" }

*A spur pinion (a gear) and a ball bearing on a cordless drill's motor shaft.*
<span style="color:#808080">Photo: [Daniel Garcia](https://commons.wikimedia.org/wiki/File:Gear_from_cordless_drill_%2849325577397%29.jpg),
[CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/); labels by
[make_project_figures.py](figures/make_project_figures.py).</span>

At BYU, Deseret Industries in Provo is the default store, and any source within
the price works. The department card pays, so a seller who cannot take a card
has to be giving the product away. If the product turns out to be sealed,
stripped or hazardous, tell a teaching assistant: a documented replacement
within a week of the teardown costs nothing.

## Safety and disposal

Before the first fastener comes out:

- **De-energize the product for good.** Unplug it, remove any battery pack, and
  store the pack away from the bench, kept by another member.
- **Never open a battery pack.** A punctured lithium cell burns, and an ordinary
  extinguisher does not put it out. Report a swollen, hot or leaking pack to a
  teaching assistant.
- **Treat the capacitors in a mains-powered product as charged.**
- **Find preloaded springs before you free them**, and release them in a
  controlled direction.
- **Wear eye protection** throughout. Retaining rings and brittle plastic fly.

After teardown the product is never powered again, never reassembled into a
working tool, and never donated or given away. At the end of the semester it
goes to electronic-waste recycling. At BYU, the Project Support Center
(Engineering Building room 107) has benches and tools.

Photograph each subsystem before you open it, and keep every part, with the
fasteners bagged by subsystem.

## Where every number comes from

Every number in every deliverable carries one of three tiers:

| Tier | Examples | Written beside it |
|---|---|---|
| Measured | a caliper dimension, a tooth count, a mass, a force measured in lab | the instrument |
| Sourced | a Shigley table, a datasheet, a nameplate | the source, and the evidence that identifies the material (a magnet, a stamped code) |
| Assumed | a hand force, a friction coefficient | a range, and a sensitivity check of what the range does to the result |


## The deliverables

| Deliverable | What it must contain |
|---|---|
| [P1, product selection](p1-product-selection.md) | The criteria sheet, a one-page case for the product, the component you expect to analyze with a first-guess load path, and a fallback |
| [P2, teardown package](p2-teardown.md) | An inventory naming and measuring every machine element, the teardown video, a load-path free-body diagram per operating state, captioned photographs, and the safety record |
| [P3, analysis plan](p3-analysis.md) | Three load cases, the idealized component, two or more failure modes with their criteria, hand calculations at the critical section, factors of safety, a sensitivity check, a preliminary FEA model, and an agreement tolerance set before any comparison |
| [P4a, showcase video](p4-report-and-video.md#p4a-the-showcase-video) | Three to five minutes on the product, the teardown and the analysis result |
| [P4, final analysis package](p4-report-and-video.md#p4-the-final-analysis-package) | The final FEA model and its mesh convergence study, the comparison with the hand value against the P3 tolerance and a diagnosis of the difference, the engineering decision, a meeting with a professional, the AI Use Statement, and contribution statements |
| [Oral defense](oral-defense-rubric.md) | Each student, alone, explains and defends the team's analysis to two examiners |

## How the deliverables connect

The P3 component sits on a load path drawn in P2, so a service load passes
through it: a bracket, lever, shaft, pin or housing rib, not a cover. P4
converges and compares the quantity of interest named in P3, against the
tolerance P3 set. Every number keeps its tier through to the oral defense.

Model nothing the course does not cover: no battery cells, motor windings,
gear-tooth contact or unidentified filled plastics. P3 uses only methods taught
before it is due, so a slender part in compression is flagged for buckling in
P3 and checked in P4.

Five Thursday labs move the project forward, each graded with the labs:

- [Lab 4](../weeks/week-04/lab-4.md): teams show each other their opened
  products; what visitors catch goes into P2.
- [Lab 7](../weeks/week-07/lab-7.md): choose the component and its operating
  state, and start its geometry.
- [Lab 9](../weeks/week-09/lab-9.md): idealize the component and work a first
  hand calculation, the scope P3 analyzes.
- [Lab 10](../weeks/week-10/lab-10.md): build the preliminary model P3 hands in.
- [Lab 14](../weeks/week-14/lab-14.md), in Week 15: screen the P4a videos and
  finish the P4 comparison.

Showcase part 1 ([Week 13](../weeks/week-13/index.md)) is a live two-minute
talk per team.

## AI use

AI tools are allowed on P1 to P4 under the course
[AI-use policy](../course/ai-use-policy.md). P4's appendix is the project's one
[AI Use Statement](../course/ai-use-policy.md#the-ai-use-statement-design-project),
covering P1 to P4. The oral defense is closed to AI.

<!-- shigley-links -->
[C7]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4
