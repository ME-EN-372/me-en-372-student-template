[drill gearbox]:Parts.yaml#DrillGearbox
[calipers]:Parts.yaml#Calipers
[worksheet]:Parts.yaml#Worksheet

# Station 2: Count the train; measured vs. predicted ratio (12 min)

The [drill gearbox]{Qty: 1, Cat: part} is pre-opened; its planetary stages
lift out in order. Keep them in order on the tray.

## Count the ratio

1. For **each stage**, count and record three tooth numbers:
   the **sun** *N*<sub>s</sub> (center gear), one **planet**
   *N*<sub>p</sub>, and the **ring** *N*<sub>r</sub> (internal teeth around
   the housing). Mark your starting tooth with a pencil dot, miscounts of
   ±1 tooth are the classic error here.
2. **Check the selector state first, because it changes the answer.** Many
   cordless drills are two-speed, and the speed selector works by changing
   which member of one stage is locked, bypassed, or allowed to float. That
   stage's ratio is different in the two settings, and one common arrangement
   makes a stage 1:1 in high gear by locking two members together so the whole
   set turns as a unit.

   The gearbox on your tray is pre-opened, so you cannot work the selector to
   see what it does. The station card records which setting the gearbox was in
   when it was opened and which stage the selector acts on; read it before you
   count, and write the setting on your worksheet. **Compare your counted
   ratio against the nameplate figure for that same setting.** A drill's
   nameplate usually gives two no-load speeds, and comparing a low-gear count
   against a high-gear nameplate number is a guaranteed mismatch that has
   nothing to do with your counting.

   If the station card does not say, look for the evidence yourself: a sliding
   ring gear with external dog teeth, or a carrier that can be splined to the
   housing, is the selector. Say which stage it acts on and note that your
   overall ratio is for one setting only.

3. For a stage running **ring fixed, sun driven, carrier out**, which is the
   normal arrangement in a drill's non-selectable stages, the stage reduction
   is:

   > stage ratio = 1 + *N*<sub>r</sub> / *N*<sub>s</sub>

   (This is the planetary train equation of Shigley [§13-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/470[data-uuid-08f56e4a7b6748e8838ec9053b3c7f86]!/4) solved for the
   fixed-ring case, worth deriving later from
   *e* = (*n*<sub>L</sub> − *n*<sub>A</sub>)/(*n*<sub>F</sub> − *n*<sub>A</sub>).)
   Sanity checks: the planet count *N*<sub>p</sub> must satisfy
   *N*<sub>r</sub> = *N*<sub>s</sub> + 2 *N*<sub>p</sub> (the geometry has
   to close), and note that *N*<sub>p</sub> **cancels out** of the ratio, 
   planets are idlers.
4. The **overall ratio is the product of the stage ratios** (compounding).
   Compute it and compare to your signed nameplate prediction from Step 1,
   using the nameplate speed **for the selector setting on the station
   card**.

Selector setting recorded on the station card: ______ (low / high / not selectable)

| Stage | Selectable? | *N*<sub>s</sub> | *N*<sub>p</sub> | *N*<sub>r</sub> | *N*<sub>s</sub> + 2*N*<sub>p</sub> = *N*<sub>r</sub>? | Stage ratio in this setting |
|---|---|---:|---:|---:|---|---:|
| 1 (motor end) | | | | | | |
| 2 | | | | | | |
| 3 (if present) | | | | | | |
| **Overall (product)** | | | | | | |

| Comparison | Value |
|---|---:|
| Predicted ratio (Step 1, nameplate) | |
| Counted ratio (product above) | |
| Percent difference | |

## Measure the module

5. With the [calipers]{Qty: 1, Cat: tool}, measure the **outside (tip)
   diameter** *d*<sub>o</sub> of the sun gear and of one planet. For a
   standard metric spur gear, the tip circle stands one module above the
   pitch circle on each side, so:

   > *m* ≈ *d*<sub>o</sub> / (*N* + 2)  and pitch diameter *d* = *m* *N*

   Compute *m* for both gears, meshing gears **must** share the same
   module; expect a standard value (0.5, 0.8, 1.0, 1.25 mm…). Record the
   nearest standard module and the pitch diameters on the
   [worksheet]{Qty: 1, Cat: tool}. (Inch-system equivalent:
   *P*<sub>d</sub> = (*N* + 2) / *d*<sub>o</sub> teeth per inch.)

> **What this shows:** the counted ratio should land within a few percent
> of the nameplate prediction. And when it doesn't, the culprit is almost
> always a miscount or using the drill's *high*-gear rpm; gears themselves
> cannot slip, which is why ratio-critical machines (clocks, robots,
> engine timing) use gears or toothed belts, never friction drives. The
> module measurement is the bridge to Station 4: *m* is the tooth size
> that the bending-stress equation will divide by.
