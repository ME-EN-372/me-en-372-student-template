[608 bearing]:Parts.yaml#Bearing608New
[catalog printout]:Parts.yaml#CatalogPrintout
[worksheet]:Parts.yaml#Worksheet

# Station 3: Compute the 608's L<sub>10</sub> life (10 min)

Now the number your prediction from Step 1 is up against. Work it on the
[worksheet]{Qty: 1, Cat: tool}, tracking units on every line.

1. Read the **basic dynamic load rating** *C* for the 608 off the
   [catalog printout]{Qty: 1, Cat: tool}. SKF lists *C* ≈ 3.45 kN for its
   608; use whatever your printed page says, and write down whose catalog it
   came from.

   > **The rating belongs to the catalog, not to the bearing in your hand.**
   > The [608 bearing]{Qty: 1, Cat: part} on the tray is a generic import from
   > a ten-pack. "608" fixes only three dimensions, 8 × 22 × 7 mm. It says
   > nothing about who made this one, what steel it is, how the races were
   > finished, or what internal clearance it has, and all of those change the
   > real rating. So this calculation is "the life of *an SKF 608* under this
   > load", and the bearing you are holding is a dimensional stand-in for it.
   > Saying that out loud is the honest version, and it is the same
   > distinction you will need every time you take a number off a catalog
   > page for a part you did not specify.

   Hold the bearing anyway while you read the number. 3.45 kN is roughly the
   weight of a grand piano, and it is carried through a handful of
   ball-to-race contacts, each of which flattens into a contact patch of order
   a square millimeter. That order of magnitude is what makes rolling-contact
   stresses enormous. Do not try to compute the patch from what is on this
   page: doing it properly needs the ball diameter, the groove conformity, the
   elastic constants, the internal clearance, and how the load shares out
   among the balls, none of which the catalog row gives you.
2. Establish the applied load *P* per bearing for the stated scenario
   (instructor's duty case, or use this default): a 60 kg rider + board on
   8 bearings (2 per wheel, 4 wheels):
   *P* ≈ 60 × 9.81 / 8 ≈ **74 N** per bearing. Call it 75 N.
3. Compute the life in revolutions:

   > *L*<sub>10</sub> = (*C* / *P*)<sup>3</sup> × 10⁶ rev

   With the defaults: (3450 / 75)³ × 10⁶ = (46)³ × 10⁶ ≈ **9.7 × 10¹⁰
   revolutions**. Write out your own numbers.
4. Convert to something human. A 54 mm skateboard wheel travels
   π × 0.054 ≈ 0.17 m per revolution:
   - distance = *L*<sub>10</sub> × 0.17 m ≈ 1.6 × 10¹⁰ m ≈ **16 million km**
     (about 40× the Earth-Moon distance);
   - at a 10 km/h cruise (≈ 980 wheel rpm), that is
     *L*<sub>10</sub> / (980 × 60) hours ≈ 1.6 × 10⁶ h ≈ **190 years of
     continuous skating**.
5. Compare to your signed prediction and compute the ratio
   (computed years / predicted years).
6. **Cube-law check:** recompute *L*<sub>10</sub> for a double load
   (*P* = 150 N, a heavier rider landing tricks). Life should drop by
   2³ = 8×.
7. **Run it backwards.** Find the load that would bring L<sub>10</sub> down to
   **one year of continuous skating at the same 10 km/h**, by solving
   *P* = *C* / (*L*<sub>10</sub>/10⁶)<sup>1/3</sup>.

   One year at 980 wheel rpm is 980 × 60 × 24 × 365 ≈ 5.2 × 10⁸ rev, so
   *P* = 3450 / (515)<sup>1/3</sup> ≈ 3450 / 8.0 ≈ **430 N** per bearing.

   Then interpret it, which is the point of the step. 430 N per bearing is
   about **5.8 times** the 75 N of the nominal case, so it corresponds to a
   rider-plus-board mass of roughly 350 kg carried steadily. Nobody weighs
   that. What this says is that **steady load is not what limits these
   bearings**: to kill one by fatigue in a year you would have to load it
   absurdly, which is why the real failures at Station 2 were grit,
   corrosion and impact rather than spalling from ordinary riding.

| Line | Value (with units) |
|---|---|
| Catalog rating *C*, and whose catalog | |
| Applied load *P* | |
| *C* / *P* | |
| *L*<sub>10</sub> (rev) | |
| *L*<sub>10</sub> (km, 54 mm wheel) | |
| *L*<sub>10</sub> (years continuous at 10 km/h) | |
| Ratio: computed / predicted (years) | |
| *L*<sub>10</sub> at 2*P* (rev) | |
| *P* for a one-year L<sub>10</sub> (N) | |
| That *P* as a multiple of the nominal 75 N | |

> **What this shows:** at light load, rated fatigue life is astronomically
> long, the cube of a big *C*/*P* ratio. So why don't skateboard bearings
> last 190 years? Hold that question for the debrief in Step 5: the answer
> is everything Eq. 11-1 leaves out, water, grit, corrosion, impact
> brinelling (you *heard* those failures at Station 2). Also note what
> L<sub>10</sub> means statistically: 10 % of bearings fail **before** the
> rated life; the median (L<sub>50</sub>) is several times longer.
