[catalog printout]:Parts.yaml#CatalogPrintout
[calipers]:Parts.yaml#Calipers
[worksheet]:Parts.yaml#Worksheet

# Station 4: Select a bearing from the catalog, then reconcile (17 min)

## Selection (10 min)

This is the Ch. 11 workflow run forward, from a duty case to a part number
you must defend.

1. Take the duty case from the station card (or use this default):
   **a conveyor idler shaft, 20 mm journal, radial load *P* = 1.8 kN,
   500 rpm, design life 20 000 hours.** Where "20 000 hours" comes from is
   worth stating rather than assuming: at 2 000 operating hours per year,
   which is one 8-hour shift for 250 days, that is ten years. A plant running
   two shifts reaches it in five, and a machine that runs continuously reaches
   it in 2.3. The hours are the requirement; the years are an interpretation
   of them.
2. Convert the life requirement to revolutions:
   *L*<sub>D</sub> = 20 000 h × 500 rpm × 60 min/h = **6 × 10⁸ rev**.
3. Invert the load, life relation to find the required rating (ball
   bearings, exponent 3):

   > *C*<sub>req</sub> = *P* × (*L*<sub>D</sub> / 10⁶)<sup>1/3</sup>

   Default numbers: *C*<sub>req</sub> = 1.8 × (600)<sup>1/3</sup> ≈ 1.8 ×
   8.43 ≈ **15.2 kN**.
4. Open the [catalog printout]{Qty: 1, Cat: tool} to the deep-groove tables
   and find the 20 mm-bore bearing that meets *C*<sub>req</sub> with the
   **smallest outside diameter**. "Smallest" has to be defined or the
   question has no answer: a bearing can be smallest by OD, by width, by mass
   or by series number, and those do not always agree. Use OD, because on a
   conveyor idler the housing bore is what constrains you. If your duty case
   is width-constrained instead, say so and rank by width.

   The 20 mm-bore candidates in the SKF deep-groove tables are the 6004,
   6204 and 6304. Read *C* for each off your own printout and record all
   three, not just the one you pick, so the margin comparison is visible.
   Expect the 6204 to fall short of the 15.2 kN and the 6304 to clear it,
   but check your printed page rather than taking that on trust: ratings
   differ between manufacturers and between catalog editions.

   If nothing at 20 mm bore reaches *C*<sub>req</sub>, say what you would
   change: a wider series, a roller bearing, or a negotiated life.
5. If a physical candidate bearing is on the tray, verify with the
   [calipers]{Qty: 1, Cat: tool} that its bore/OD/width match the catalog
   row you chose.
6. **Defend the choice** on the [worksheet]{Qty: 1, Cat: tool}, three
   sentences: the C you needed, the row you picked and its margin
   (*C*/*C*<sub>req</sub>), and one thing the calculation ignored (thrust
   load? shock factor? lubrication?).

| Line | Value |
|---|---|
| Duty case (P, rpm, hours) | |
| *L*<sub>D</sub> (rev) | |
| *C*<sub>req</sub> (kN) | |
| Selected bearing (designation) | |
| Its catalog *C* (kN) and margin *C*/*C*<sub>req</sub> | |

## Reconciliation debrief: whole class (7 min)

7. Groups report their Step 1 predictions against the Station 3 computed life,
   and the instructor writes the class's ratios on the board. Do not tell
   students what to expect before they report; the gap is the point, and its
   size is what this class measured, not a number from a previous one.
8. Discuss and write the answer to the hanging question, **"then why don't
   they last forever?"** List at least three real-world killers that the
   L<sub>10</sub> equation does not model:
   - **contamination**, grit in the grease abrades races (the hiss from
     Station 2);
   - **water/corrosion**, one puddle session can finish a skateboard
     bearing;
   - **impact brinelling**, trick landings dent races; fatigue then
     initiates at the dents (the tick-tick from Station 2);
   - **misalignment and improper mounting**, pressing force through the
     balls at installation;
   - **lubrication failure**, the elastohydrodynamic film breaks down and the
     contact drops into boundary lubrication ([12-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/412[data-uuid-c4122998c1ff4301a94a6c310d8ff9dc]!/4), p. 639).

> **What this shows:** Eq. 11-1 answers exactly one question, how long
> until *fatigue*, with clean lubricant and correct mounting. Real bearing
> engineering is protecting the bearing well enough that the fatigue math
> gets to be the binding constraint. That's why catalogs (and Shigley
> [§11-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/392[data-uuid-214baf3b8ed54aafa683f555ad66f67c]!/4), [§11-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/400[data-uuid-c50d09e05df7484d9797b6a7f20bf278]!/4)) wrap the basic equation in application, load, and
> reliability factors rather than replacing it.
