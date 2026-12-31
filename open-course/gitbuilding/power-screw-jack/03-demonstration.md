[scissor jack]:Parts.yaml#ScissorJack
[torque screwdriver]:Parts.yaml#TorqueScrewdriver
[known weight]:Parts.yaml#KnownWeight
[ruler]:Parts.yaml#Ruler
[drive adapter]:Parts.yaml#DriveAdapter

# Demonstration: raise the load, read the torque (5 min)

Instructor-run under the document camera; teams record every reading.
**Reminder: fingers stay clear of the scissor links; nothing goes under the
load.**

## First: check that the instrument can read the answer

Do this before the wrench comes out of the box, on the board, with the
class. You already predicted *T*<sub>R</sub> on the last page, so you know
roughly what you are asking the instrument for.

The size of the problem: at *W* = 30 lb with an effective lead of about
0.1 in per turn and an efficiency around 25 %, one revolution puts out
*W* · *l*<sub>eff</sub> = 3 in·lb of useful work and takes in 2π *T*, so

> *T*<sub>R</sub> ≈ *W* *l*<sub>eff</sub> / (2π *e*) = 3 / (2π × 0.25)
> ≈ **1.9 in·lb**.

Now compare that with the instrument:

| Instrument | Usable range | What 1.9 in·lb does to it |
|---|---|---|
| 1/4 in click wrench, 20-200 in·lb | 20 in·lb at the very bottom | **Ten times below its lowest setting. It cannot read this at all.** |
| Dial or beam torque screwdriver, 0-50 in·lb | reads from zero, typically ±6 % of full scale | 1.9 in·lb is about 4 % of full scale, so the reading is roughly ±3 in·lb. Also unusable. |

**So a 30 lb plate is the wrong load for this demonstration.** Two ways out,
and the class should pick one and say why:

- **Raise the load.** Torque scales with *W*, so 200 lb of plates puts
  *T*<sub>R</sub> near 13 in·lb, which a 0-50 in·lb dial screwdriver reads
  to about ±25 %. Better, and the jack is rated 3000 lb, so the jack is not
  the limit. The bench is: check what it can carry before stacking plates
  on it.
- **Measure the torque a different way.** Put a lever of known length on the
  screw drive and pull it with a spring scale perpendicular to the lever:
  *T* = *F* *r*. With *r* = 6 in, 1.9 in·lb is a 0.32 lb pull, which a 5 lb
  spring scale reads comfortably and a 110 lb luggage scale does not.

Whichever you choose, **a click-type wrench is not a torque meter.** It is a
device that releases at a set value, and bracketing upward from below is both
crude and hardest exactly at the bottom of its range, where its accuracy is
worst. Use a dial or beam instrument, or the lever and spring scale.

The habit to take away: size the instrument from the prediction, before the
hardware comes out.

## Then: run it

1. Center the [known weight]{Qty: 1, Cat: part} on the
   [scissor jack]{Qty: 1, Cat: tool} platform at the same starting height
   used for the *l*<sub>eff</sub> measurement. Note the platform height
   with the [ruler]{Qty: 1, Cat: tool}.
2. Fit the [torque screwdriver]{Qty: 1, Cat: tool}, dial or beam type, to
   the screw drive through the [drive adapter]{Qty: 1, Cat: tool}. Read
   mid-stroke at slow, steady speed: the breakaway spike at the start of a
   stroke is static friction and reads high, so it is not the number you
   want.
3. Record *T*<sub>R</sub> for **three separate raising strokes** and
   average. Record the instrument's resolution alongside, because it is a
   large fraction of the reading and every efficiency below inherits it.
4. Raise the load a counted number of turns (e.g. 5), measure Δ*h*, and
   confirm *l*<sub>eff</sub> under load.
5. Reverse the drive and measure the **lowering torque** *T*<sub>L</sub>
   the same way, three strokes. Note that it is **smaller** than
   *T*<sub>R</sub>, gravity is helping, but (prediction check) still
   greater than zero.

| Measurement | Trial 1 | Trial 2 | Trial 3 | Mean | Instrument resolution |
|---|---:|---:|---:|---:|---:|
| Raising torque *T*<sub>R</sub> (in·lb) | | | | | |
| Lowering torque *T*<sub>L</sub> (in·lb) | | | | | |

| Derived quantity | Value |
|---|---:|
| Δ*h* over 5 turns under load (in) | |
| *l*<sub>eff</sub> under load = Δ*h*/5 (in/rev) | |
| **Measured system efficiency** *e*<sub>sys</sub> = *W* · *l*<sub>eff</sub> / (2π *T̄*<sub>R</sub>) | |
| Its uncertainty, from the torque resolution alone (%) | |
| Back-solved *f*<sub>eff</sub> (invert Eq. 8-5 with your *T̄*<sub>R</sub>) | |

> **What this shows:** the ratio *T*<sub>L</sub> / *T*<sub>R</sub> is a
> friction fingerprint. For a frictionless screw *T*<sub>L</sub> would be
> **negative**, meaning the load would drive the handle backward. The
> measured positive *T*<sub>L</sub> means friction more than cancels
> gravity's help on the way down, which is the same fact the self-locking
> test dramatizes on the next page.
>
> **Two labels above are deliberate, and they are the honest limit of this
> measurement.** What you computed is a **system** efficiency, not the
> screw's: the number you divided by includes friction at every pin in the
> scissor linkage, at the trunnion nut, and at the thrust face, alongside
> the thread. And what you back-solved is an **effective** friction
> coefficient, the single value that would explain the whole measured
> torque if the thread were the only thing rubbing. It is not a measurement
> of the thread's *f*, and it will read high for exactly that reason.
>
> Separating them takes a run with the load removed, so the no-load torque
> can be subtracted, and even that leaves the load-dependent pin friction
> mixed in. If there is time, do the no-load run and report both numbers.
