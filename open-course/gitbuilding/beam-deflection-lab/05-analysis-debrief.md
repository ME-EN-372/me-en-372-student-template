# Analysis and debrief (15 min)

No new hardware, calculators/laptops out, your worksheet file open.

## A. Compare every reading to theory (10 min)

**A-1.** For each configuration you tested, compute the theoretical
δ = *P L*³ / (48 *E I*) using your **measured** *b*, *h* (hence *I*), the
handbook *E*, and the true weight of the load stack. Fill in:

| Configuration | δ measured (in) | δ theory (in) | Signed relative difference (%) = (meas − theory)/theory |
|---|---|---|---|
| Basswood flat, 500 g, 24 in | ______ | ______ | ______ |
| Basswood flat, 500 g, 12 in | ______ | ______ | ______ |
| Basswood on edge, 500 g, 24 in | ______ | ______ | ______ |
| Basswood I-beam, 500 g, 24 in | ______ | ______ | ______ |
| Aluminum flat, 500 g, 24 in | ______ | ______ | ______ |
| Steel flat, 500 g, 24 in | ______ | ______ | ______ |

**A-2.** Extract your measured exponents:

- From Experiment 1, fit (or eyeball) the slope of δ vs. *P*. Linear?
- From Experiment 2, compute *n* = log(δ₂₄/δ₁₂) / log(24/12). You predicted
  *n* = 3 in P-2, what did you get?

**A-3.** Which configuration has the **largest** % error, and why? Rank
these suspects and justify from your data: (a) *h*³ sensitivity to caliper
error, (b) handbook *E* wrong for *your* piece of wood (natural material, 
±20 % is normal), (c) supports not truly simple (friction/indentation at the
knife edges), (d) wood creep during the reading, (e) dial-gauge spring force
(~0.2 lb, significant for which beams?).

**A-4.** Turn Experiment 1 around: use your measured compliance δ/*P* and
your measured *I* to **back-calculate** *E* for your basswood plank. Report
it and compare to the handbook range 1.4-1.6 × 10⁶ psi.

What you have just done is a classroom estimate of **flexural modulus** by
three-point bending. Three-point bending is indeed how *E* of wood and
plastics is commonly measured, but a standard test (ASTM D790 for plastics,
ASTM D143 for wood) also prescribes the specimen geometry, the span-to-depth
ratio, the loading rate, and the conditioning of the specimen, and it corrects
for machine compliance and for shear deflection. This setup does none of
those, so call your number an estimate of flexural modulus and say which of
those omissions you think moved it most.

**A-5.** Rank *P*, *L*, *E* and *I* for stiffness, citing one measured ratio
from your own tables for each.

Do it in two parts, because a bare ranking is not a meaningful claim:

- **Equal fractional change.** For a 10 % change in each input on its own,
  how much does δ change? This is the exponent question, and your data
  answers it directly.
- **Realistic range.** Now say how far each input can actually move in a
  design you might be handed. Span is often set by what the machine has to
  reach over; modulus means changing material and therefore cost and
  manufacturing; depth may be free until it hits a clearance. A large
  exponent on an input you are not allowed to change is not leverage.

Did the ranking match your P-4 prediction, and did the second part change it?

## B. Debrief: superposition for combined loading (5 min)

Discuss as a team, one written sentence each:

**B-1.** Your dial gauge read a settled value with *both* the hanger weight
and the added masses applied, yet zeroing with the empty hanger let you
measure the added-mass deflection alone, what property of the beam,
demonstrated in Experiment 1, makes that subtraction legitimate?

**B-2.** A real machine shaft carries a gear load at 1/3 span *and* a belt
load at 2/3 span. Using Table A-9 cases, describe (don't compute) how you
would find the deflection under the gear, where does linearity enter?

**B-3.** When would superposition *fail* for the basswood plank? Nothing you
did reached that regime, and deliberately pushing a specimen there is not part
of this lab, so answer it from the derivation rather than from the bench: what
does "small deflection" mean in the step that turns exact curvature into
d²*y*/d*x*², and what would have to be true of the beam's shape for that step
to stop being a good approximation?

> **What this shows:** the whole lab compresses to one idea, the simply
> supported beam is a **linear spring** whose stiffness
> *k* = 48 *E I* / *L*³ you can predict from a caliper and a handbook, and
> whose linearity licenses superposition. That is the working method of every deflection estimate:
> decompose any combined-loading deflection problem into tabulated cases,
> evaluate each, and add.

## Reading

- Shigley [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4) to [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4) (spring rates; deflection by integration and
  superposition) and **Table A-9** (beam deflection formulas).
- The follow-on activity, *Bending Beam Kit with Spreadsheet Verification*,
  adds clamped/propped boundary conditions and a spreadsheet model, your
  Experiment 1 compliance value is a direct input check for it.
