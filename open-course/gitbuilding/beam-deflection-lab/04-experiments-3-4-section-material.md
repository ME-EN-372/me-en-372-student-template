[basswood plank]:Parts.yaml#BasswoodPlank
[basswood I-beam]:Parts.yaml#BasswoodIBeam
[aluminum plank]:Parts.yaml#AluminumPlank
[steel plank]:Parts.yaml#SteelPlank
[hooked weight set]:Parts.yaml#HookedWeights
[dial indicator]:Parts.yaml#DialIndicator

# Experiments 3 & 4: Cross-section and material (15 min)

Both experiments run at **span 24 in, load 500 g (1.102 lb)** at midspan,
with the [dial indicator]{Qty: 1, Cat: tool} re-zeroed (empty hanger from the
[hooked weight set]{Qty: 1, Cat: tool} in place) before every reading.

## Experiment 3: Same wood, different shape

1. Measure the flat [basswood plank]{Qty: 1, Cat: part} (you have this
   reading from Experiment 1 at 500 g, copy it in).
2. Rotate the **same plank onto its edge** (1/4 in face up, 1/2 in vertical).
   On-edge beams are laterally unstable and will tip.

   **Seat it in the guide slots in the support blocks, and take your hands
   off before you load it.** The slots restrain the beam sideways without
   touching it vertically or stopping it rotating, which is exactly what is
   needed. Steadying a loaded beam with a fingertip instead puts an
   unmeasured force and moment into the specimen and puts a hand under a
   loaded beam, and it is the single easiest way to make this reading
   disagree with theory for a reason you will never find. Load and record
   with nobody touching the beam.

   If your blocks have no slots, clamp a scrap of wood against each side of
   the beam at the supports, just clear of it, so it can move down but not
   sideways.
3. Swap in the [basswood I-beam]{Qty: 1, Cat: part}, flanges horizontal.
   Load gently, hobby I-beams are strong in bending but fragile in
   twisting, and record.

| Section (same material, same span, same load) | *I* (in⁴, from Setup) | Measured δ (in) | Predicted δ ratio vs. flat plank (= *I*<sub>flat</sub>/*I*) | Observed ratio |
|---|---|---|---|---|
| Plank flat | ______ | ______ | 1.0 | 1.0 |
| Plank on edge | ______ | ______ | ~1/4 | ______ |
| I-beam | ______ | ______ | ______ | ______ |

## Experiment 4: Same shape, different material

4. Swap in the [aluminum plank]{Qty: 1, Cat: part} flat on the supports.
   Because metal beams are much stiffer, keep the full 500 g and expect a
   small but clean deflection. Record.
5. Repeat with the [steel plank]{Qty: 1, Cat: part}. Record.

   **Use your own measured *I* for each bar, not the nominal one.** The two
   planks are the same section on the label, 1/8 × 1 in, but mill tolerance is
   a mil or two and *h* enters *I* as the cube, so their *I* values can differ
   by several percent. Predict the ratio as
   δ<sub>steel</sub>/δ<sub>al</sub> = (*E*<sub>al</sub> *I*<sub>al</sub>) /
   (*E*<sub>steel</sub> *I*<sub>steel</sub>), which reduces to the modulus
   ratio only if the two *I* values happen to be equal. This is a
   *predominantly* material comparison, not a pure one.

| Material (nominally 1/8 × 1 in, flat) | *E* (psi) | Measured *I* (in⁴) | Measured δ (in) | Predicted δ ratio vs. aluminum (= *E*<sub>al</sub>*I*<sub>al</sub>/*E I*) | Observed ratio |
|---|---|---|---|---|---|
| Aluminum 6061 | 10.4 × 10⁶ | ______ | ______ | 1.0 | 1.0 |
| Steel | 30 × 10⁶ | ______ | ______ | ______ (≈ 0.35 if *I* matched) | ______ |
| Basswood (different section, compare via *E I*, not δ) | ~1.5 × 10⁶ | (from Setup) | (from Exp. 1) | n/a | n/a |

> **What this shows:** Experiment 3 is mostly about *I*. Rotating one plank
> 90° changes nothing about the material or the amount of it, yet the beam
> gets about 4× stiffer, because *I* = *b h*³/12 cubes whichever dimension is
> vertical. The I-beam pushes the same idea further by parking its material
> far from the neutral axis, which is the entire reason structural sections
> look the way they do. Note that the I-beam is not a shape-only comparison:
> it uses three times the plank's cross-sectional area, so the fair question
> is how much *I* it bought per unit of area, not just how much *I* it has.
>
> Experiment 4 is mostly about *E*. Steel is about 2.9× stiffer than aluminum
> for identical geometry, and this is one of the few properties heat treatment
> does **not** change: all steels share nearly the same *E*. That "for
> identical geometry" is doing real work, which is why you measured *I* for
> both bars instead of assuming it cancelled.
>
> Between them, these two experiments are where the usual advice comes from:
> depth is often the cheapest stiffness you can buy, because it enters cubed
> while modulus enters linearly. Whether that holds in a given design depends
> on how much depth you are allowed.
