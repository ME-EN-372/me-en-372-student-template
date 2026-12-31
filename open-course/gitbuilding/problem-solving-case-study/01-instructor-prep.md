[case-study packet]:Parts.yaml#CaseStudyPacket
[structured worksheet]:Parts.yaml#StructuredWorksheet
[team whiteboard]:Parts.yaml#TeamWhiteboard
[failed specimen]:Parts.yaml#FailedSpecimen

# Instructor prep (before class)

Everything below is done once before the class period. Students skip
this page (but nothing in it is secret except the **answer key and
trap list** at the bottom, omit that section from the printed packet).

## Print and stage

1. Print one [case-study packet]{Qty: 1, Cat: part} per team (the full
   packet text is below) and one [structured worksheet]{Qty: 1, Cat: part}
   per team plus spares (worksheet skeleton is on the next two pages, 
   the Given/Find/Assumptions table from Step 2 and the calculation
   table from Step 3).
2. Set out one [team whiteboard]{Qty: 1, Cat: tool} with two marker
   colors per team.
3. *Optional:* the [failed specimen]{Qty: 1, Cat: tool}. This is a
   **display model of the geometry**, not a fracture specimen. Print the
   stepped shaft with the sharp shoulder fillet, deburr it, and pass it
   around during Step 2 so teams can see what "nearly sharp fillet" means
   on a real shoulder.

   **Do not break it, in class or in preparation.** The previous version of
   this step said to snap a near-solid 35 mm PLA neck in a vise with a
   bending overload, which takes a large moment, had no fixture specified,
   and throws fragments when it lets go. It would also teach the wrong
   fractography: fused-deposition PLA fails along its layers under a
   one-time overload and produces nothing like the smooth beach-marked
   region plus final-overload zone the case describes on steel. If a
   fractured example is wanted, project a photograph of a real steel
   fatigue fracture instead.

## The case packet (print pages 1-2 for students)

