[kitchen scale]:Parts.yaml#KitchenScale
[loading platform]:Parts.yaml#LoadingPlatform
[weights]:Parts.yaml#Weights
[catch box]:Parts.yaml#CatchBox
[support blocks]:Parts.yaml#SupportBlocks
[loading tray]:Parts.yaml#LoadingTray

# Load to failure (10 min)

Test one team at a time so the whole class sees each failure.

## Test procedure

1. **Weigh the truss** on the [kitchen scale]{Qty: 1, Cat: tool} and record
   *W*<sub>truss</sub> in grams. Also weigh the empty
   [loading platform]{Qty: 1, Cat: tool}, its weight counts as applied
   load.
2. Set the truss across the **12-in clear span** between the two
   [support blocks]{Qty: '2 per station', Cat: tool}, bearing at least 1 in
   on each side. Measure the span you actually got and record it with your
   data: it is not always the 12 in you aimed for. Put the
   [catch box]{Qty: '1 per station', Cat: tool} under the gap before
   anything goes on the truss.
3. Place the platform on the truss's top-center seat and announce the
   team's **predicted collapse load** from Step 3 to the class.
4. Add [weights]{Qty: 1, Cat: tool} to the
   [loading tray]{Qty: '1 per station', Cat: tool} one at a time (~100 g
   increments, smaller near the prediction), centered on the platform.
   The tray's lip matters: loose weights stacked on a flat plate slide off
   when the truss buckles out of plane, and a sliding stack changes the
   load while it falls. Pause ~3 s between increments.
5. Assign one observer to watch the predicted critical member at eye level
   from the side: call out when it starts to **bow visibly**, that bow is
   the buckling instability arriving before the snap.
6. At collapse, record which member failed first (ask the observer; the
   snapped ends usually show it), then weigh platform + weights that were on
   the truss to get the **peak load** *P*<sub>max</sub>.

## Data table (one row per team, on the board)

| Team | *W*<sub>truss</sub> (g) | Predicted *P* (g) | Peak load *P*<sub>max</sub> (g) | Predicted member correct? | Failure mode | **Score *P*<sub>max</sub>/*W*<sub>truss</sub>** |
|---|---:|---:|---:|---|---|---:|
| | | | | | | |

Failure mode codes: **MB** member buckling · **JF** joint (glue) failure ·
**SS** support slip / bearing crush · **OP** out-of-plane tip-over.

## Competition scoring

- **Winner:** highest load-to-weight ratio *P*<sub>max</sub> / *W*<sub>truss</sub>.
- **Prediction prize:** smallest |*P*<sub>max</sub> − *P*<sub>pred</sub>| / *P*<sub>max</sub>, 
  a mediocre truss with an honest calculation can beat the strongest build.
- Tie-breaker: correctly named the first member to fail.

## What this shows

Watch the failures, not just the numbers: a buckling member **bows first,
then snaps**, the sideways deflection growing at nearly constant load is
the bifurcation Euler's formula predicts. Note also *when the class's
trusses don't fail by buckling*: joint failures and support slips mean the
structure never reached its members' *P*<sub>cr</sub>, which is why the
prediction prize requires stating the expected failure *mode*, not just a
load.
