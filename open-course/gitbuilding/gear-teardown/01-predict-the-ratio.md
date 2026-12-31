[drill gearbox]:Parts.yaml#DrillGearbox
[worksheet]:Parts.yaml#Worksheet

# Predict the drill's gear ratio from its nameplate (5 min)

Before anyone opens hardware, every team commits to a ratio.

1. Read the nameplate data posted at the front (photographed from the
   donor drill of the [drill gearbox]{Qty: 1, Cat: part}). You get two
   numbers: the **motor's no-load speed** (typical cordless-drill motors:
   ~20 000 rpm) and the **chuck's no-load speed** (printed on every drill,
   e.g. "0-450 / 0-1500 rpm". Use the low-gear value if two are listed).
2. Compute the implied overall reduction ratio:
   ratio = motor rpm / chuck rpm. Write it on the
   [worksheet]{Qty: 1, Cat: tool} and commit it;
   this is the number your tooth counts must reproduce at Station 2.
3. Also predict: **how many stages** does the gearbox use to get there,
   and what's the ratio per stage? (Planetary stages practically top out
   near 10:1 each, does one stage cover your ratio, or not?)

| Prediction | Team value |
|---|---|
| Overall ratio (motor rpm / chuck rpm) | |
| Number of stages | |
| Approximate ratio per stage | |

> **What this shows:** the nameplate is a kinematic promise, and Ch. 13
> says tooth counts must keep it exactly, gears cannot slip. The
> per-stage question previews what you'll find inside: big reductions are
> built by **compounding** modest stages (Shigley [§13-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/470[data-uuid-08f56e4a7b6748e8838ec9053b3c7f86]!/4)), because a
> single-stage ratio much beyond ~10:1 forces an impractically large ring
> or a fragile, tiny sun.
