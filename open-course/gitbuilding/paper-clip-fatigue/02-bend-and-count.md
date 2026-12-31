[paper clips]:Parts.yaml#PaperClips
[protractor]:Parts.yaml#Protractor
[pliers]:Parts.yaml#Pliers
[tally sheet]:Parts.yaml#TallySheet
[specimen tray]:Parts.yaml#SpecimenTray

# Bend and Count (10 min)

Work as a pair: one **bender**, one **counter/timer**. Swap jobs between
specimens so each partner does both.

## Set up a repeatable bend

1. Put the [specimen tray]{Qty: '1 per pair', Cat: tool} on the desk in front
   of you. Everything from here on happens inside it.
2. Take a fresh clip from the pack of
   [paper clips]{Qty: '3 per pair', Cat: part} and **unfold the outer leg** so
   you have a straight working arm roughly 1-1.5 in long joined to the rest of
   the clip at a single point. That joint is your test section. Every pair
   should unfold the clip the same way (instructor demonstrates once at the
   front).
3. Lay the [protractor]{Qty: '1 per pair', Cat: tool} flat in the tray. Grip
   the body of the clip in the [pliers]{Qty: '1 per pair', Cat: tool} so the
   fixed end cannot rotate, with the working arm pointing along the
   protractor's 90° line (straight up on the scale). Fingers alone let the
   fixed end turn, which moves the hinge and adds scatter you did not intend.
4. Agree on your assigned amplitude (the instructor splits the class):
   - **Group A: ±90°**, arm swings from the 0° mark to the 180° mark each cycle.
   - **Group B: ±45°**, arm swings from the 45° mark to the 135° mark each cycle.
   - **Group C (if used): ±30°**, arm swings from the 60° mark to the 120° mark.
5. Practice two strokes *in the air* (not on your test clip) so the bender can
   hit the marks smoothly at about **1 cycle per second**, steady speed
   matters more than exact speed.

## Run the test

6. **Start the arm at one extreme, and count one cycle each time it returns to
   that same extreme**, so a Group A cycle is 0° to 180° to 0°. Everyone uses
   this convention: at lives of a few dozen cycles, a half-cycle offset
   between pairs is a visible error in the pooled data. The counter counts out
   loud; the bender only bends.
7. Bend at your amplitude, steadily, until the arm **separates completely**.
   Partial cracking doesn't count, run to full fracture. If the arm separates
   part-way through a cycle, record the whole cycles completed and note the
   fraction.
8. The moment it breaks, record the cycle count. The bend root is warm from
   plastic work, which is real and worth noticing.
9. Leave both halves in the tray when you reset. Nothing leaves the tray
   until the lid goes on at the end.
10. Repeat for **3 specimens per pair** at your amplitude, alternating bender
    and counter. If time allows, run one extra specimen at a *different*
    amplitude and note it as such.

Record every specimen on your [tally sheet]{Qty: '1 per pair', Cat: tool}:

| Specimen | Amplitude (±°) | Bender | Cycles to failure *N* | Notes (speed, fracture look, warmth) |
|---|---:|---|---:|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 (optional, other amplitude) | | | | |

## What this shows

Each stroke drives the outer fibers of the ~1 mm wire far past yield, so every
cycle applies a large **plastic strain amplitude**. This is a hand-powered
cousin of a strain-controlled low-cycle fatigue test. The bend angle is your
stand-in for strain amplitude: bigger angle, bigger strain per cycle, fewer
cycles to failure.

It is only a stand-in, and it is worth knowing why. Outer-fiber strain in a
bend goes as ε ≈ *d* / 2ρ, where *d* is the wire diameter and ρ is the bend
radius. Nothing in this setup fixes ρ, so a 1 mm wire bent over a 1 mm, 2 mm
or 5 mm radius sees 50 %, 25 % or 10 % strain at the *same* commanded angle.
That is a fivefold spread hiding inside one number, and it is part of why the
cycle counts scatter the way they do.

The warmth at the root is hysteresis: the area inside each load and unload
loop is energy dissipated in the metal, cycle after cycle, while damage
accumulates at the future fracture site. The clip gives no visible warning
before separation, which is exactly why fatigue failures in service are
dangerous (Shigley [§6-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/236[data-uuid-193b2aed98154eeea0a8bd7b9498eb22]!/4)).