> ### Case: the conveyor head shaft that broke twice
>
> **Scenario.** A gravel-plant transfer conveyor stopped when its head
> (drive) shaft fractured cleanly at the shoulder next to the drive
> pulley, the **second identical failure in 16 months**; the first
> replacement lasted 8 months. The plant wants to know *why the shaft
> keeps failing* before they buy a third one. The maintenance
> supervisor's memo states: *"It's a drive shaft, it only carries
> torque. We think the steel was bad."* A metallurgical report on the
> first shaft found the material within spec.
>
> **Photo notes (in place of photos on the printed case packet, describe or
> project these).** The fracture face shows two zones: a flat,
> smooth, curved-banded region growing from the fillet, and a rough
> **final-overload region** covering ~30% of the section. The shoulder
> fillet looks **nearly sharp**, no measurable radius by eye.
>
> **Data table (from the plant's records):**
>
> | Item | Value |
> |---|---|
> | Motor | 3 hp, 1750 rpm, 460 V 3-phase |
> | Gear reducer | ratio 10.3 : 1 (shaft ≈ 170 rpm) |
> | Drive: V-belt, tight-side tension | 315 lbf |
> | Drive: slack-side tension | 90 lbf |
> | Drive pulley pitch diameter | 250 mm |
> | Pulley overhang (pulley centerline to nearest bearing centerline) | 100 mm |
> | Failed shoulder location | at the near bearing centerline (idealization: treat the shoulder and that bearing as coincident) |
> | Belt-span geometry | both spans parallel, so the two tensions act in the same transverse direction on the pulley |
> | Pulley mass | negligible; ignore pulley weight |
> | Bearing span | 300 mm |
> | Shaft diameter at failed section (maintenance log) | 1.378 in |
> | Shaft diameter above the shoulder | 55 mm |
> | Shaft material | AISI 1045 cold-drawn steel, from the plant's material certificate: S<sub>ut</sub> ≈ 630 MPa, S<sub>y</sub> ≈ 530 MPa |
> | Shoulder fillet radius | **not recorded.** Work the analysis at r = 0.5 mm, 1.5 mm and 3.5 mm (r/d = 0.014, 0.043, 0.10) and report how *n* moves. Use Shigley Fig. A-15-9 for K<sub>t</sub> in bending and Fig. A-15-8 for K<sub>ts</sub> in torsion at D/d = 1.57, and Fig. 6-26 (6-27 for torsion) for the notch sensitivity q at S<sub>ut</sub> = 630 MPa, then K<sub>f</sub> = 1 + q(K<sub>t</sub> − 1). |
> | Conveyor belt length | 24 m |
> | Ambient temperature | 18 °C typical |
> | Gearbox oil | ISO VG 220 |
> | Maintenance log | belt jams ≈ 2×/week; drive "groans" and tensions spike (estimated ~3× normal) until cleared |
>
> **Your team's task:** apply the structured problem-solving method, 
> Define, Given/Find, Assumptions + plan, Execute, Verify, to
> determine whether this shaft should have been expected to fail, and
> what single design change you would defend to the plant manager.

## Answer key & trap list (instructor only: do not print)

**Planted traps** (the debrief in Step 4 walks through these):

1. **Unit landmines:** failed-section diameter given in inches
   (1.378 in = 35.0 mm) inside an otherwise-metric table; belt
   tensions in lbf (315 lbf ≈ 1401 N, 90 lbf ≈ 400 N); power in hp.
2. **Incomplete-loading claim:** the memo says torsion-only. The
   overhung pulley puts **rotating bending** on the failed section, 
   and bending dominates (≈ 43 MPa fully reversed vs. ≈ 15 MPa steady
   torsion). Teams that trust the memo analyze the wrong problem.
3. **Missing information:** the as-built fillet radius was never recorded.
   The packet now hands teams three trial radii and the chart references,
   because the trap is *noticing that the answer depends on an unrecorded
   dimension and reporting the sensitivity*, not being unable to compute
   anything at all. A team that reports one *n* without saying which radius
   it assumed has walked into it.
4. **Distractor data:** 460 V, belt length, ambient temperature, oil
   grade, none of it enters the analysis. Good Given tables leave
   them out (or park them in a "not used" row).
5. **Buried load case:** the jam log (~3× tension spikes, twice a
   week) matters in Verify, nominal infinite-life numbers come out
   *apparently safe*, and the jams + sharp fillet are what reconcile
   analysis with reality.

**Nominal numbers** (SI, for circulating and grading):
torque *T* = (1401 − 400) N × 0.125 m ≈ **125 N·m** (cross-check from
power: 2237 W / 17.8 rad·s⁻¹ ≈ 126 N·m, the packet is
self-consistent); overhung radial load ≈ 1801 N so moment at the
shoulder *M* ≈ 1801 N × 0.100 m ≈ **180 N·m**; at *d* = 35 mm,
σ<sub>rev</sub> = 32 *M* / (π *d*³) ≈ **43 MPa**, τ = 16 *T* / (π *d*³)
≈ **15 MPa**; *S*<sub>e</sub> ≈ 0.5 · *S*<sub>ut</sub> · *k*<sub>a</sub>
· *k*<sub>b</sub> ≈ 315 × 0.82 × 0.85 ≈ **220 MPa**. Across the three
trial radii (chart reads, so accept scatter in the second figure):
*K*<sub>t</sub> ≈ 2.8, 2.1, 1.7 and *q* ≈ 0.7, 0.8, 0.86, giving
*K*<sub>f</sub> ≈ 2.3, 1.9, 1.6, and modified-Goodman *n* ≈ **2.1, 2.4,
2.8** on the nominal loads with *K*<sub>f</sub> on the bending term alone.
The spread is the point: the answer moves by a third across radii the
records cannot distinguish.

Two things to state when circulating these. First, *S*<sub>e</sub> above
takes *k*<sub>c</sub>, *k*<sub>d</sub>, *k*<sub>e</sub> and *k*<sub>f</sub>
as 1.0, which means it is the **50 % reliability** value; if a design
reliability is wanted, *k*<sub>e</sub> comes off the reliability table in
Shigley Ch. 6 (Table 6-4 in the 2024 Release) and *n* drops accordingly.
Second, the mean-stress side of the Goodman check needs the torsional
concentration too, so teams applying *K*<sub>f</sub> to the alternating
bending and nothing to the steady torque read *n* high by roughly 5 to
8 %; with *K*<sub>fs</sub> included the three values drop to roughly
**1.9, 2.3, 2.7**.

Conclusion teams should reach: **the nominal loading does not condemn the
shaft, and the shaft failed anyway, twice.** That gap is the finding. The
sharp fillet and the twice-weekly jam spikes are the two candidates that
close it, and neither can be *quantified* from this packet: the jam log
gives a frequency but no duration, no load-time history, and no basis for
a Miner's-rule damage sum, so "3 times a week for eight months" is not a
cycle count. What teams should conclude is that the nominal analysis is
invalidated by an off-normal load case the memo did not mention, plus a
geometry the drawing did not control, and that the plant needs jam
duration data before anyone predicts a life.

Candidate fixes, and teams should compare rather than pick the first one:
a generous shoulder fillet (r/d ≥ 0.1, which needs a matching chamfer on
the pulley bore and enough axial room, so it is not free), jam prevention
or a torque-limiting coupling, a larger shaft diameter at the shoulder,
and relocating the pulley to cut the overhang. Each has a cost somewhere
else, and a team that ranks them without saying what it traded has skipped
the argument.

**What this shows:** a case packet is only as good as its traps. Each
trap targets one stage of the method, units → Given, the memo →
Assumptions, the missing radius → Assumptions + Verify, the jam log →
Verify, so a team that skips a stage gets caught by exactly that
stage's trap.
