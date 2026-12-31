# Design-Build-Test Mini Competition: Predict, Build, Break, Explain

**Course:** ME EN 372, Machine Design  
**Activity:** DBT-01 (Activity 9.1) · Builds: real-product analysis and writeup, drawing on free-body work, failure prediction, defensible FEA, and the structured method · Shigley [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4) to [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), [§5-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/212[data-uuid-c997405c33cf4b8b92b26e4966fe604e]!/4) to [§5-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/220[data-uuid-9d503cb763314b82989f68b3fc9b0e5c]!/4), [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (if struts are used)  
**Duration:** 2 × 50 min class sessions (Session 1: design + predictions; Session 2: test day) plus at-home fabrication  
**Group size:** teams of 3-4

## Background: knowing when things break

Every team designs, analyzes, builds, and tests a small cantilever bracket
built from the **same standardized kit**, identical balsa batch, identical
glue, identical attachment pattern, identical load point, inside a fixed
design envelope. Standardization is deliberate: when every structure attaches
and loads the same way, differences in measured strength trace to *design
choices* rather than to who bought stiffer balsa, and the class leaderboard
becomes an honest comparison.

The competition metric is **prediction quality first, strength-to-weight
second**. The top award goes to the team whose sealed failure-load prediction
lands closest to the measured value (with a defensible failure-mode call),
not to the strongest bracket. A structure that fails at 3× your prediction is
a *worse* engineering outcome than one that fails within 10 % of it, machine
design is the business of knowing, **in advance**, when things break. Each
team documents its analysis with the structured problem-solving technique:
hand calculations, FEA verification, and physical test results.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/wRYKWWHoW0U" title="Making and Testing a Spaghetti Bridge!" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Making and Testing a Spaghetti Bridge!](https://www.youtube.com/watch?v=wRYKWWHoW0U). StructurePlanet.* A complete predict, build, test, explain cycle in seven minutes, including the part most teams skip: saying out loud what you expect to fail before you load it.

### More on this

- [CIVL 260 Bridge Failures 2009](https://www.youtube.com/watch?v=EYGm4vKOvRE). Spiragon: failure modes to design against.
- [Understanding the Finite Element Method](https://www.youtube.com/watch?v=GHjopp47vvQ). The Efficient Engineer: if you model before you build.


## Relationship to the semester-long competition (Cross-Cutting Activity 2)

This two-session mini competition is the compact sibling of **Cross-Cutting
Activity 2: Design-Build-Test Competition**. A semester-long team project
touching almost every skill in the course, in which students design a
load-bearing structure (balsa truss bridge or 3D-printed bracket), predict
its strength with hand calculations **and** FEA, fabricate it with BYU
Prototyping Lab resources, and test it to failure in a class competition,
with the full analysis documentation serving in place of a traditional exam.
The semester version stages four individually completed checkpoints across
the semester, seals a numerical prediction before test day, runs a 50-minute
test-day order for ~15 teams, and grades **prediction quality and diagnosis
above maximum load**. The individual checkpoints mean it *supplements*
rather than replaces individual assessment of the course outcomes. The
printable semester handout is
the competition lab sheet (instructor copy);
this guide's checkpoint structure (C-1 to C-4), test-day flow, and
discrepancy diagnosis are the same skills at mini scale, so running this
activity first is a low-cost rehearsal for the semester project.

## What you will build / measure

You will design and fabricate a balsa cantilever bracket inside a fixed
envelope, predict its stiffness and failure load by hand
(*P*<sub>fail,hand</sub>) and by FEA (*P*<sub>fail,FEA</sub>), seal an
individual prediction, then load the bracket to failure at a class loading
station and measure *P*<sub>fail,meas</sub>. The learning goal is the full
accountability loop: **predict → build → test → explain the discrepancy**, 
computing the percent error of both models and producing a *ranked*
explanation of why they missed.

> **Scoring quantities:**
> - **Strength-to-weight** = *P*<sub>fail,meas</sub> / *m*, where *m* is the specimen mass (N/g)
> - **Prediction error** = |*P*<sub>fail,pred</sub> − *P*<sub>fail,meas</sub>| / *P*<sub>fail,meas</sub> × 100 %
> - **Which prediction counts:** the team's prediction error is computed from the **mean** of its members' committed C-4 values, not from whichever member happened to land closest. Scoring the best individual would reward a team for spreading its guesses, and a team of four would get more chances to land close than a team of three. The team's C-4 **spread** is reported alongside, because a team that agreed with itself and was right has done something a team that covered the range has not.
> - Awards: (a) best prediction, (b) best strength-to-weight, (c) best failure diagnosis. Separate categories, and recognition-only; the graded work is the analysis.

Brackets are loaded to collapse on purpose, so the polycarbonate shield
stays between the specimen and the spectators, only the station TA loads
the frame, and a hot-glue joint gets a minute to cool before you touch it, because fresh
glue burns.

## Test logistics

Loading stops at 40 lb, and the number comes from the **loading frame**,
which is rated 50 lb, not from the scale: the luggage scale in the bill of
materials reads to 110 lb, so it will happily display a number the frame
should never have been asked to carry. 40 lb is also about as much ballast
as one person can lower under control. A bracket that has not failed by
40 lb has passed: record it as a runout rather than chasing failure with
more water.

## Steps in this guide

1. [.](01-design-session.md){step}
2. [.](02-analyze-and-build.md){step}
3. [.](03-test-day.md){step}
4. [.](04-diagnose-and-report.md){step}
