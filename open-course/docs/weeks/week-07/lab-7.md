# Lab 7: Project studio, choose and model your component

## Purpose

Your team chooses the one component it will analyze for the rest of the
project, and starts that component's geometry from your own measurements. Every
later piece of the project (the idealization at [Lab 9](../week-09/lab-9.md),
the model at [Lab 10](../week-10/lab-10.md), P3 and P4) is about this one
part, so the choice is worth the first ten minutes.

The lab moves [P3, the analysis plan](../../project/p3-analysis.md) forward: it
fixes the component and its operating state, which the brief requires to sit on
a load path drawn in P2 (see
[how the deliverables connect](../../project/index.md#how-the-deliverables-connect)).
The geometry is built in Onshape by the course's AI assistant, which you ask in
an issue in your team repository; every click, including how the assistant
reaches your Onshape document, is in the
[step-by-step tutorial](../../lab-07-project-studio/index.html).

**Before the session (required):** sign in to Onshape once, accept the
invitation to your team repository, and bring your P2 measurements, photographs
and the product's bin.

## What you do, and why

1. **As a team, choose the component and its operating state (idle, normal use,
   or jam and overload) from your P2 free-body diagrams.** This is the decision
   below; the operating state sets the load the part carries.
2. **Measure the dimensions that set its stress with calipers: the smallest
   section, fillet and hole radii, wall thicknesses, and the lever arm of the
   load.** A dimension read off a photograph is an estimate; a caliper reading
   is a measurement.
3. **Ask the assistant, in an issue, to build the part in your team's Onshape
   document from those measurements, with each dimension as a named
   parameter.** Lab 9 idealizes this geometry and Lab 10 meshes it, and named
   parameters let you correct a dimension without starting over. One member can
   model the part by hand alongside as a check.
4. **Iterate at least three times in the same issue, each time holding the model
   against the part and asking for the largest difference to be fixed.** The
   comparison with the real part is the check on the geometry, and each round
   fixes what the last one got wrong.
5. **List what the model still needs that you have not measured, such as a
   fillet the calipers cannot reach.** Each item becomes an assumed value with a
   range in P3.
6. **Take a screenshot of each iteration, and keep the link to the issue where
   you made them.** They are the deliverable.

## The decision you make: which component, in which operating state

Choose one part and one operating state, and be ready to defend them. More than
one part in a product can be a good choice; the points are for the reasons. Use
these criteria:

- **On the load path.** A service load passes through it in the operating state
  you chose: a shaft, lever, bracket, pin or housing rib, not a cover or a
  label plate.
- **A load you can bound.** You can get its magnitude from a measurement, a
  nameplate or a stated hand force (the table in
  [Lab 9](../week-09/lab-9.md#the-decisions-you-make-the-load-and-the-supports)),
  not a guess.
- **Measurable.** Calipers reach the dimensions that set its stress.
- **Analyzable by hand and by the course's finite element tools.** It idealizes
  to a beam, shaft, plate, pin, column or bracket, and it is not a battery cell,
  a motor winding, gear-tooth contact or an unidentified filled plastic.
- **Worth analyzing.** It has combined loading, a stress raiser such as a
  fillet, hole or keyway, or a load that repeats. Shigley
  [§3-13, p. 136][S3-13] covers stress concentration, and
  [Table A-15, p. 1060][TA-15] holds the charts.

If the part you choose is not the most heavily loaded one you found, say why.

## Deliverable (required)

Each student completes the Lab 7 submission on Canvas; teammates may give the
same answers. Nothing is committed to your repository; the issue is the record,
and P4's [AI Use Statement](../../course/ai-use-policy.md#the-ai-use-statement-design-project)
links it.
The day and time it is due are on the [Week 8 page](../week-08/index.md).

| Scoring (7 points) | Points |
|---|---:|
| The component, the product it comes from and the operating state, with one sentence on how it meets the criteria | 3 |
| Screenshots of three iterations of the geometry, and the link to the issue where they were made | 4 |

<!-- shigley-links -->
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
