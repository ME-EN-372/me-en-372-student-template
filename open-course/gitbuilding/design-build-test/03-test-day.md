[loading frame]:Parts.yaml#LoadingFrame
[luggage scale]:Parts.yaml#LuggageScale
[kitchen scale]:Parts.yaml#KitchenScale
[safety shield]:Parts.yaml#SafetyShield
[leaderboard]:Parts.yaml#Leaderboard

# Session 2: Test day (50 min)

Three parallel loading stations, ~2-3 minutes per team, with a live
projected leaderboard of predicted vs. measured failure load, about 24
teams clear in 20-25 minutes.

## Check-in (0-5 min)

1. Turn in all checkpoints; **no C-1 to C-4, no test.**
2. A TA weighs your specimen on the [kitchen scale]{Qty: 1, Cat: tool} and
   inspects it against the envelope and attachment template. Out-of-envelope
   specimens are weighed but not scored.
3. Every member's committed C-4 prediction is entered on the
   [leaderboard]{Qty: 1, Cat: tool} and displayed **before any test**, the
   room sees every prediction first.

## Testing (5-30 min)

4. When called (in leaderboard order), mount your bracket in the
   [loading frame]{Qty: 1, Cat: tool}: clamp the attachment plate, hang the
   bucket or [luggage scale]{Qty: 1, Cat: tool} at the mandatory load point,
   and confirm the [safety shield]{Qty: 1, Cat: tool} is between the
   specimen and the spectators.
5. The **station TA** (only the TA) loads smoothly to failure, steady
   ballast additions or a slow screw advance, no jerks. A phone on a tripod
   captures the failure for slow-motion replay.
6. Record on your worksheet the instant of failure:

| Quantity | Value |
|---|---|
| *F*<sub>fail,meas</sub> (N) | |
| Failure location (mark on sketch) | |
| Failure mode observed | |
| Strength-to-weight *F*<sub>fail,meas</sub> / *m* (N/g) | |

7. Bag and label the broken specimen, the fracture surfaces are evidence
   for the diagnosis step.

## While other teams test

Watch the replays. For each failure, privately call the mode before the
team's C-4 is revealed, this is free practice at the exact skill being
scored, and the reason test day is run with a projected leaderboard rather
than in silence.

## What this shows

A load test is a one-sample experiment, and *F*<sub>fail,meas</sub> is a
single number containing at least four things that a single test cannot pull
apart:

- **model error**, from a wrong stress analysis or a wrong failure criterion;
- **build error**, from joint workmanship, cut accuracy and cure time;
- **intrinsic material variation**, since balsa density and strength scatter
  widely stick to stick even inside one batch;
- **measurement error**, from the gauge, from reading it at the moment of
  failure, and from how the load was applied.

Everything in the next step is about separating those, and the slow-motion
failure *location* is often more diagnostic than the load value itself,
because location speaks to the model while magnitude mixes all four.
