[PVC pipe]:Parts.yaml#PVCPipe
[luggage scale]:Parts.yaml#LuggageScale

# Buckle the pipe and compare (6 min)

Everyone has a written prediction from Step 1; now the pipe gets a vote.

## Main event: the 48-inch pipe (3 min)

1. Stand the 48 in [PVC pipe]{Qty: 1, Cat: part} vertically (Step 2 rig),
   strap and [luggage scale]{Qty: 1, Cat: tool} clipped to the top eye.
2. **Say when you expect it to let go** as the force counts up; committing
   out loud is the point. Zero / tare the scale.
3. Have a second student **video the scale display** for the whole pull, with
   the 1-in deflection marker (Step 2) in frame. This is how the number gets
   recorded, and the next box explains why.
4. Pull the scale handle **straight down**, slowly and smoothly, taking about
   10 seconds to reach the buckling load. Watch mid-span: the pipe stays
   straight, stays straight, then bows sideways all at once.
5. **Release as soon as mid-span reaches the 1-in marker.** Scrub back
   through the video and read **the largest force displayed before the pipe
   reached the marker**. That value, not whatever the scale settles on, is
   *P*<sub>exp</sub>. Announce it and write it in the table.
6. Repeat twice more (3 trials total). The pipe springs back straight,
   Euler buckling at these deflections is **elastic and recoverable**. If a
   pipe comes back with a whitened crease at mid-span it took a permanent
   set; swap it before the next trial, since a creased pipe reads low.

> **The scale does not have a peak-hold, whatever the box says.** The
> Etekcity-style luggage scale locks its display *after the reading settles*,
> which is the opposite of what this test needs: buckling makes the force
> collapse in a fraction of a second, so the locked value is a number from
> after the event. Reading the video is the fix, and it costs nothing. If you
> would rather not film, a hand-held force gauge with true peak capture
> (sampling at 100 Hz or faster) is the instrument this test actually wants.

## Length series: the 42-inch pipe (3 min)

Repeat the procedure with the 42 in pipe. Expect ≈ 88 lb, noticeably harder
to pull than the 48 in, and near the top of what the scale can read.

**Do not test the 36 in or 24 in pipes on this scale.** Their predictions,
≈ 119 lb and ≈ 269 lb, are above its 110 lb rating (Step 1). Instead, stand
the 24 in pipe up and let a volunteer lean on it: it **should not buckle at
all** before they run out of strength. Do not fight it. That refusal *is*
the data point, and it is the one measurement here that needs no instrument.

## Data table (project or copy to the board)

| Pipe *L* | Euler *P*<sub>cr</sub> | Trial 1 | Trial 2 | Trial 3 | Mean | % error |
|---:|---:|---:|---:|---:|---:|---:|
| 48 in | ≈ 67 lb | | | | | |
| 42 in | ≈ 88 lb | | | | | |
| 36 in | ≈ 119 lb | not tested, above the scale's 110 lb rating | | | | n/a |
| 24 in | ≈ 269 lb | did not buckle under a full-body lean | | | | n/a |

Also check the length scaling directly:
mean(48 in) / mean(42 in) should be near (42/48)² = **0.77**.

**Record the criterion with the number.** *P*<sub>exp</sub> here means "the
largest force reached before mid-span deflected 1 in", not "the load at
which the column became unstable". Those are different quantities, and a
result quoted without its criterion cannot be compared with anyone else's.

## Discuss the discrepancy (with the class)

Measured loads typically land **below** the Euler value by 10-30 %. Ask the
class why before telling them:

- **Initial crookedness**, no real pipe is perfectly straight, so bending
  starts before the bifurcation load and the peak arrives early.
- **Load eccentricity**. If the pull is even slightly off-axis, the pipe is
  loaded like a beam-column, not a pure column (Shigley [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4), the secant
  formula).
- ***E* uncertainty**, 400 × 10³ psi is a minimum spec; real PVC varies
  with formulation and temperature.
- **End restraint**. A steadied top is not a perfect pin; friction at the
  floor is not a perfect pin either. These push the error the *other* way.

## What this shows

One measured number tests the entire chain
*E* → *I* → *K* → *L* → *P*<sub>cr</sub>. Getting within ~20 % with a \$14
luggage scale and a \$8 pipe is the point: Euler's formula is not an
approximation of convenience, it is the actual physics of every slender
compression member. And the systematic under-prediction motivates why
design codes apply generous factors of safety to column buckling.
