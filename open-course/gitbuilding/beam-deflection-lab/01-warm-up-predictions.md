# Warm-up predictions (5 min, before touching hardware)

Commit these to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in one team member's course
repository before assembling anything. Predictions are not graded for
correctness, but every team member commits to them before the first
measurement, and they are never revised afterwards.

**P-1.** Write δ = *P L*³ / (48 *E I*) and label every symbol with its units.

**P-2.** For each experiment, predict the *shape* of the plot you will
measure, before you know any numbers:

| Experiment | You will vary… | Predicted plot of δ vs. that variable | Predicted exponent *n* in δ ∝ (variable)ⁿ |
|---|---|---|---|
| 1 | Load *P* (span, beam fixed) | straight line? curve up? curve down? | ______ |
| 2 | Span *L* (load, beam fixed) | ______ | ______ |
| 3 | Section: flat plank → on-edge plank → I-beam | which is stiffest? | ______ (via *I*) |
| 4 | Material: basswood → aluminum → steel (same metal section) | which deflects least? | ______ (via *E*) |

**P-3.** The same basswood plank is 1/4 in thick and 1/2 in wide. Compute
*I* = *b h*³/12 for it lying **flat** (*b* = 0.50 in, *h* = 0.25 in) and
**on edge** (*b* = 0.25 in, *h* = 0.50 in), what is the ratio of the two?
(You should get exactly 4, carry this number into Experiment 3.)

**P-4.** Rank the four knobs, *P*, *L*, *E*, *I*, by how much design
leverage each gives an engineer who needs a stiffer machine part, and defend
your ranking in one sentence. (Hint: which knob appears cubed? Which knobs
can you realistically change by 10× in a real design?)

**P-5.** Real-world example: a bookshelf sags 1/4 in at mid-length under a
row of textbooks. List the four distinct fixes beam theory offers, one per
knob, and mark which one you'd actually try first at home.

> **What this shows:** the four experiments are a controlled-variable design, 
> exactly one symbol in δ = *P L*³/(48 *E I*) changes per experiment. If your
> measured exponents come out ≈ 1 for *P*, ≈ 3 for *L*, and your ratios track
> *I* and *E*, you have experimentally reconstructed the formula, not just
> verified it.
