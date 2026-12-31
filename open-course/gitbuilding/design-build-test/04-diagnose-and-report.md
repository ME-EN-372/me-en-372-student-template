# Diagnose, debrief, and report

The last 20 minutes of Session 2 (and the take-home technical report) close
the loop: how far off were the models, and **why**, ranked, with physical
evidence.

## Percent errors and ranked diagnosis (30-40 min)

1. Compute the errors:

| Comparison | % error = \|pred − meas\| / meas × 100 % |
|---|---:|
| Hand prediction *P*<sub>fail,hand</sub> vs. measured | |
| FEA *P*<sub>fail,FEA</sub> vs. measured | |
| Team's C-4 predictions, mean vs. measured | |
| Team's C-4 predictions, spread (max − min) | |

2. Write your **ranked discrepancy explanation**: order the candidate
   causes, material batch variability, workmanship/joints, boundary
   condition at the clamp, model idealization, failure-criterion choice, 
   from most to least likely, and justify the top pick with physical
   evidence from the bagged specimen (fracture surface, peeled glue line,
   bowed strut). A ranking is required; "all of the above" scores zero.

3. Answer the analysis questions:
   - **A-1 (Reconciliation).** Did the structure fail where and how C-1
     predicted? If the mode differed (a joint peeled before the member
     broke), which part of the model was wrong, the stress analysis or the
     strength model?
   - **A-2.** Which was closer, hand calc or FEA? Given your C-3
     boundary-condition note, is that ordering what you should have expected?
   - **A-3.** Within your team, the committed C-4 predictions probably
     disagreed. Report the spread and say what the member closest to the
     measured value weighed differently. Then the harder half: with three or
     four predictions, was that member *right* or *lucky*? What would you need
     to see to tell the difference?
   - **A-4.** You got **one** test. Name **two** of the four error sources
     listed on the test-day page that your single test cannot tell apart, and
     say which pair you think dominates your own result.

     Then design an experiment that would separate them. Say what you would
     build, what you would hold fixed, and what you would vary. There is no
     single right number of extra specimens: how many you need depends on how
     big a difference you want to detect and how much the specimens scatter,
     so state the logic ("*n* nominally identical specimens to estimate build
     and material scatter, then *n* more with only the model variable changed")
     rather than a bare count. If you want to put a number on it, say what you
     assumed about the scatter to get there.
   - **A-5.** Was the class-wide leaderboard bias high or low? Propose one
     physical explanation (joint efficiency, balsa scatter, clamp
     compliance, …) and one way next year's class could test it.

## Reveal and awards (40-48 min)

The leaderboard is re-sorted by |prediction error|, computed from each team's
**mean** C-4 value, and the most instructive failures get slow-motion replays.
Three separate awards keep mid-table teams engaged: **(a) best prediction,
(b) best strength-to-weight, (c) best failure diagnosis.** Awards are
recognition-only, the graded work is the analysis, so weaker builders are not
grade-penalized.

## Exit question (48-50 min, individual, no discussion)

> *Your bracket failed at 40 % above your prediction. In two sentences: why
> is this NOT simply good news, and which single checkpoint (C-1 / C-2 /
> C-3) would you redo first to find the modeling error?*

## Deliverables and grading

**Per team:** worksheet with data tables, ranked discrepancy explanation,
A-1 to A-5, checkpoints C-2 and C-3, and the bagged broken specimen. A
short technical report documenting the full structured problem-solving
analysis (hand calculations, FEA verification, test results, diagnosis) is
due as homework at the instructor's option.
**Per student:** C-1, committed C-4, and the exit question.
**Due:** end of Session 2 (report per instructor schedule).

| Item | Pts |
|---|---:|
| C-1 individual FBD / load path / failure mode | 10 |
| C-2 team hand analysis (criterion justified) | 10 |
| C-3 FEA mesh + boundary-condition check | 10 |
| C-4 sealed individual prediction submitted on time | 5 |
| Ranked discrepancy explanation with physical evidence | 10 |
| Exit question (individual) | 5 |
| **Total** | **50** |

## What this shows

The percent-error table and ranked diagnosis are the industrial artifact
this activity imitates: test-correlation reports, flight-load
certification, destructive lot testing, everywhere hardware is built, a
model's worth is measured by its error against test, and a failure **above**
prediction is as much a modeling failure as one **below** it.

Be careful how you read a high failure load, though. In a design where mass
is being minimized against a predicted load, failing well above prediction
does mean material was spent that the model did not know about. In *this*
competition every team gets the same fixed stock and an envelope, so a
structure that fails high may simply have had material it was never able to
remove. What a high failure load reliably tells you is that **the model was
wrong**, which is the point; whether it also tells you the design was heavy
depends on whether the design was ever sized from that model.

This accountability loop, predict, test, reconcile, is the
independent-learning habit the course wants you to carry into practice.
