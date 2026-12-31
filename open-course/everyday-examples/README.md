# Everyday Examples for ME EN 372: Machine Design

> *"You can't unsee a stress concentration once you know what to look for."*

This collection helps you connect ME EN 372 topics, concepts, and learning
outcomes to things you already encounter every day, on your bike, in your
car, at the grocery store, at the gym, on a playground, in your kitchen, and
around campus. The goal is simple: **make it hard to *not* think about the
class while you live your life**, so the equations and theory stick.

## How to use this file

For each topic you will find four things:

1. **Where you see it**, concrete places to look in everyday life.
2. **What to notice**, features your eye should be trained to catch
   (geometry, motion, failure marks, sounds, fits).
3. **Concepts & equations that apply**, the textbook material that maps
   onto the observation.
4. **Spot-it prompts**, quick challenges to try this week.

A **"Field-lab challenges"** section at the end suggests short, low-cost
activities you can do solo or in a study group.

> Tip: keep your phone camera handy. Photograph examples you find and bring
> them to class or office hours, there's no better way to lock the concept
> into memory than to teach it back with your own picture.

## Map to ME EN 372 learning outcomes

The course's nine official learning outcomes
([BYU catalog, ME EN 372](https://catalog.byu.edu/courses/03729-005))
are tagged at the start of each section so you can quickly see which
outcome an everyday example supports. The shorthand used below is:

| Tag | Learning outcome |
|---|---|
| **LO1** | Free-body diagrams and shear-moment diagrams of machine components |
| **LO2** | Stresses and life under combined static & fatigue loading |
| **LO3** | Deflection of structural members under combined loading |
| **LO4** | Selection and application of static failure theories |
| **LO5** | Stresses in pressure vessels, press fits, bolts, and bolted joints |
| **LO6** | Buckling predictions for statically loaded compression members |
| **LO7** | Use of commercial FEA software for simple structures/components |
| **LO8** | BYU ME structured problem-solving technique on real problems |
| **LO9** | Independent application of machine design to real-world problems (lifelong learning) |

Most everyday-example sections also feed **LO8** and **LO9** implicitly:
moving from a physical artifact to a free-body diagram, choosing
assumptions, and writing up the analysis *is* structured problem solving
applied to a real-world problem.

---

## Table of contents

1. [Free-body and shear-moment diagrams](#1-free-body-and-shear-moment-diagrams), **LO1**
2. [Stress, strain, and deflection](#2-stress-strain-and-deflection), **LO3**
3. [Static failure theories (ductile vs. brittle)](#3-static-failure-theories-ductile-vs-brittle), **LO4**
4. [Fatigue failure and stress concentrations](#4-fatigue-failure-and-stress-concentrations), **LO2**
5. [Buckling of slender compression members](#5-buckling-of-slender-compression-members), **LO6**
6. [Pressure vessels (thin-walled)](#6-pressure-vessels-thin-walled), **LO5**
7. [Press fits and interference fits](#7-press-fits-and-interference-fits), **LO5**
8. [Shafts, keys, and keyways](#8-shafts-keys-and-keyways), **LO1, LO2, LO5**
9. [Bolted and threaded fasteners (preload)](#9-bolted-and-threaded-fasteners-preload), **LO5**
10. [Welded, brazed, and adhesive joints](#10-welded-brazed-and-adhesive-joints), **LO2, LO4**
11. [Springs (helical, leaf, Belleville)](#11-springs-helical-leaf-belleville), **LO2, LO3**
12. [Rolling-element and journal bearings](#12-rolling-element-and-journal-bearings), **LO9**
13. [Gears and gear trains](#13-gears-and-gear-trains), **LO2, LO9**
14. [Clutches, brakes, and flywheels](#14-clutches-brakes-and-flywheels), **LO9**
15. [Power transmission (belts, chains, couplings)](#15-power-transmission-belts-chains-couplings), **LO9**
16. [Curved beams (sharply curved members)](#16-curved-beams-sharply-curved-members), **LO5 extension**, supporting **LO2, LO4**
17. [Field-lab challenges](#field-lab-challenges)
18. [Bringing it home: structured problem solving in the wild (LO8 & LO9)](#bringing-it-home-structured-problem-solving-in-the-wild-lo8--lo9)
19. [References and further reading](#references-and-further-reading)

---

## 1. Free-body and shear-moment diagrams

> *Learning outcomes:* **LO1** (FBDs, shear/moment diagrams), and a
> foundation for almost every other section.

Almost every analysis in ME EN 372 starts with a free-body diagram (FBD).
The hardest part is rarely the algebra, it's deciding *what to include,
what to idealize, and what each support actually does*. Train your eye in
the wild and class problems become much easier.

**Where you see it**

- **Heavy tray carried by a waiter**, point loads at the hands, distributed
  load from the dishes ([Chen 2019][refs]).
- **5-lb grocery bag held in an outstretched arm**, biceps + shoulder
  reaction balancing a long lever arm; rotate your arm and *feel* the
  moment change ([Giancaspro 2019][refs]).
- **Backpack with hip belt + shoulder straps**, multiple supports; ask
  whether more load transfers through the hips or the shoulders
  ([Chen 2019][refs]).
- **Wall-mounted shelf, coat rack, or TV bracket**, cantilever beam with
  a fixed support at the wall.
- **Ladder leaning on a wall**, pin (floor with friction) + roller (wall).
  The wall is a roller only under the **smooth-wall idealization**. A real
  wall exerts friction too, which is why the usual textbook ladder problem
  says so explicitly. Include friction at both contacts and the problem
  becomes statically indeterminate, which is itself worth noticing.
- **Scaffold plank, two sawhorses, person walking across**, moving point
  load on a simply supported beam.
- **Bike top-tube while you sit on the saddle**, frame as a triangulated
  truss/frame; pin at headtube, complex reactions at BB and dropouts.
- **Rock-climbing cam wedged in a crack**, contact normal forces and
  friction at angled rock faces ([Chen 2019][refs]).
- **Adjustable beam-bending demo kit** in a teaching lab
  ([Pickel 2016][refs]), the classroom analog that mirrors all of these.
- **A public sculpture holding a metro train.** Just after midnight on
  November 2, 2020, an empty Rotterdam Metro train ran through the buffer
  stop at De Akkers station in Spijkenisse and came to rest with its lead
  car on a whale-tail sculpture, about 10 m above a ditch. The driver was
  unhurt. See the
  [photograph](https://commons.wikimedia.org/wiki/File%3AGestrande_metro_Spijkenisse_Walvisstaart_3-11-2020.png).

**What to notice**

- **Concentrated vs. distributed load**, a person standing on a plank
  is a point load; their body sprawled across a hammock is closer to
  distributed. Distributed loads produce nonzero-slope shear and
  parabolic moment, not just jumps ([Le 2018][refs]).
- **Applied couples (pure moments)**, two people pulling on opposite
  table legs spin it with no net translation; that's a couple
  ([Giancaspro 2019][refs]).
- **What a connection actually prevents**, a hinge resists translation
  but allows rotation (no moment reaction); a welded or bolted bracket
  resists rotation too (moment reaction). Fixed joints are easy to
  *visually miss* and are the #1 source of missing reactions on student
  FBDs ([Johnson-Glauch 2019][refs]; [Davishahl 2020][refs]).
- **Where the moment is largest**, at a fixed end (cantilever root) or
  wherever shear crosses zero. Bring this rule to every observation.
- **A structure surviving is not the same as a structure being adequate.**
  The Spijkenisse sculpture is reinforced polyester, was installed in 2002
  as art, and its designer, Maarten Struijs, said afterwards that it was
  never intended to arrest a train. Two facts explain the outcome better
  than luck does: the train weighed about 50 tonnes but only about 5 of
  those tonnes came onto the sculpture, because the rest of the train was
  still supported by the viaduct behind it. Read the photograph as a
  free-body diagram and the second support is visible. Getting the load
  path right is what separates "it held" from "it was strong enough",
  and only one of those two is a design argument.

**Concepts & equations**

- ΣF = 0, ΣM = 0 (2D and 3D statics).
- dV/dx = −w(x);  dM/dx = V(x);  ΔM = ∫ V dx (area-under-shear rule).
- Concentrated force → jump in V; concentrated couple → jump in M;
  uniform distributed load → linear V, parabolic M ([Le 2018][refs]).
- Internal-section method (cut, draw, equilibrate one side).

**Spot-it prompts**

- Stand at a wall-mounted bookshelf. Sketch its FBD on your phone.
  Where is the largest bending moment in each bracket? Where would you
  add a gusset?
- Watch someone climb a ladder. The free-body of the ladder is mostly
  steady, but the *internal* shear and moment migrate as their weight
  moves up. Sketch the SFD/BMD for the ladder rail at the moment they
  reach the halfway mark.
- Lift a textbook with your arm fully extended, then bend your elbow
  to 90°. The bag weight didn't change, but the moment about your
  shoulder did. Explain it with a perpendicular-distance argument
  ([Giancaspro 2019][refs]).
- Open the [Spijkenisse photograph](https://commons.wikimedia.org/wiki/File%3AGestrande_metro_Spijkenisse_Walvisstaart_3-11-2020.png)
  and draw the free-body
  diagram of the derailed train as it hangs: the sculpture contact, the
  rail contact still on the viaduct, and the weight at the center of
  mass. Solve for the share of the 50 tonnes carried at each contact and
  compare with the reported 5 tonnes. Then list the load cases a designer
  would have to write down before anyone could claim the sculpture is
  rated to do this on purpose.

---

## 2. Stress, strain, and deflection

> *Learning outcomes:* **LO3** (deflection under combined loading), with
> ties to **LO1**.

**Where you see it**

- A diving board flexing under your weight (cantilever bending).
- The rubber/foam grip handle squishing when you tighten your hand (axial &
  bearing stress).
- A bookshelf sagging in the middle after a year of textbooks (simply-
  supported beam deflection, creep).
- The thin metal "tongue" of a tape measure that folds over when you extend
  it too far horizontally. It is a cantilever under its own weight, and the
  fold happens when the curved cross-section flattens and loses its section
  modulus, so this is thin-walled local instability rather than Euler
  column buckling. See §5 for why the distinction matters.
- A backpack strap stretching slightly when fully loaded (tension, modulus).

**What to notice**

- Where the **maximum deflection** occurs (usually mid-span for simply-
  supported beams, free end for cantilevers).
- Whether the load is **point, distributed, or moving** (a person walking on
  a diving board moves the load).
- Where things look **thicker on purpose**, that's where the designer
  anticipated higher stress (e.g., the diving board is tapered).

**Concepts & equations**

- σ = Mc/I (bending), σ = P/A (axial), τ = Tr/J (torsion).
- δ = PL³/3EI for a cantilever tip, 5wL⁴/384EI for a uniformly-loaded
  simply-supported beam.
- Slenderness ratio L/r and Euler buckling P_cr = π²EI/(KL)².

**Spot-it prompts**

- Estimate I for the cross-section of the diving board. Why is it taller
  than it is wide?
- Find a ladder. Why are the rungs round but the side rails I- or
  C-shaped? Tie this to maximizing I about the loading axis with minimum
  weight.

---

## 3. Static failure theories (ductile vs. brittle)

> *Learning outcomes:* **LO4** (selecting and applying static failure theories).

**Where you see it**

- A bent (but not broken) coat hanger, ductile yielding of low-carbon
  steel.
- A shattered ceramic coffee mug, brittle fracture; pieces fit back
  together with almost no permanent deformation.
- A plastic fork that turns white at the bend before snapping, crazing /
  yielding in a polymer.
- A bicycle aluminum handlebar that "pretzeled" in a crash without breaking
  (ductile) vs. a carbon-fiber bar that shatters (brittle/composite).
- A bent fender vs. a cracked headlight housing in a parking-lot scrape.

**What to notice**

- **Permanent deformation before failure** → ductile → use Maximum Shear
  Stress (Tresca) or Distortion-Energy (von Mises) theory.
- **Little/no deformation, pieces still fit** → brittle → use Maximum
  Normal Stress (Rankine) or modified-Mohr theory.
- **Fracture surface texture**: ductile shows a "cup-and-cone" shear lip,
  brittle shows a flat, granular, or fibrous (composite) face.

**Concepts & equations**

- von Mises: σ' = √(σ₁² − σ₁σ₂ + σ₂²); factor of safety n = S_y/σ'.
- Tresca: τ_max = (σ_max − σ_min)/2 ≤ S_y/2n.
- Mohr's circle for principal stresses.

**Spot-it prompts**

- Next time something breaks at home, hold the two pieces together. If
  they're a perfect match → brittle. If they're warped → ductile. Predict
  which failure criterion the designer would have used.

---

## 4. Fatigue failure and stress concentrations

> *Learning outcomes:* **LO2** (combined static & fatigue stress and life
> prediction).

This is the one machine designers most fear, because it happens **far below
yield** after enough cycles, and it almost always starts at a geometric
notch.

**Where you see it**

- A paperclip you bend back and forth, which breaks after a handful of
  cycles even though one bend does not hurt it (low-cycle fatigue). Your
  own count will land somewhere in the low tens, but there is no fixed
  number: it depends on how far you bend it, how tight the bend radius
  is, the clip's alloy and prior working, and whether you count a bend
  or a bend-and-return as one cycle. Define one full cycle before you
  start counting, then compare the spread across a group rather than
  quoting a range as if it were a property of paperclips.
- The threaded shank of a bike-stem bolt or wheel lug nut, first engaged
  thread is a classic crack initiation site.
- A bicycle suspension fork or shock body near the crown press-fit
  ([Shelton 2004][refs]).
- The root fillet of a gear tooth (bike hub star-ratchet, blender drive
  gear), ([Mackin 2013][refs]).
- A weld toe on a trailer frame, bike frame, or steel railing, beach-mark
  patterns on broken pieces in a junkyard.
- A keyway corner on a motor shaft or coupling.

**What to notice**

- **Stress raisers**: holes, sharp corners, threads, keyways, scratches,
  corrosion pits, weld toes, and section changes ([Khoshaba 2006][refs];
  [Moraitis 2014][refs]).
- **Three macroscopic regions on a fatigue fracture**: a smooth initiation
  zone, a propagation zone marked by "beach marks" (clam-shell patterns),
  and a rough final-overload zone ([Li 2016][refs]; [Benac 2007][refs]).
- **Ratchet marks** radiating from multiple origins on a thread or fillet.

**Concepts & equations**

- S-N (Wöhler) diagram; endurance limit S_e for steels (≈ 0.5 S_ut for
  S_ut ≤ 200 ksi).
- K_t (geometric stress concentration), q (notch sensitivity), and
  K_f = 1 + q(K_t − 1) ([Serri][refs]).
- Mean-stress corrections: Goodman, Gerber, Soderberg.
- Marin modifying factors k_a, k_b, k_c, k_d, k_e, k_f.

**Spot-it prompts**

- Fastener audit: pull a few used bolts from a bike or car. Find the first
  engaged thread and the head-to-shank fillet, those are the most likely
  crack origins ([Benac 2007][refs]).
- Walk by a welded steel railing on campus. Identify every weld toe, those
  are notches that knock the endurance limit down.

---

## 5. Buckling of slender compression members

> *Learning outcomes:* **LO6** (buckling predictions for statically loaded
> compression members).

Long, slender compression members fail by *instability* at stresses far
below yield. Once you see your first buckling failure, you start spotting
the geometry everywhere.

**Where you see it**

- **Plastic coffee stirrer** between thumb and finger, push axially and
  it bows sideways well before crushing ([Johnson 2017][refs]).
- **A single sheet of printer paper** compressed end-to-end, wrinkles
  almost immediately because out-of-plane bending stiffness is tiny
  ([Gordon 1978][refs]).
- **Tape-measure tongue** extended horizontally, eventually collapses
  into a fold. Worth watching, but do not file it under Euler buckling:
  the blade is in bending under its own weight, not axial compression,
  and what fails is the curved cross-section flattening out until the
  section modulus collapses and the blade snaps through. It belongs with
  thin-walled local instability, and it is a good reminder that
  "it buckled" names a family of mechanisms, not one equation.
- **Cold-formed steel drywall studs** and **strut channel (Unistrut)**, 
  open thin-walled sections that show *local*, *distortional*, and
  *global* (Euler) buckling depending on length and load
  ([Schafer 2002][refs]).
- **Aluminum can stood on end**, small axial load, then a sudden
  collapse mode (a thin-shell buckling cousin).
- **Soda straws, drinking-straw architecture, plant stems, fishing rods,
  pole-vault poles, ski poles**, all play with the slenderness ratio.
- **Oars, masts, bows, baseball bats**, slender wood members; check the
  compression face for *creases* after heavy use, a buckling-precursor
  signature ([Gordon 1978][refs]).
- **The web of an I-beam** at a support point of a heavily loaded
  flatbed trailer, local web buckling.

**What to notice**

- **Slenderness ratio** L/r dictates whether you fail by yielding or by
  buckling.
- **Mode shape**, a single half-wave (pinned-pinned), an S-shape
  (fixed-fixed), or a quarter-wave (fixed-free cantilever); the boundary
  conditions are visible in how the member is held.
- **Thin-walled members exhibit multiple competing modes**, local
  plate wrinkling vs. whole-member bowing ([Schafer 2002][refs]).
- **Buckling is often elastic and recoverable** for slender plastic/metal
  rods at small overloads, useful for demos, dangerous when relied on
  in service.

**Concepts & equations**

- Euler: P_cr = π² E I / (K L)². K is the effective-length factor, and the
  values 1.0 pinned-pinned, 0.5 fixed-fixed, 2.0 fixed-free and 0.7
  fixed-pinned are **theoretical ideal-end-condition values**. Real joints
  are never ideal, so design codes use larger recommended values (for
  example 0.65 rather than 0.5 for fixed-fixed).
- Slenderness ratio λ = K L / r, where r = sqrt(I/A) is the radius of
  gyration. λ is dimensionless.
- **Transition slenderness** is a slenderness, so it is a number on the λ
  axis, not a stress:

  $C_c = \sqrt{2 \pi^2 E / S_y}$.

  Columns with λ > C_c are Euler columns; columns with λ < C_c are
  intermediate and use Johnson. At λ = C_c both curves give the same
  critical *stress*, σ_cr = S_y / 2, which is where the older wording in
  this file went wrong: S_y/2 is the stress at the transition, not the
  transition slenderness itself. For steel with E = 200 GPa and
  S_y = 250 MPa, C_c = sqrt(2 π² × 200 000 / 250) = 126.
- Johnson formula for intermediate columns, written so that it evaluates
  correctly left to right with the parentheses shown:

  P_cr / A = S_y − ( (S_y / (2 π)) × (K L / r) )² / E.

  Both terms are stresses, so check that before you trust a number: if
  your second term is not in the same units as S_y, you have dropped a
  factor.

**Spot-it prompts**

- Stand a soda straw vertically on a kitchen scale, hold it at both ends
  so the ends are as close to pinned as you can manage, and press down
  slowly while watching the display. The reading at the instant it bows
  sideways is P_cr. A straw buckles in the range of tens of grams, so a
  0.1 g kitchen scale resolves it and a bathroom scale does not: check
  that before you start, because that check is the point of the exercise.
  Measure L with a ruler and the outer and inner diameters with calipers,
  compute I = π(D⁴ − d⁴)/64, and back out E = P_cr (K L)² / (π² I).
  Expect scatter. Straw wall thickness varies, your ends are not truly
  pinned, and E from a single buckling test is a rough estimate, not a
  material property you can quote.
- Find a piece of strut channel (Unistrut) used to hang ductwork, and
  **look at it rather than loading it**: it is stiff enough that any
  hand test tells you nothing, and stiff enough to hurt when it lets go.
  Why does it have *open* slots instead of being a solid bar? (Hint: it
  isn't only weight.) Predict whether long unsupported lengths fail by
  local, distortional, or global buckling, and say which measurement
  would settle it.

---

## 6. Pressure vessels (thin-walled)

> *Learning outcomes:* **LO5** (stresses in pressure vessels).
> **⚠ Safety note:** *observe only*, discarded, empty, or
> documented-failure examples. Never heat, puncture, or overload
> consumer pressure vessels for "demonstrations"; bottom-ejection and
> circumferential burst modes can be energetic
> ([Fox 2011][refs]; [Fox 2007][refs]).

**Where you see it**

- **Aerosol cans** (spray paint, cooking spray, deodorant), the most
  ubiquitous thin-walled, self-pressurized vessel
  ([Daehn 2004][refs]; [Belblidia 2013][refs]).
- **Soda and beer cans**, thin aluminum cylinders; carbonation supplies
  modest internal pressure that stiffens the wall (try crushing a full
  vs. empty can).
- **Camping propane / butane canisters**, geometry/material example
  only; *do not* experiment ([Belblidia 2013][refs]).
- **Bicycle inner tubes, basketballs, tires**, the rubber analog;
  thin-wall hoop stress dominates.
- **Espresso-machine boiler, pressure cooker, Instant Pot**, formal
  pressure vessels with relief valves; ask what failure mode the relief
  prevents.
- **Garden-hose nozzle attached to a high-pressure washer line**, burst
  hoses are a great teaching trophy (cut sample, of course).
- **Plumbing PEX expansion tank on a water heater**, a partially
  pressurized vessel sized to absorb thermal expansion.

**What to notice**

- **Hoop stress is twice the longitudinal stress** in a thin-walled
  cylinder, so cylinders almost always burst with a *longitudinal*
  split, not a circumferential one ([Daehn 2004][refs]).
- **End-dome behavior** is a separate problem, bulging, popping,
  buckling, or even "bottom ejection" in heated aerosols
  ([Fox 2011][refs]; [Fox 2007][refs]).
- **Welded or rolled seams** are the most likely leakage sites.
- **Corrosion thinning, dents, and pitting** locally raise hoop stress
  and reduce thickness, long-stored cans often show pinholes
  ([Daehn 2004][refs]).

**Concepts & equations**

- Thin-wall cylinder: σ_h = p r / t,  σ_long = p r / (2 t).
- Thin-wall sphere: σ = p r / (2 t) (both directions).
- Maximum-shear / von Mises check using σ_h, σ_long, and σ_r ≈ −p (or 0).
- Bursting pressure: p_burst ≈ S_ut · t / r. This is a **membrane
  upper bound only**, a first sanity check on the order of magnitude. It
  is not a design method, and there is no generic "use a factor of 4 to 8"
  rule that turns it into one. Real pressure-vessel design (ASME BPVC
  Section VIII for the common case) works from a material- and
  temperature-specific allowable stress, a joint efficiency for the weld,
  geometry rules for heads and nozzles, plus required inspection and a
  proof test. Cite the applicable code and its allowable stress rather
  than a factor.

**Spot-it prompts**

- **Do not go looking for a split aerosol can.** A discarded can can still
  hold propellant, and a split one has sharp edges and residue; gloves do
  not control either hazard, and this contradicts the section's own
  observe-only rule. Instead, work from an instructor-provided specimen
  that has been verified depressurized, or from published failure
  photographs. Either way, identify whether it split longitudinally
  (hoop-stress driven) or circumferentially (longitudinal-stress or
  fatigue at a necked-in section), and connect that to σ_h vs. σ_long.
- Squeeze an unopened soda can with your hands, almost impossible.
  Crack it open and try again, easy. The usual one-line explanation,
  "the pressure changes the principal-stress state", is only half of it:
  what you actually defeat when you crush the open can is *shell
  buckling*, and the internal pressure of the closed can stabilizes the
  wall against exactly that, by keeping the membrane in tension so small
  dents cannot grow. Explain it in those terms, and notice that a
  membrane-stress calculation alone would not have predicted it.

---

## 7. Press fits and interference fits

> *Learning outcomes:* **LO5** (stresses in press fits).

Press fits (a.k.a. interference, shrink, or force fits) join two
cylindrical parts by deliberately making the shaft slightly larger than
the hub bore. The resulting interface pressure transmits torque and
axial load without keys or fasteners, until edge effects, fretting, or
overload bite back.

**Where you see it**

- **Wheel-on-axle assemblies**, railroad wheels are classic; many
  bicycle, automotive, and shopping-cart wheels are press-fit onto
  spindles ([Croccolo 2022][refs]; [Karlsen 2019][refs]).
- **Bearings pressed into a hub or housing**, every skate, bike, or
  motor bearing seat. Which ring gets the interference is *not* fixed:
  the rule is that the ring seeing a **rotating load** gets the tight
  fit, because a loose ring under a rotating load creeps and wears its
  seat. On a rotating shaft with a steady radial load that is the inner
  ring; in a wheel hub, where the housing turns, it is the outer ring.
  Load magnitude, operating temperature, and housing material shift the
  recommendation further, which is why manufacturers publish fit tables
  ([SKF bearing-fit selection](https://www.skf.com/group/products/rolling-bearings/principles-of-rolling-bearing-selection/bearing-selection-process/bearing-interfaces/selecting-fits)).
  Skate wheels are a poor example to reason from: the polymer bore
  creeps and its tolerance is loose, so it is not a controlled
  interference fit even when it feels tight.
- **Gears, pulleys, sprockets, fan blades pressed onto a shaft**, look
  for the absence of keyways or fasteners.
- **Bushings hammered into a hole**, bronze or polymer bushings in
  pivot points (e.g., bike-suspension linkages, lawnmower wheels).
- **Steering-wheel hub on a steering column**.
- **Press-fit pins** in connecting-rod small ends and many planetary
  pinion shafts.

**What to notice**

- **Edge effects**, the interface pressure spikes at the *ends* of the
  fit; that's where micro-slip and fretting concentrate
  ([Booker 2020][refs]; [Croccolo 2022][refs]).
- **Fretting signatures** on disassembled parts: rust-colored debris
  (fretting corrosion in steels), polished wear bands, and pits or
  cavities near the contact edge that act as fatigue-crack
  initiators ([Karlsen 2019][refs]; [Paiardini 2022][refs]).
- **Cracks at ~0-45° to the surface** near the contact edge are a
  classic fretting-fatigue tell ([Paiardini 2022][refs]).
- **Hub material matters**, brittle hubs can crack during *assembly*
  if interference is too high ([Booker 2020][refs]).

**Concepts & equations**

**Say which interference you mean before you write anything down.**
Diametral interference δ_d is the difference in *diameters*; radial
interference δ_r is the difference in *radii*, and δ_d = 2 δ_r. Half the
factor-of-two errors in press-fit calculations, including one that lived in
this file until August 2026, come from mixing them. Everything below uses
**δ_d, the diametral interference**, and says so in every equation.

- **Interface pressure** is the Lamé thick-cylinder solution. It comes from
  a *compatibility* statement, not from multiplying two geometry factors
  together: the interference is taken up by the hub expanding outward and
  the shaft shrinking inward, so the two radial compliances **add**. For a
  hub (subscript o) on a shaft (subscript i) of the same engagement length,

  δ_d / 2 = p·R·{ (1/E_o)·[ (R_o² + R²)/(R_o² − R²) + ν_o ]
  + (1/E_i)·[ (R² + R_i²)/(R² − R_i²) − ν_i ] },

  where R is the nominal interface radius, R_i the shaft bore (0 for a
  solid shaft), and R_o the hub outer radius. This is Shigley Eq. 3-55
  written for diametral interference. Use it whenever the two parts are
  different materials.

- **Same material both sides** (E_o = E_i = E, ν_o = ν_i), which is the
  case worth memorizing, the Poisson terms cancel and it inverts to

  $p = \dfrac{E \delta_d}{4R} \cdot \dfrac{(R_o^2 - R^2)(R^2 - R_i^2)}{R^2 (R_o^2 - R_i^2)}$.

- **Solid shaft, same material** (R_i = 0), the simplest case:

  $p = \dfrac{E \delta_d}{4R}\left[1 - \left(\dfrac{R}{R_o}\right)^2\right]$.

  Note the **4**, not 2, when δ is diametral. If you prefer radial
  interference, the same result is p = (E · δ_r)/(2R)·[1 − (R/R_o)²].

  *Worked check.* A 20.000 mm steel shaft in a steel hub bored to
  19.975 mm, hub outside diameter 40 mm, E = 200 GPa. Then δ_d = 0.025 mm,
  R = 10 mm, R_o = 20 mm, so 1 − (10/20)² = 0.75 and
  p = (200 000 MPa × 0.025 mm)/(4 × 10 mm) × 0.75 = **93.75 MPa**.
  If your answer comes out near 188 MPa you have used the radial form with
  a diametral number.

- **Torque capacity** (slip-limited):
  $T_{max} = \pi \mu p D^2 L / 2$,
  where μ ≈ 0.05-0.15 (steel-on-steel, lubricated to dry),
  p = interface pressure from above, D = nominal interface diameter,
  L = engagement length.
- **Axial slip force**: F_max = π · μ · p · D · L (same symbols).
- **Assembly force** is not a fixed fraction of the slip force. It rises
  as engagement grows, it includes plastic deformation of the leading edge
  riding over the chamfer, and it depends on the chamfer angle, the surface
  finish, and the assembly speed. Lubrication *lowers* friction and so
  lowers the peak force; a version of this file that said the opposite was
  wrong. If you need a number, either take a press-force chart from a named
  fits handbook with its stated conditions, or measure it. Do not divide
  F_max by a rule-of-thumb factor.

**Spot-it prompts**

- Find a dead skateboard or inline-skate bearing. The outer race is a
  press fit; look for fretting marks on the wheel bore where the
  bearing seated. Estimate the interference based on bearing OD
  tolerance vs. wheel-bore tolerance.
- Read a wheel-on-axle case study from rolling-stock literature
  ([Croccolo 2022][refs]). Note where the cracks initiate. Predict the
  same site on the next press-fit shaft you see in a teardown.

---

## 8. Shafts, keys, and keyways

> *Learning outcomes:* **LO1** (FBDs, SFD/BMD on rotating members),
> **LO2** (combined static + fatigue at notches), **LO5** (where shafts
> meet press fits and keyways).

**Where you see it**

- The **pedal crank spindle** through your bicycle's bottom bracket, pure
  torsion plus bending from your weight.
- A **kitchen-mixer drive shaft** or **blender output shaft**, torsion
  plus the gear-mesh reaction load.
- The **drive axle** under a car (rotating bending if bent slightly out of
  true, plus torque).
- A **chainless shaft-drive bicycle** uses a literal shaft with bevel
  gears at each end ([Elkin 2021][refs]).

**What to notice**

- Almost every shaft has at least one **shoulder**, **keyway**, **snap-ring
  groove**, or **threaded end**, these are stress concentrators that
  control the design.
- The shaft diameter usually **steps up where bending moment is highest**
  (between bearings).
- **Some** shear keys and pins are deliberately sized to be the sacrificial
  element, so that an overload costs a key rather than a gearbox: a
  shear pin in an outboard propeller or a snowblower auger is the clear
  case. That is a design decision, not a general rule about keys. An
  ordinary drive key is sized against **shear across the key** and
  **bearing on its sides** to carry the rated torque, and the keyway it
  sits in is often what limits the *shaft's* fatigue strength. Do not
  assume a key is a fuse unless the drawing says so.

**Concepts & equations**

- Combined bending + torsion: σ_vm = √(σ_b² + 3τ_t²).
- DE-Goodman / ASME elliptic shaft design equations.
- Angle of twist θ = TL/(JG). The often-quoted "less than about 1° per
  foot" is a **rough screening heuristic** for general power-transmission
  shafting and is not tied to any standard ([Elkin 2021][refs]). It is the
  wrong limit for a shaft carrying gears (where twist becomes misalignment
  and tooth-load error), for an encoder or servo shaft (where twist is
  position error), for a long line shaft, and for anything with transient
  torque. Set the limit from the application: allowable misalignment,
  allowable lost motion, or a torsional natural frequency requirement.
- K_t for shoulder fillets and keyways (e.g., r/d charts in Shigley).

**Spot-it prompts**

- Look at the spindle of a hand-mixer or food processor when it's apart for
  cleaning. Find the shoulder where the bearing seats and the keyway/D-flat
  that drives the impeller. Sketch the shaft and label every stress raiser.

---

## 9. Bolted and threaded fasteners (preload)

> *Learning outcomes:* **LO5** (bolts and bolted joints; preload,
> stiffness, and external-load sharing).

**Where you see it**

- **Wheel lug nuts** on every car, the canonical preloaded bolt joint
  ([Varin 2017][refs]).
- **Bike stem and seatpost clamp bolts**, torque specs are printed right
  on them for a reason.
- The **cylinder-head bolts** on any engine (often torqued in a star
  pattern, sometimes "torque-to-yield").
- **IKEA furniture cam locks and bolts**, under-preloaded joints
  loosen, wobble, and eventually fail.
- **Pressure-cooker lid lugs / Instant Pot interlock**, preload prevents
  separation under internal pressure.

**What to notice**

- **Torque ≠ preload**. Roughly **90% of the torque you apply goes into
  friction**, under the head and in the threads, leaving about 10% to
  become bolt tension ([Nagurka 2013][refs]; [Varin 2017][refs]). That
  split is not a constant: it follows from the thread lead angle, the
  bearing-face diameter, and the two friction coefficients, and it is
  what the lumped factor K in T = K · d · F_i is hiding. Quote it as a
  typical value for dry steel fasteners of ordinary proportions, not as a
  property of bolts.
- **Re-torque after first use**: lug nuts on a new wheel, head bolts on a
  rebuilt engine. Why? Embedment relaxation, the microscopic flattening
  of contact high spots that costs preload without the fastener turning
  at all. Which is also why a mark on the bolt head cannot detect it.
- **Joint stiffness vs. bolt stiffness**, a stiffer joint (metal-on-metal,
  no gasket) sees almost none of the external load on the bolt.

**Concepts & equations**

- Torque-tension relation: T ≈ K · d · F_i  (K ≈ 0.2 for dry steel).
- Joint stiffness k_m vs. bolt stiffness k_b; load factor C = k_b/(k_b+k_m).
- Bolt load: F_b = F_i + C·P; joint load: F_m = F_i − (1−C)·P.
- Goodman fatigue analysis for cyclic external load on a preloaded bolt.

**Spot-it prompts**

- **Do not loosen and re-torque the stem or any other steering, brake, or
  seatpost bolt on a bike you ride.** An earlier version of this file
  suggested it. That was a bad prompt twice over: a stem clamp is a
  safety-critical joint and an unsupervised re-torque can leave it wrong,
  and a marker line across the bolt head only shows whether the bolt
  *rotated*. Embedment and preload loss happen with no rotation at all, so
  the line would not have measured what it claimed to measure.
- Do this instead, on the bench and with an instrument that reads the
  quantity you want: use the course bolted-joint demonstrator with an
  instrumented washer or load cell (Activity 5.2 in the hands-on catalog).
  Torque a bolt to a set value, read the actual preload, back out K from
  T = K · d · F_i, and see how far your measured K sits from the textbook
  0.2. Then loosen and repeat on the same bolt three times and watch K
  move. That is the real lesson, and it is the reason torque is a poor
  proxy for preload.
- Read a torque spec you already live with: a car wheel is typically 80 to
  100 ft-lb, a bike stem 5 N-m. Using T = K · d · F_i with K = 0.2, work
  out the preload each one is asking for, and then work out what fraction
  of the bolt's proof load that is. The answers are a useful shock.

---

## 10. Welded, brazed, and adhesive joints

> *Learning outcomes:* **LO2** (fatigue at weld toes), **LO4** (static
> failure of welds and adhesives).

**Where you see it**

- **Bike frames** (steel or aluminum), fillet welds at every tube
  intersection, often with reinforcing gussets.
- **Trailer frames, dumpsters, light poles**, long fillet and butt welds;
  cracks often start at weld toes ([Moraitis 2014][refs]).
- **Soldered/brazed copper plumbing joints**, capillary action, lap-shear
  loading.
- **Glued-up wooden furniture / bonded windshields**, adhesive joints in
  shear are much stronger than in peel.

**What to notice**

- The **weld toe** (where the weld meets the base metal) is the highest
  stress concentration, most fatigue cracks initiate there.
- **Undercut, porosity, and craters** at weld stops are defects you can
  actually see on a cheap repair.
- Welds are usually **stronger in shear loading along the throat** than in
  cross-tensile loading.

**Concepts & equations**

- Throat area A_throat = 0.707 · h · L for an equal-leg fillet.
- AWS / Eurocode S-N "weld categories", each detail has its own S-N curve
  ([Moraitis 2014][refs]).
- Hot-spot stress vs. nominal stress vs. notch stress.

**Spot-it prompts**

- Walk past a chain-link fence post or a metal park bench. Identify every
  weld. Where would you bet a crack starts after 20 years of use?

---

## 11. Springs (helical, leaf, Belleville)

> *Learning outcomes:* **LO2** (helical-spring fatigue), **LO3**
> (force-deflection / energy storage).

**Where you see it**

- **Pen spring** (compression), **clothespin spring** (torsion),
  **mousetrap** (torsion).
- **Pogo stick**, a textbook compression spring storing/returning energy
  ([Kelley 2011][refs]).
- **Car suspension coil springs**, **valve springs** in an engine. A valve
  spring is the classic above-10⁸-cycle part, which is why its design is
  an endurance-limit problem rather than a finite-life one
  ([Kobelev 2021][refs]; [Ikpe 2017][refs]). Count its cycles carefully:
  in a **four-stroke** engine each valve opens once per **two** crank
  revolutions, so the cycle rate is half the engine speed, not equal to it.
- **Playground spring rider**, a giant helical compression spring
  ([Kelley 2011][refs]).
- **Mattress innersprings**, thousands of helical springs in parallel.
- **Belleville (disc) springs** under the cap of a thermos or in a bolt
  preload application.
- **Leaf springs** under pickup-truck beds and trailers.
- **Torsion-bar suspension**, used on Chrysler cars including the Dodge
  Dart, and still common on trucks and on armored vehicles. A straight
  bar is anchored to the frame at one end and to the control arm at the
  other, so wheel travel twists it along its length. The bar is a spring
  whose stiffness you compute with the torsion formulas from section 8
  rather than the helical-coil formula above. Torsion bars also show up
  where you may not think of them as springs: an anti-roll (sway) bar is
  a torsion bar loaded only when the two wheels move differently, and a
  spring-loaded garage door counterbalance is a torsion spring sized to
  carry nearly all of the door weight.

**What to notice**

- Spring **rate** = slope of the F-vs-δ curve. Two springs in series → 1/k
  adds; in parallel → k adds.
- **Solid length** = N · d; design free length avoids solid-stack at max
  load.
- **Wahl factor K_W** corrects for curvature in helical springs, the
  inner fiber sees the highest shear.
- **A torsion bar stores energy in pure torsion, not in bending.** Its
  rate depends on the fourth power of the bar diameter and inversely on
  its length, so a longer bar of the same diameter gives a softer ride.
  That is why torsion bars are run lengthwise under the floor: length is
  the cheap way to buy compliance without losing strength.

**Concepts & equations**

- k = Gd⁴/(8 D³ N_a) for a helical compression spring.
- τ = K_W · 8FD/(πd³).
- Torsion bar: angular rate k_θ = T/θ = GJ/L, with J = πd⁴/32 for a solid
  round bar and maximum shear stress τ = Tr/J at the surface. First yield
  in the bar sets the usable wheel travel, so the design question is the
  twist angle at which τ reaches the shear yield strength.
- Fatigue: alternating shear vs. mean shear, with Zimmerli or
  Sines-modified Goodman.

**Spot-it prompts**

- Click a retractable pen 100 times, then estimate the cycles a car valve
  spring sees in a 200,000-mile life. Do it in two steps and write your
  assumptions down, because the answer is entirely assumption-driven.

  *Cycle rate.* Four-stroke, so N_cycles = (rpm / 2) × 60 per hour. At a
  6,000 rpm redline that is 180,000 cycles/h, not 360,000. At that rate
  10⁸ cycles arrives after 556 hours, which is why the redline number is
  the wrong one to design against on its own.

  *Duty cycle.* 200,000 miles is a distance, not a time, so you have to
  assume a speed and an engine speed. Take an average 40 mph and an
  average 2,000 rpm: that is 5,000 hours of running at 60,000 cycles/h,
  giving about **3 × 10⁸ cycles**. Change the averages and the answer
  moves by a factor of several, which is the real lesson. State the
  assumed duty cycle whenever you convert a mileage into a fatigue life.
- Look under a torsion-bar vehicle, or find a photograph of a Dodge Dart
  front suspension, and follow the bar from the control arm back to its
  frame anchor. Measure or estimate its diameter and length, then compute
  the twist angle at which the surface shear stress first reaches yield.
  For the strength, use S_y = 1,200 MPa as an **assumed classroom value**
  for a quenched-and-tempered alloy spring steel of the SAE 5160 or 9260
  class, and S_sy = 0.577 S_y ≈ 690 MPa from the distortion-energy
  criterion. That is a teaching number, not a datasheet number: spring
  steel yield swings by roughly a factor of two across tempers, so for
  anything real, name the grade and the heat treatment and take the value
  from Shigley Table A-11 or the supplier's certificate. Convert the
  twist angle into vertical wheel travel using the control-arm length,
  and decide whether the suspension runs out of bar or runs out of bump
  stop first.

---

## 12. Rolling-element and journal bearings

> *Learning outcomes:* **LO9** (real-world life-rating selection;
> independent application of catalog data to a household appliance).

**Where you see it**

- **Skateboard / inline-skate wheel bearings** (deep-groove ball, ABEC
  rated), pop the dust shield off a junk one to see the cage and balls.
- **Bicycle wheel hubs**, many are "cup-and-cone" with loose balls and
  adjustable preload ([Redfield 2013][refs]).
- **Washing-machine drum shaft**, deep-groove ball bearings sized for
  combined radial + axial load and a target L₁₀ life
  ([Odesola 2010][refs]).
- **Lazy-Susan turntable**, a thrust ball bearing carrying axial load.
- **Ceiling-fan motor**, usually sleeve (journal) bearings, hence the
  faint hum.
- **Door hinges**, plain bearings; squeak = lubrication failure.

**What to notice**

- **Bearing noise** is diagnostic, a "rumble" or "growl" on a dry
  skateboard bearing is the start of spalling.
- **Seals / shields** keep grease in and dirt out; their absence in a
  cup-and-cone hub is why you re-pack every season.
- **Which ring is the tight fit follows the rotating load**, not a fixed
  rule. On a rotating shaft with a steady radial load the inner ring is
  the tight one (shaft tolerance classes k, m, n) and the outer ring is
  looser (housing classes H, J, K); in a wheel hub, where the housing
  turns, it is the other way round. See §7.

**Concepts & equations**

- L₁₀ = (C/P)^a · 10⁶ revolutions, with a = 3 for ball, 10/3 for roller.
  C is the catalog basic dynamic load rating and P the equivalent
  dynamic load, both in the same force units. L₁₀ is a **rolling-contact
  fatigue** rating: the life 90% of a population exceeds. It says nothing
  about friction.
- Equivalent dynamic load P = X·F_r + Y·F_a.
- Petroff's equation for journal bearings, Sommerfeld number, Reynolds.

**Spot-it prompts**

- Spin a skateboard wheel and count the seconds until it stops. Re-lube
  it and repeat. What changed is **drag torque**, a friction and seal
  property, and it is the thing you feel when a bearing is dry or
  over-greased. Do not call this an L₁₀ measurement: fatigue life and drag
  torque are different quantities, and a bearing can be silky and still
  be near the end of its rated life.
- Then do the L₁₀ calculation properly on a bearing that has a catalog
  entry. Take a washing-machine drum bearing (its number is stamped on
  the outer ring), look up C from the manufacturer's catalog, estimate the
  radial load from drum and wet-load mass, compute P, and read off the
  life in revolutions. Convert to hours at the spin speed, then to years
  at your own laundry habit, and compare with when these machines actually
  fail.

---

## 13. Gears and gear trains

> *Learning outcomes:* **LO2** (tooth-root bending fatigue, AGMA),
> **LO9** (independent application, reverse-engineering ratios in the
> wild).

**Where you see it**

- **Bicycle drivetrain**, the cassette + chainring is a chain-and-sprocket
  ratio, but rear hubs contain real planetary gear trains (3-speed
  internal hubs are textbook epicyclic gearing).
- **Egg-beater / hand drill / pencil sharpener**, bevel gears change axis
  by 90°.
- **Car differential**, bevel + planetary; allows wheels to rotate at
  different speeds in a turn.
- **Analog wall clock**, compound spur gear train with carefully chosen
  tooth counts (60:1, 12:1).
- **HVAC vent actuator**, a tiny plastic spur gear train counts teeth that
  you can actually count ([Nagurka 2013][refs]).
- **Playground merry-go-round generator concept**, driveshaft into a
  helical gearbox ([Khan 2017][refs]).
- **KitchenAid mixer planetary head**, the iconic "planet" wobble of the
  beater is true epicyclic motion.

**What to notice**

- **Tooth count ratio = inverse speed ratio**, exactly, because it is
  kinematics. The **torque** ratio is only equal to it for a lossless
  mesh: in reality T_out/T_in = η · N_out/N_in, and η is roughly 0.97 to
  0.99 per spur or helical stage but can fall below 0.5 for a worm.
  Compound a few stages and the difference stops being a rounding error.
- **Helical gears** are quieter than spur. **Worm** gears give big
  reductions in one stage, and are self-locking only when the lead angle
  is small enough relative to the friction angle. Self-locking is a
  design result, not a property of worms, and a self-locking pair under
  vibration can still back-drive.
- **Backlash** = the small play you feel when you reverse a hand drill.

**Concepts & equations**

- ω_in/ω_out = N_out/N_in (single mesh); compound ratios multiply.
- Lewis bending equation for tooth root stress; AGMA bending & pitting
  (contact) fatigue.
- Planetary kinematics: ω_s + ω_r·(N_r/N_s) = ω_c·(1 + N_r/N_s).

**Spot-it prompts**

- Open a non-working analog clock from a thrift store. Count teeth on each
  gear and back out the overall reduction from the motor to the
  second/minute/hour hands.

---

## 14. Clutches, brakes, and flywheels

> *Learning outcomes:* **LO9** (real-world energy-dissipation and
> energy-storage problems; independent application).

**Where you see it**

- **Car disc brakes**, caliper-actuated friction pads on a cast-iron
  rotor. This is a heat-dissipation problem: the whole kinetic energy of
  the car has to leave through two pads and a rotor of a few kilograms.
  (Rotors do glow, but that takes sustained racing or heavy-truck braking.
  It is not something to expect on an ordinary mountain descent, so do not
  treat its absence as evidence that nothing is happening.)
- **Bicycle rim or disc brakes**, same physics at lower energy.
- **Manual-transmission car clutch**, dry plate clutch; the "bite point"
  is partial slip producing heat.
- **Drill press / table saw** safety brake / **e-bike regen brake**.
- **Pottery wheel or potter's flywheel**, energy storage smooths kicking
  inputs.
- **Yo-yo at the end of its string**, friction clutch (slip) lets it
  "sleep."

**What to notice**

- Friction surfaces **wear**, **glaze**, and **fade with temperature**,
  but "fade" covers several distinct mechanisms and the symptoms differ.
  Keep them apart:
  - **Pad fade**, the friction coefficient of the pad material drops as
    it gets hot. The pedal stays firm and the car stops worse. This is
    the one that belongs with μ in the friction-torque equation.
  - **Brake-fluid vapor lock**, hot fluid boils in the caliper and the
    pedal goes long and spongy because you are now compressing vapor.
    Nothing to do with μ.
  - **Green fade / outgassing**, new pads release gas that lifts the pad
    off the rotor. Wears off after bedding in.
  - **Glazing and wear**, slow changes in the surface, not a
    temperature-of-the-moment effect.
  A spongy pedal is usually the fluid, not the pad, so the symptom
  points at the mechanism if you have made the distinction first.
- Flywheels **store kinetic energy ∝ Iω²**; doubling speed quadruples
  storage.

**Concepts & equations**

- Friction torque T = μ·N·r_m (uniform pressure or uniform wear models).
- Energy dissipation Q = ½ I (ω₁² − ω₂²) = ∫ T·dθ.
- Coefficient of fluctuation C_s = (ω_max − ω_min)/ω_avg for flywheel
  sizing.

**Spot-it prompts**

- **Never touch a brake rotor to check its temperature**, on a bike or a
  car. A rotor after a descent reaches temperatures that burn skin on
  contact, and "wait a few minutes" is not a temperature criterion.
  Shimano's own service manual tells riders not to touch a rotor after
  dismounting
  ([DM-BR0009](https://si.shimano.com/en/pdfs/dm/BR0009/DM-BR0009-02-ENG.pdf)).
  Measure it without contact instead: stop somewhere safe and point an
  infrared thermometer at the rotor face from a foot away.
- Then do the energy balance as a prediction, before you look at the
  reading. Estimate the kinetic energy you dissipated, ½mv², for you and
  the bike. Weigh or estimate the rotor mass m_r, take cast iron at
  c ≈ 460 J/(kg·K) or a stainless bike rotor at c ≈ 500 J/(kg·K), and
  predict ΔT = Q/(m_r c) on the assumption that all the heat lands in the
  rotor and none escapes. That assumption is deliberately wrong, so your
  predicted rise will overshoot the measurement. The gap between the two
  is the pads, the hub, the air, and the time you took, and quantifying
  that gap is the actual exercise.

---

## 15. Power transmission (belts, chains, couplings)

> *Learning outcomes:* **LO9** (independent application of capstan and
> chain-drive theory to everyday machines).

**Where you see it**

- **Bicycle chain**, roller chain on sprockets (think pitch, wrap angle).
- **Car serpentine belt**, V-ribbed belt around alternator, A/C
  compressor, water pump.
- **Treadmill drive belt**, **vacuum-cleaner belt**, **garage-door belt or
  chain**.
- **Lawn-mower blade clutch / PTO coupling**.
- **Universal joint (U-joint)** under a rear-drive truck, handles shaft
  misalignment.

**What to notice**

- **Tension side vs. slack side** of a belt or chain, the slack side
  defines how much wrap and friction you get.
- A **worn chain "stretches"** because pin/bushing wear, not the metal
  itself elongating. Chain-checker tools quantify this.
- **Couplings** trade off torque capacity, misalignment tolerance, and
  damping, flexible jaw vs. Oldham vs. universal.

**Concepts & equations**

- T₁/T₂ = e^(μθ) for a flat belt (capstan / Eytelwein).
- Chain power rating depends on pitch, sprocket size, and speed
  (catastrophic at high rpm due to "chordal action").
- Coupling torque and parallel/angular misalignment limits.

**Spot-it prompts**

- Pop the hood of any car and trace the serpentine belt path. Find the
  tensioner. Why is it spring-loaded?

---

## 16. Curved beams (sharply curved members)

> *Learning outcomes:* **LO5 extension** (curved beams), supporting **LO2** (stress analysis
> at the critical inner fiber) and **LO4** (static-failure tie-in).

When a member's centroidal axis is *sharply curved*, crane hooks, C-clamp
frames, carabiners, the straight-beam formula σ = Mc/I quietly stops being
safe. **The neutral axis shifts from the centroid toward the center of
curvature**, the stress distribution across the section becomes hyperbolic,
and the inner fiber sees noticeably *more* stress than straight-beam bending
predicts (Shigley [Ch. 3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/120[data-uuid-14a05948c766434991e806e48c21f5e5]!/4), curved-beam section). Designers respond by piling
material at the inside of the curve, a feature you can see with the naked
eye once you know it's there.

**Where you see it**

- **C-clamp frame**, trace the C-shaped frame's cross-section around the
  curve: it is thickest at the *inside* of the curve, and the section is
  often T- or I-shaped with the wide flange facing the screw. That's the
  designer feeding material to the amplified inner-fiber stress that
  σ = Mc/I would have underestimated. The bench-vise C-frame plays the
  same game at a larger scale.
- **Crane / lifting hook**, the classic curved-beam member. The critical
  section is the "saddle" (the horizontal cut through the bowl of the
  hook), loaded in direct tension *plus* curved-beam bending; the inner
  radius is where the tensile stress peaks, which is why hooks crack, 
  and why inspectors look, at the inside of the hook, and why rigging
  standards retire a hook for any crack or throat-opening stretch
  ([Torres 2010][refs]). Notice the trapezoidal cross-section, deepest
  and widest at the inner radius.
- **Climbing carabiner**, a curved frame rather than a simple curved
  beam. Its highly curved end sections do put peak stress at the inner
  (gate-side) fiber, which is where fatigue and fracture analyses locate
  crack initiation ([Aliha 2015][refs]). The stamped gate-open rating is
  about a third of the gate-closed rating (Petzl's SPIRIT is marked 23 kN
  closed on the major axis and 8 kN open, so 8/23 = 0.35;
  [Petzl specification](https://www.petzl.com/US/en/Sport/Carabiners-and-quickdraws/SPIRIT)).
  Read that ratio as a **load-path** result, not as curved-beam stress
  alone: with the gate open the frame is no longer a closed loop, so the
  load runs through the spine as an opening C, and the frame bends as a
  whole. Curved-beam stress at the inner fiber is one term in that, and
  attributing the whole reduction to it overstates what the equation
  explains.

**What to notice**

- **The neutral axis is not at the centroid.** It shifts toward the
  center of curvature by the eccentricity e = r_c − r_n; all the "extra"
  stress shows up on the inner fiber.
- **Inner fiber > outer fiber.** The stress distribution is hyperbolic,
  not linear: σ_inner exceeds the Mc/I prediction, σ_outer is below it,
  and the imbalance grows as the curvature sharpens (smaller r/h).
- **Cross-sections lean inward on purpose**, trapezoids, T-sections, and
  I-sections with the heavy flange at the inner radius appear on hooks,
  clamps, and press frames precisely to feed the amplified inner-fiber
  stress.

**Concepts & equations**

- Neutral-axis radius: r_n = A / ∫(dA/r); eccentricity e = r_c − r_n
  (distance the neutral axis shifts toward the center of curvature).
- Curved-beam bending stress: σ = M y / [A e (r_n − y)], **where y is
  measured from the neutral axis and is positive pointing inward**, that
  is y = r_n − r. Get that sign backwards and the denominator changes
  sign with it. If you would rather not carry a convention, the same
  result written in terms of the radius r alone is unambiguous:

  $\sigma = \dfrac{M\,(r_n/r - 1)}{A e}$.

  Either form gives $\sigma_i = M c_i / (A e r_i)$ at the inner fiber and
  $\sigma_o = M c_o / (A e r_o)$ at the outer fiber, with $c_i = r_n - r_i$ and
  $c_o = r_o - r_n$.
- Hooks and clamp frames add direct tension at the critical section:
  $\sigma_{inner} = P/A + \dfrac{M c_i}{A e r_i}$.
- Straight-beam theory is an acceptable approximation only for *mildly*
  curved members (centroidal radius large compared with the section
  depth); sharply curved members need the hyperbolic distribution, 
  see the curved-beam section of Shigley Ch. 3 for the r/h guidance
  and tabulated section formulas.

**Spot-it prompts**

- Photograph a C-clamp end-on and sketch its cross-section at the back of
  the C. Which side has more material? Compute where r_n falls relative
  to the centroid and explain the flange placement.
- Find a shop crane, engine hoist, or tow hook. Locate the saddle
  section, mark where you'd expect a fatigue crack to start, and compare
  with the inner-radius fracture documented in [Torres 2010][refs].
- Look up your carabiner's stamped gate-closed vs. gate-open ratings.
  Sketch the load path in each case and explain why the open-gate curved
  spine is so much weaker ([Aliha 2015][refs]).

---

## Field-lab challenges

Pick one a week. Bring photos and a one-paragraph analysis to study group.

1. **Fastener audit.** Inspect 3 used bolts (bike, car, lab fixture).
   Identify the first engaged thread, head-to-shank fillet, and any
   visible damage. Predict failure mode ([Benac 2007][refs]).
2. **Keyway / shaft audit.** Visit a shop motor or pump. Photograph the
   keyway. Mark the expected fatigue crack initiation site
   ([Khoshaba 2006][refs]).
3. **Bicycle component case study.** Choose one component (fork, hub,
   crank, derailleur cage) and identify every stress concentrator and the
   dominant loading type ([Shelton 2004][refs];
   [Mackin 2013][refs]).
4. **Welded joint walk-through.** Find a welded bracket, bike frame, or
   trailer in a parking lot. Identify weld toes and predict crack
   locations ([Moraitis 2014][refs]).
5. **Spring-rate measurement.** Use a **helical compression spring** you
   can measure: a clicky pen spring is fine, or any hardware-store
   compression spring. Measure the wire diameter d and the coil outer
   diameter with calipers, get the mean coil diameter D = OD − d, count
   the *active* coils N_a (total coils minus the closed end coils, so
   usually two fewer), and take G = 79.3 GPa for music wire as a stated
   assumption. Compress it against a kitchen scale in steps, plot F vs.
   δ, take k as the slope, and compare with k = G d⁴ / (8 D³ N_a). The
   fourth power on d means a 5% caliper error on the wire is a 20% error
   in k, which is worth seeing.
   A **clothespin spring is a torsion spring**, not a compression spring:
   it stores energy by twisting its legs, and the compression formula
   does not apply to it at all. If you want to include one, treat it
   separately with the torsion-spring rate k_θ = M/θ and measure the
   angle. An extension spring needs its initial tension measured too, so
   its F-vs-δ line does not pass through the origin. Do not pool the
   three on one plot.
6. **Bearing teardown.** Pop the shield off a dead skate bearing. Count
   balls, measure the bore and OD, look up the L₁₀ rating, and back out
   the apparent loading.
7. **Gear ratio reverse-engineering.** Open a thrift-store clock or an old
   battery-drill chuck. Count teeth at every mesh, compute the overall
   ratio, and compare to the rated output speed.
8. **Brake-fade estimate.** On your next long bike descent, time a
   coast-to-stop and estimate the kinetic energy dissipated and the rotor
   temperature rise. Read the rotor with an infrared thermometer from a
   safe distance once you have stopped somewhere safe. **Do not touch the
   rotor**, before or after (see §14).
9. **Shelf or bracket FBD.** Photograph a wall-mounted shelf in your
   apartment. Sketch the FBD and SFD/BMD for one bracket. Predict where
   you would add a gusset and why ([Davishahl 2020][refs]).
10. **Aerosol-can forensics.** *Observation only, and from a specimen the
    instructor supplies or from published photographs.* **Do not search a
    recycling bin for a split can**: a discarded can can still hold
    propellant, and gloves control neither the pressure nor the residue.
    Working from a verified specimen or a photograph, decide whether the
    failure was a longitudinal (hoop-stress driven) split or a
    circumferential one, and compare with the cases in [Fox 2011][refs].
11. **Buckling demo.** Stand a coffee stirrer vertically **on a kitchen
    scale**, hold both ends so they are close to pinned, and press down
    slowly. The reading at the instant it bows is P_cr, and you need the
    scale because a fingertip gives you no number. A stirrer buckles in
    the tens of grams, so check that your scale resolves 0.1 g before you
    start. Measure L with a ruler and the section with calipers, compute
    I, and back out E = P_cr (K L)² / (π² I) using K = 1 for pinned ends;
    state K as an assumption, because your fingers are not a pin. Repeat
    with a soda straw. **Do not include strut channel**: it is far too
    stiff to load by hand, and its failure is a local or distortional
    mode rather than the Euler one this exercise is about
    ([Johnson 2017][refs]; [Schafer 2002][refs]).
12. **Press-fit teardown.** Examine the bore of a dead skate wheel where
    the bearing seated. Photograph any fretting marks or rust at the
    contact-edge region ([Croccolo 2022][refs]).

---

## Bringing it home: structured problem solving in the wild (LO8 & LO9)

Every observation above can be turned into a **mini structured problem-
solving exercise** that maps directly onto **LO8** (BYU ME structured
problem-solving technique) and **LO9** (independent application + written
documentation).

Try this template for any everyday example you photograph:

1. **Given.** Sketch the object. Annotate dimensions you can measure
   (caliper, ruler) and dimensions you have to estimate.
2. **Find.** State exactly what you are computing, a stress, a
   safety factor, a fatigue life, a buckling load, a torque capacity.
3. **Assumptions.** Material? Boundary conditions? Quasi-static? Loading
   spectrum? Make them explicit; revisit at the end.
4. **Free-body diagram.** Always. Even for "trivial" cases.
5. **Equations & analysis.** Pull from this document or the textbook.
6. **Solution + sanity check.** Order-of-magnitude check; sign check;
   units check.
7. **Discussion.** Name the limit state you did not check. What did each
   assumption in step 3 cost you, and in which direction? What would you
   have to measure to remove the largest of them? This step is the bridge
   to **LO9**: writing introductions, discussions, and figures around
   real-world problems you chose yourself.

A worked-through template like this, on one observation, is a
documented analysis you can put in a portfolio.

---

## References and further reading

Many of the examples above are reinforced by published case studies and
teaching papers that you can actually pull up and read. The list below is a
curated starting point, if you want to go deeper on any item, these are
high-quality sources.

[refs]: #references-and-further-reading

- **Aliha 2015**, M. R. M. Aliha, A. Bahmani & S. Akhondi, *Fracture and
  fatigue analysis for a cracked carabiner using 3D finite element
  simulations*, Strength of Materials, 47:890-902 (2015).
  https://doi.org/10.1007/s11223-015-9726-z
- **Belblidia 2013**, F. Belblidia et al., *Simulation based aerosol
  can design under pressure and buckling loads and comparison with
  experimental trials*, Materials & Design, 52:214-224 (2013).
  https://doi.org/10.1016/j.matdes.2013.05.041
- **Benac 2007**, Daniel J. Benac, *Technical Brief: Avoiding Bolt
  Failures*, J. Failure Analysis and Prevention, 7:79-80 (2007).
  https://doi.org/10.1007/s11668-007-9015-7
- **Booker 2020**, J. D. Booker & C. E. Truman, *Strengthening and
  weakening mechanisms in interference-fitted joints* (2020).
- **Chen 2019**, L. Chen et al., *Contextualizing statics: our
  approach to everyday-life problems in introductory mechanics*
  (2019). Source of waitress-tray, backpack, and rock-climbing-cam
  examples.
- **Croccolo 2022**, D. Croccolo et al., *Fretting fatigue in
  mechanical joints: a literature review*, Lubricants, 10:53 (2022).
  https://doi.org/10.3390/lubricants10040053
- **Daehn 2004**, R. C. Daehn & J. J. Blum, *Failure analysis of
  three-piece steel aerosol cans*, J. Failure Analysis and Prevention,
  4:58-67 (2004). https://doi.org/10.1361/15477020420350
- **Davishahl 2020**, J. Davishahl et al., *Feel the force! An
  inquiry-based approach to teaching free-body diagrams* (2020).
- **Elkin 2021**, R. Elkin, *Drive Shaft Bicycle* (2021). Detailed
  worked shaft-design example with explicit twist-angle limits.
- **Fox 2007**, M. Fox et al., *Case study of an aerosol explosion
  and a method to determine explosion temperatures*, J. Failure
  Analysis and Prevention, 7:165-174 (2007).
  https://doi.org/10.1007/s11668-007-9029-1
- **Fox 2011**, M. Fox, *Circumferential catastrophic burst failures
  of pressurized cylinders*, J. Failure Analysis and Prevention,
  11:320-331 (2011). https://doi.org/10.1007/s11668-011-9431-6
- **Giancaspro 2019**, J. Giancaspro et al., *Just a moment, 
  classroom demonstrations of moments and couples in statics* (2019).
- **Gordon 1978**, J. E. Gordon, *The various ways of failing in
  compression, or sandwiches, skulls and Dr. Euler* (1978).
  https://doi.org/10.1007/978-1-4615-9074-3_13
- **Ikpe 2017**. A. E. Ikpe & I. Owunna, *Design of vehicle compression
  springs for optimum performance in their service condition* (2017).
  https://doi.org/10.4028/www.scientific.net/jera.33.22
- **Johnson 2017**, C. G. Johnson et al., *On the buckling of an
  elastic holey column*, Proc. R. Soc. A, 473:20170477 (2017).
  https://doi.org/10.1098/rspa.2017.0477
- **Johnson-Glauch 2019**, N. Johnson-Glauch & G. L. Herman,
  *Engineering representations guide student problem-solving in
  statics*, JEE, 108:220-247 (2019). https://doi.org/10.1002/jee.20258
- **Karlsen 2019**, Ø. Karlsen & H. G. Lemu, *Fretting fatigue and
  wear of mechanical joints: literature study*, IOP Conf. Ser. MSE,
  700:012015 (2019). https://doi.org/10.1088/1757-899X/700/1/012015
- **Kelley 2011**, J. D. Kelley, *Design and validation of new testing
  apparatus for testing helical compression springs under combined axial,
  shear, torsion, and bending loads* (2011). Includes spring-rider and
  pogo-stick discussion.
- **Khan 2017**. A. H. Khan & A. Saeed, *Self-energy sustainable
  playgrounds for children*, IEEE ICETSS (2017).
  https://doi.org/10.1109/icetss.2017.8324167
- **Khoshaba 2006**, S. Khoshaba, *A comparison of the fatigue
  calculation process according to Swedish and American textbooks for
  higher education* (2006). Excellent S-N-curve and keyway-fatigue
  visuals.
- **Kobelev 2021**, V. Kobelev, *Durability of Springs*, Springer
  (2021). https://doi.org/10.1007/978-3-030-59253-0
- **Le 2018**, X. Le, *A practical graphical approach to shear-force
  and bending-moment diagrams* (2018).
- **Li 2016**, W. Li, F. Xia & B. Luo, *Failure analysis of a
  high-speed shaft crack*, J. Failure Analysis and Prevention,
  16:919-930 (2016). https://doi.org/10.1007/s11668-016-0172-4
- **Mackin 2013**, T. J. Mackin et al., *Fatigue failure of a star, 
  ratchet gear*, Engineering Failure Analysis, 32:334-347 (2013).
  https://doi.org/10.1016/j.engfailanal.2013.03.009
- **Moraitis 2014**, G. Moraitis, *Fatigue and fracture assessment of
  butt welds* (2014). Hot-spot stress and weld S-N categories.
- **Nagurka 2013**, M. Nagurka & F. Rodriguez Anton, *Discovery
  learning experiments in a new machine design laboratory*, ASEE
  (2013). https://doi.org/10.18260/1-2--19453
- **Odesola 2010**, I. F. Odesola & T. Ikuenogbon, *Design appreciation
  of a commercial washing machine* (2010). Bearing-selection case.
- **Paiardini 2022**, L. Paiardini, *Joints and innovative components
  for automotive applications* (2022). Press-fit fretting-fatigue
  signatures. https://doi.org/10.48676/unibo/amsdottorato/10129
- **Pickel 2016**, *Hands-on beam models for teaching shear-force and
  bending-moment diagrams* (2016).
- **Redfield 2013**, R. C. Redfield, *Mountain bike technology* (2013).
  https://doi.org/10.4324/9780203851036.ch8
- **Richard 2016**, H. A. Richard & M. Sander, *Fatigue Crack Growth*,
  Springer (2016). https://doi.org/10.1007/978-3-319-32534-7
- **Schafer 2002**, B. W. Schafer, *Local, distortional, and Euler
  buckling of thin-walled columns*, J. Struct. Eng., 128:289-299
  (2002). https://doi.org/10.1061/(asce)0733-9445(2002)128:3(289)
- **Serri**, L. Serri, *Critical volume approach in multiaxial fatigue
  assessment of notched specimens*. Notch sensitivity q and K_f.
- **Shelton 2004**, H. Shelton, J. O. Sullivan & K. Gall, *Analysis of
  the fatigue failure of a mountain bike front shock*, Engineering
  Failure Analysis, 11:375-386 (2004).
  https://doi.org/10.1016/j.engfailanal.2003.06.002
- **Torres 2010**, Y. Torres, J. M. Gallardo, J. Domínguez &
  F. J. Jiménez E., *Brittle fracture of a crane hook*, Engineering
  Failure Analysis, 17:38-47 (2010).
  https://doi.org/10.1016/j.engfailanal.2008.11.011
- **Varin 2017**, J. D. Varin, *Wheel attachment failures in
  light-duty vehicles*, J. Failure Analysis and Prevention, 17:660-671
  (2017). https://doi.org/10.1007/s11668-017-0297-0
