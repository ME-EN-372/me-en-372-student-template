[structured worksheet]:Parts.yaml#StructuredWorksheet

# Stage 5: Verify, peer review & debrief (20 min)

## Verify & check (teams, 10 min)

Run all six checks on your own
[structured worksheet]{Qty: 1, Cat: part}, initialing each:

| Check | How | ✓ |
|---|---|---|
| **Units** | Re-run the audit color down the substitution column; confirm the boxed *n* is dimensionless | |
| **Magnitude** | Is *n* in the ~0.5-5 band you predicted in Find? Are stresses a sensible fraction of *S*<sub>y</sub>? | |
| **Cross-check** | Does belt-tension torque agree with motor-power torque (it should, within a few %)? | |
| **Limiting cases** | Mentally double *M*: does *n* respond the way the Goodman line says? Set *K*<sub>f</sub> = 1: how much of your risk lives in the fillet? | |
| **Static check at the jam** | Before treating this as pure high-cycle fatigue, check the section against yielding during a jam. Scale the nominal stresses by the ~3× tension spike, form the local von Mises stress with the elastic *K*<sub>t</sub> and *K*<sub>ts</sub> from your trial radii (first-cycle yield is a static question, so use the full elastic factors rather than *K*<sub>f</sub>), and compare with *S*<sub>y</sub> = 530 MPa. If the shoulder yields locally at a jam, the elastic stresses every other row on this sheet is built on stop applying. | |
| **Reality** | Your *n* likely says "should not fail" under nominal loads, **yet it failed twice.** Which datum did you defer to this stage, and what does it change? Which assumption breaks? Note what you still cannot compute: the jam log gives a frequency but no duration and no load history, so it does not give you a cycle count or a Miner's-rule damage sum. Saying "I would need jam duration data to predict a life" is the correct answer here, not a failure to finish. | |

That last row is the heart of the case. Re-read the maintenance log
with fresh eyes, revisit your fillet-radius assumption against the
photo note, and write a 2-3 sentence **reconciliation**: what
combination of factors turns an *n* ≈ 2 shaft into an 8-month shaft, 
and what *one design change* would your team defend to the plant
manager?

## Peer review (10 min)

Swap complete worksheets with a neighboring team. Score theirs 1-3 per
row, with one written comment each on the best and weakest stage:

| Rubric item | 1 = weak · 2 = solid · 3 = excellent | Score |
|---|---|---|
| **Define** | Names component, location, failure mode, and the decision it supports | |
| **Given/Find** | One unit system throughout; distractor data explicitly parked; Find is specific quantities | |
| **Assumptions** | ≥ 4, each justified; the missing fillet radius and the memo's torsion-only claim both addressed | |
| **Solution** | FBD includes bending; symbols before numbers; units in every substitution; sanity notes present | |
| **Verify** | All six checks initialed; reconciliation actually explains the failures (not "steel was bad") | |
| **Trap count** | How many of the planted traps did they document catching? | /5 |

Hand the scored sheet back and take three minutes to compare: where a
reviewer marked you down, do you agree? (Disagreements go to the
debrief, they are usually the best material.)

## Instructor debrief (folded into the last minutes)

- Reveal the five planted traps (Step 1 answer key) and poll the
  catches: *"Who caught 1.378 in? Who caught it before Execute?"*
- Contrast strongest and weakest **Define** sentences read aloud
  (anonymously), the class hears the difference immediately.
- Land the engineering conclusion: nominal analysis said *safe*;
  sharp fillet + twice-weekly jam spikes said *8 months*. A fillet
  radius costs nothing at design time, this is Shigley [Ch. 6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/234[data-uuid-679da4c52d0b4c5fbdbbf607afe27e8d]!/4)-7 as a
  purchasing decision.

## Deliverables

- **Per team:** completed structured worksheet (all five stages +
  reconciliation) and the peer-review sheet you authored.
- **Due:** end of class.

**What this shows:** Verify is where the *answer* lives in this case, 
because the honest
nominal calculation contradicts the observed failures and only a
disciplined re-audit of the Given and Assumptions resolves it. That
skill, trusting the method over the memo, and the data over the first
answer, is the structured method itself, and it transfers to every design review you will ever
sit in.
