# Lab reports: format and grading

Six of the finite element labs end in a report: Labs 2, 3, 8, 11, 12 and 13.
This page is the one place the report format is written. Each lab's handout
says what goes in its own report and how its 10 points split; this page says
what every report has in common, how the percent difference is computed, and
how reports are handed in and graded. Labs 1 and 5 end in shorter
deliverables, described in their handouts, and the project labs (4, 7, 9, 10
and 14) feed the [design project](../project/index.md).

## What a report contains

One report per pair, at most three pages, as a PDF. The
[example layout](figures/lab02-report-example-format.pdf) shows the six parts on
a part that is not one of the labs. In this order:

1. **Hand calculations.** Each equation typed with an equation editor, every
   symbol defined, and the numbers substituted with their units.
2. **Table 1.** The hand value, the model's value, where in the model it was
   read, and the percent difference, all with units.
3. **The decision.** Every handout names at least one decision you make about
   the model (where to read a result, how fine the mesh must be, how to apply
   a load or a support). State what you chose, show the evidence the handout asks for, and
   say why it makes the number in Table 1 trustworthy.
4. **Figure 1**, and any other figure the handout asks for: the result plot
   cropped to the part, the legend readable, the quantity and its value marked
   where you read it, and under it the explanation the handout asks for.
5. **Conclusion.** Two or three sentences: what the agreement shows and what it
   does not. A model that matches a hand formula solves the same idealized
   problem correctly; it says nothing yet about the real part's loads,
   material or flaws.
6. **AI use.** One line saying what you asked an AI tool and what you used,
   or "None", as the [AI-use policy](../course/ai-use-policy.md) asks of lab
   work. Lab 5's README ends with the same line.

## The percent difference

The hand value is the reference, so that every report's number means the same
thing. Convert both values to the same units first.

$$
\text{percent difference} = 100\,\frac{\lvert x_\text{model} - x_\text{hand} \rvert}{\lvert x_\text{hand} \rvert}
$$

where $x_\text{model}$ is the value read from the model and $x_\text{hand}$ the
hand value. Where the direction matters (a model that reads high, or a buckling
load below the formula's), also say which way the model differs. Where the hand
value is zero, give the absolute difference with its units instead.

## How reports are graded

- **Accuracy, not completion.** Each row of a handout's scoring table is earned
  by work that is right; an item that is present and wrong does not earn it.
- **The explanation, not the agreement.** A 30 percent difference explained by
  a specific modeling choice, with the direction it pushes the result, earns
  the row. A 2 percent agreement with no explanation does not.
- **The decision is judged on its reasons.** More than one choice earns full
  marks when the evidence and the reasons meet the handout's criteria.
- **Units in every row.** A number with no unit does not earn the row it sits
  in.
- Both partners receive the same score.

## Handing it in

Each partner uploads the same PDF, with their own Workbench archive (`.wbpz`)
beside it, to the lab's folder in their own course repository (`labs/lab-NN/`,
for example `labs/lab-03/`), and submits the link to that folder. The model values in the report can come
from either partner's run. Everything
is graded from what is at that link. A report is due in the week after its lab;
the week page lists the day and time.

Late work is set by the instructor who teaches the course (see the
[syllabus](../course/syllabus.md#policies-each-instructor-sets)).
