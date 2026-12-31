# Product Teardown & Reverse Engineering Analysis

[safety glasses]:Parts.yaml#SafetyGlasses

**Course:** ME EN 372, Machine Design  
**Activity:** 8.1 (folds in Cross-Cutting Activity 1) · Builds: the structured problem-solving method across free bodies, stresses, failure theories, joints, and writeup · Shigley [Ch. 1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/32[data-uuid-c7add5e4cc504d288381dabb8d5baa65]!/4) (design methodology) + Ch. 3-8 as encountered  
**Duration:** 75 min (full class period) or split across two 50-min sessions  
**Group size:** teams of 4-5

## Background: why engineers take things apart

Reverse engineering is how practicing engineers learn from designs that
already work (or already failed). A teardown turns an everyday product, 
a hand drill, a bicycle brake caliper, an office stapler, a Quick-Grip
clamp, into a catalog of machine-design decisions: where the loads
enter, which components carry the highest stress, which failure mode
each part was sized against, and why every bolted joint is where it is.
Teardown exercises have been run in machine-design courses since the
mid-1990s with "overwhelmingly positive student response in all
aspects" (Aglan, 1996), and reverse-engineering analyses of Quick-Grip
clamps alone have been shown to exercise bending, torsion, buckling,
combined loading, stress transformation, and failure theories
(Wood et al., 2003).

The other half of this activity is *how* you analyze: every finding is
reported in the **BYU ME structured problem-solving format**, 
**Given / Find / Assumptions / Solution / Verify**: so the teardown
doubles as practice for the discipline you will use on every exam and
every design report in this course.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/jiejNAUwcQ8" title="LCD Monitor Teardown" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[LCD Monitor Teardown](https://www.youtube.com/watch?v=jiejNAUwcQ8). engineerguy.* The standard to aim at: Bill Hammack takes a product apart and explains why each part is shaped the way it is. Your teardown report should read like this, function first, then geometry, then material.

### More on this

- [Hard drive teardown](https://www.youtube.com/watch?v=Wiy_eHdj8kg). engineerguy: precision mechanisms, same narration discipline.
- [Most Mechanical Engineers Use the Wrong Fasteners](https://www.youtube.com/watch?v=siHvFd1LlAo). Engineering Gone Wild: naming the fasteners you will find inside.


## What you will build / measure

Your team will disassemble one consumer product, photograph and catalog
every stage, then produce a structured engineering analysis of its two
most interesting components: free-body diagrams, loading
classification, the stress-critical cross-section, the governing
failure mode, and an assessment of one bolted or threaded joint. You
will present the analysis on a poster or whiteboard in the structured
Given / Find / Assumptions / Solution / Verify format. The learning
goal: practice applying the structured problem-solving technique to a
real, messy artifact, where nobody hands you the givens.

A used product arrives with its energy already stored (charged cells,
compressed springs, capacitors that hold voltage after the cord is out), so
the battery comes out before any other fastener, the rest is de-energized
the way the project brief shows, and glasses go on when prying
spring-loaded covers.

## Running this as the semester's cross-cutting teardown lab

This activity is also **Cross-Cutting Activity 1** in the course
activity portfolio: one teardown, six learning outcomes. If you are the
instructor, you can run it as a single 75-min structured-method exercise (this
guide's default), or use it as an integrating anchor that different
class sessions return to across the semester, the same products,
re-analyzed as each LO arrives:

| Product | Emphasized LOs when re-visited |
|---|---|
| Hand drill | Gears and bearings (load paths), fastener patterns, housing stress |
| Bicycle brake caliper | Lever mechanics and FBDs, pivot-pin stresses, pad friction |
| C-clamp / Vise-Grip | Linkage analysis, contact stress, power-screw mechanics, frame bending + column ideas |
| Office stapler | Spring design, fatigue, impact loading, failure theories |

Every visit uses the same structured worksheet, so the structured method (structured
problem solving) and real-world application are exercised each
time. Assign each team a *different* product and the class presentation
round covers the whole table above. Budget: \$100, \$200 one-time
(products + tools, reusable), ~\$25/semester replacement.

## Steps in this guide

1. [.](01-warm-up.md){step}
2. [.](02-stations-and-safety-briefing.md){step}
3. [.](03-disassembly-and-documentation.md){step}
4. [.](04-structured-analysis.md){step}
5. [.](05-present-and-debrief.md){step}
