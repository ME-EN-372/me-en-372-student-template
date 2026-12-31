# Preparation Check-Ins: 5-Point Policy (DRAFT v0.2)

> **Applies to:** the 15 weekly pre-class check-ins ("Week N Lecture (do
> before \<Day\> class): \<topic\>"), delivered as Canvas **New Quizzes** in
> the **Preparation** assignment group with a **drop-2-lowest** rule.
> **Due:** 12:00 noon America/Denver on the day of the week's first
> lecture, as class starts (Mondays for most weeks; adjusted for the
> Week 1/2 starts).
> **Points:** 5 each; 15 × 5 with 2 dropped = 65 counted points.
> **Character:** flipped-classroom preparation (Just-in-Time Teaching),
> graded on completion, not on getting the questions right the first time.
> **Authority:** this file is the complete policy; there is no per-week rubric
> counterpart. Quiz content, ids and settings are managed by the Canvas sync
> (`canvas-weekly/canvas-sync-config.json`, ids in
> `canvas-weekly/canvas-ids.json`).

## 1. What each check-in contains

| Component | Format | Pts |
|---|---|---:|
| Ten concept questions | Auto-graded (multiple choice, true/false, numeric entry; choices shuffled) on this week's slide decks | 0.5 each, 5 total |
| "Your question for class" | Essay item, **0 points, and required** (§3) | 0 |
| **Total** | | **5** |

Week 1 carries a second 0-point essay item ("The tutorial that caught your
eye"). Everything else in this file applies to it in the same way.

The concept questions are deliberately easy for anyone who watched the decks.
They verify contact with the material, not mastery. The essay box is the
payload (see §3).

## 2. How completion grading actually works here

**Unlimited attempts, highest score kept, correct answers shown after each
attempt.** That is the completion mechanism, and it is the whole of it: a
student who gets four questions wrong on the first pass sees which ones,
goes back to the deck, retakes, and reaches 5 out of 5 before the deadline.
Nobody needs a TA to award the difference, because the student can earn it.

These are settings, not intentions, so here is where they live and what they
say (`canvas-sync-config.json`, `new_quiz.quiz_settings`, read-back verified
against Canvas on all 15 quizzes):

| Setting | Value |
|---|---|
| `multiple_attempts_enabled` | `true` |
| `attempt_limit` | `false` (no cap) |
| `score_to_keep` | `highest` |
| `display_item_correct_answer` | `true` |

If any of those four ever changes, this section becomes false and has to be
rewritten with it. A single-attempt configuration would turn a completion
assignment into a correctness assignment overnight.

**What the score means.** 5 of 5 is the expected outcome for everyone who
prepares, and it is not a claim that the student answered correctly on the
first try. A score below 5 means the student stopped before finishing, not
that they are behind.

## 3. The essay item is required, and it can cost a point

The essay box carries 0 points, so Canvas cannot enforce it. The weekly sweep
does, and it moves the score **down** as well as leaving it alone:

- **Blank or non-substantive essay: cap the check-in at 4 of 5**, whatever the
  auto-graded total says. A submission that answered ten multiple-choice
  questions and skipped the one item a human reads has not done the assignment.
- **Substantive essay: leave the auto-graded score alone.** There is no bump,
  up or down. The retake in §2 is the student's route to 5.
- **No submission by the deadline: 0**, and the drop rule in §4 absorbs it.

This is the same pass the TA is making anyway. New Quiz essay responses are
read in SpeedGrader (they are not retrievable through the public REST API, a
known trade-off recorded in `canvas-weekly/canvas-weekly-context.md`), and
reading them is the point of the item, so marking the blanks costs no extra
sweep.

**What counts as substantive.** Not grammar, and not length. A response
qualifies if a TA reading it learns something about where the class is:

| Response | Counts? | Why |
|---|---|---|
| "I don't follow why we use yield strength for ductile parts and ultimate for brittle ones." | Yes | A named confusion, which is exactly what the item is for |
| "bearing fatigue" | Yes | Not a sentence, but it names the topic to spend time on |
| "Nothing this week, the reading made sense." | Yes | An explicit statement that nothing is unclear is useful information |
| "Can we do another example like the one in L7?" | Yes | A request tied to the material |
| (blank) | No | Nothing to read |
| The prompt text pasted back | No | Nothing to read |
| "asdfgh" | No | Nothing to read |

Do not agonize over borderline cases. The drop rule exists so that a debatable
4 in one week cannot matter to a student who is otherwise participating.

## 4. Drop-2-lowest

The Preparation assignment group drops each student's **two lowest check-in
scores** automatically (Canvas `drop_lowest: 2`). This is the built-in absorber
for sick weeks, travel, and one-off misses, which is why the late policy below
can stay strict. Do not hand out individual exemptions for routine misses; the
drop rule already is the exemption.

## 5. Late work, and why it differs from homework and labs

**No late check-ins.** A check-in submitted after the deadline cannot do its
job: it exists to shape a lecture that has, by then, already been planned or
held. Missed check-ins score 0 and fall to the drop rule.

This is the one place where the course-wide ladder in
[`homework-grading-rubric.md`](homework-grading-rubric.md) §5 does not apply,
and the difference has to be built rather than announced:

- Canvas's **Late Policy is a course-level object**. Left alone, it would give
  a check-in submitted three days late 30% of 5 points, for an artifact with
  no remaining purpose.
- So the check-in quizzes **do** carry a `lock_at` at the deadline, which is
  the exact opposite of the homework rule (homework must never set `lock_at`,
  because the ladder there exists to accept the late submission). A lock stops
  the submission before the late policy can price it.
- **To verify before launch:** confirm `lock_at` is set on all 15 check-in
  quizzes once the course-level Late Policy is turned on. Until it is turned
  on, nothing is broken; the two changes just have to land together.

**Before the deadline**, students may retake as often as they like (§2), and
the highest attempt is kept.

**Extended absences** (multi-week illness, university-excused travel beyond
what drop-2 absorbs) go to the instructor of record for manual excusal (`EX`
in the gradebook). That is the only case that bypasses the
drop-rule-instead-of-extensions design.

