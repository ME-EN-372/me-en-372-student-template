# In-Class Structured Problem-Solving Case Study

**Course:** ME EN 372, Machine Design  
**Activity:** 8.2 · Builds: the structured problem-solving method · Shigley [Ch. 1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/32[data-uuid-c7add5e4cc504d288381dabb8d5baa65]!/4) (design process); case content draws on Ch. 3, 6, 7  
**Duration:** 60 min (the three timed blocks below total 50 min; the case handout, the worksheet swap for peer review, and transitions need the other 10, which the earlier 50 min figure budgeted at zero)  
**Group size:** teams of 3-4

## Background: why a structured method

Real machine-design failures are almost never hard because the
equations are hard. They are hard because the *problem statement* is a
mess: the data arrive in mixed units, the maintenance log is wrong
about the loading, a key dimension is missing, and half the numbers
you are handed do not matter. The **BYU ME structured
problem-solving technique** exists for exactly this situation:

1. **Define the problem**, one sentence, answerable, specific.
2. **Identify knowns and unknowns**, the **Given / Find** stage;
   convert everything to one unit system *before* any physics.
3. **Develop a solution plan**, with **Assumptions** written down and
   justified before you commit to a path.
4. **Execute the calculations**, the **Solution**, with units carried
   through every line.
5. **Verify and check**, the **Verify** stage: units, magnitudes,
   limiting cases, independent cross-checks.

Today's case study is a realistic industrial shaft failure seeded with
**intentional traps**: a unit landmine, a missing dimension, an
incomplete loading claim, and distractor data, that punish
plug-and-chug and reward the structured method.


## Watch first

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/VnvGwFegbC8" title="The Disaster That Changed Engineering: The Hyatt Regency Collapse" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[The Disaster That Changed Engineering: The Hyatt Regency Collapse](https://www.youtube.com/watch?v=VnvGwFegbC8). Tom Scott.* A single sketched change doubled a connection load and killed 114 people. Every step of the problem-solving format you are learning, state the load path, draw the free body, check the number, is a step that would have caught it.

### More on this

- [Ego in Engineering: The Quebec Bridge Collapse](https://www.youtube.com/watch?v=e4DTMe0huXM). Brick Immortar: what happens when an unchecked assumption is defended.
- [The Engine Explosion That Changed Aviation Forever (UA 232)](https://www.youtube.com/watch?v=Lw4uhb8dFs4). Mayday: fatigue crack from an inclusion, the L20 flagship case.
- [Richard Feynman talks about the O ring](https://www.youtube.com/watch?v=8qAi_9quzUY). Amalek61: thirty seconds on showing rather than telling.


## What you will build / measure

Your team will work a complete failure investigation, a conveyor
head shaft that broke at a shoulder after eight months in service, 
from problem definition through a defended factor-of-safety estimate,
on one structured worksheet. You will then peer-review another team's
worksheet against a rubric. The learning goal: internalize the
five-stage method well enough that it survives contact with missing
information, unit errors, and a misleading eyewitness claim, because
every exam problem and every real design review is easier when the
method is automatic.

**What the factor of safety you compute will and will not settle.** It is
a nominal, steady-state, infinite-life check on one section under the
loads the plant wrote down. It does not predict the eight-month life, and
the packet does not contain what a life prediction needs: how long a jam
lasts, how the tension actually varies through one, the start and stop
transients, and a damage rule to combine them. It also leaves out
everything the case is not about, including the bearings, the key and
keyway, the pulley fit, corrosion in a gravel plant, and misalignment.
Getting *n* > 1 out of the nominal numbers is the beginning of the
argument in this case, not the end of it: the shaft did fail, twice, so a
nominal check that says it should not have is telling you which
assumption to go back and question.

If a real failed shaft is passed around, hold it by the base: a fatigue
fracture surface on steel can be burr-sharp.

## Steps in this guide

1. [.](01-instructor-prep.md){step}
2. [.](02-define-and-plan.md){step}
3. [.](03-execute-the-plan.md){step}
4. [.](04-verify-and-peer-review.md){step}
