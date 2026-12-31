[click pen]:Parts.yaml#ClickPen
[worksheet]:Parts.yaml#Worksheet

# Reassemble & reveal (7 min)

## Reassemble: the pen must click

This is the smallest possible **reconstruct-and-verify** exercise: a
teardown isn't finished until the machine works again.

1. Rebuild your [click pen]{Qty: 1, Cat: part} from the left-to-right parts
   map you laid out in Step 2: spring onto the cartridge (same end it came
   from), cartridge into the barrel, cam/plunger back into the clicker end,
   barrel screwed home. Keep the tip pointed down. You are re-compressing
   the spring you just characterized.
2. **Verify:** the pen must (a) click out, (b) write, and (c) click back.
   If it doesn't, open it and check the usual failure: spring seated on the
   wrong shoulder, or the cam dropped in rotated. Check the box on your
   [worksheet]{Qty: 1, Cat: tool} only when all three work.
3. The pen is yours to keep, and you have a measured spring rate for it with
   an uncertainty band you worked out yourself.

## Class reveal: the histogram

4. Report your **measured** *k* (N/mm) when the instructor calls for it
   (raised hands per bin, or the course poll link). The instructor builds a
   class histogram of ~90 measured rates and overlays the Eq. 10-9
   calculated values.
5. On your worksheet, answer in one sentence each:
   - **R-1.** The class bought identical pens. Why isn't the histogram a
     single spike? Name the measurement (*d*, *D*, or *N*<sub>a</sub>) you
     think drives most of the spread. The exponents alone do not settle it:
     to first order Δ*k*/*k* = Δ*G*/*G* + 4Δ*d*/*d* − 3Δ*D*/*D* −
     Δ*N*<sub>a</sub>/*N*<sub>a</sub>, so what matters is each exponent
     multiplied by how uncertain *that* measurement actually was. Use your
     own trial-to-trial spread from Step 2 to make the argument.
   - **R-2.** Your pen spring cycles every time you click, for the life of
     the pen, thousands of cycles. Which Shigley [Ch. 10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/348[data-uuid-3700441852604268b3d4b5fa921ea077]!/4) topic (beyond the
     rate equation) would you need to check that it survives? *(Hint:
     [§10-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/362[data-uuid-8c9c5bf1b15a4fe291e50457ba5846c3]!/4) to [§10-8](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/364[data-uuid-66232478cff4465b85a49f9ef5445729]!/4), spring fatigue and the Zimmerli data.)*
   - **R-3.** The manufacturer wants a click that feels twice as stiff
     without changing the pen's outside diameter. Using Eq. 10-9, give
     **three** single-variable changes that each double *k*, with the number
     for each: how much larger *d*, how much smaller *D*, how many fewer
     active coils. Then say what each one costs somewhere else in the design
     (solid height, available travel, wire stress, coil clearance). Eq. 10-9
     cannot tell you which is cheapest to manufacture, so do not pick a
     winner from it.

> **What this shows:** the histogram spreads because *d*<sup>4</sup> and
> 1/*D*<sup>3</sup> amplify small differences in the inputs. What it cannot
> do is tell you where those differences came from: pen-to-pen manufacturing
> variation, instrument resolution, technique, and end-condition judgement
> are all stacked in the same bar, and students sharing a caliper are not
> even independent samples. It shows the spread is real. Separating its
> causes needs repeated measurements on one spring, which is a different
> experiment.
>
> The reassembly gate makes the other point: a component only counts as
> understood when the assembly it came from still functions.
