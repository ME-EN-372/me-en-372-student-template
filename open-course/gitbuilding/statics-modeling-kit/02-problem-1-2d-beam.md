[shock cord]:Parts.yaml#ShockCord
[protractor]:Parts.yaml#Protractor
[spring scale]:Parts.yaml#SpringScale

# Problem 1: 2D beam on a pin and a roller (15 min)

The classic determinate beam, built on the upright *x, y* wall panel.

1. Peg a **pin support** near the left of the wall panel and a **roller**
   4 grid-feet (24 holes ≈ 12 in) to its right, rolling surface horizontal.
   Clip a printed member across them as the beam.
2. Apply the load: hook a [shock cord]{Qty: 1, Cat: part} to the beam's
   mid-span hole, stretch it **straight down** to a floor-panel anchor, and
   cinch the cord lock at a healthy stretch. Slide the arrow bead to point
   down (the cord pulls the beam down). This is your applied load *P*.
3. **Isolate and draw.** With dry-erase marker, draw the free-body diagram (FBD) on the panel
   right next to the model: beam outline, *P* down at mid-span, two reaction
   arrows at the pin (*A*<sub>x</sub>, *A*<sub>y</sub>), one at the roller
   (*B*<sub>y</sub>, perpendicular to its surface). Count: 3 unknowns, 3
   equations (Σ*F*<sub>x</sub>, Σ*F*<sub>y</sub>, Σ*M*), determinate.
4. **Solve** with span *L* between supports and the load at *a* from the pin
   (here *a* = *L*/2):

   > Σ*M*<sub>A</sub> = 0 → *B*<sub>y</sub> = *P a* / *L*  
   > Σ*F*<sub>y</sub> = 0 → *A*<sub>y</sub> = *P* − *B*<sub>y</sub>  
   > Σ*F*<sub>x</sub> = 0 → *A*<sub>x</sub> = 0

5. **Interrogate the model.**
   - Slide the load cord toward the roller and *watch the roller work
     harder*, pull the roller off its peg momentarily and feel how much
     holding force replaces it at each load position.
   - Angle the load cord ~30° off vertical (measure with the
     [protractor]{Qty: 1, Cat: tool}) and re-ask: is *A*<sub>x</sub> still
     zero? Which support picked up the horizontal component, and why
     *couldn't* the roller do it?
   - **Break it:** swap the pin for a second roller and apply the angled
     load. The beam scoots sideways, 2 unknowns, 3 equations: a mechanism.
     Put the pin back.
6. **Optional numbers:** hook the [spring scale]{Qty: 1, Cat: tool} in
   series with the load cord to read *P*, then in series with a replacement
   "reaction cord" at *B* to check *B*<sub>y</sub> ≈ *P a*/*L*.

**Record:**

| Load position *a*/*L* | Predicted *B*<sub>y</sub>/*P* | Observed (roller effort / scale reading) | Pin *A*<sub>x</sub> needed? |
|---:|---:|---|---|
| 0.25 | | | |
| 0.50 | | | |
| 0.75 | | | |
| 0.50, load 30° off vertical | | | |

> **What this shows:** reactions are not properties of the beam, they are
> answers the supports *must* supply for Σ*F* = 0 and Σ*M* = 0 to hold, and
> each support can only answer with the components it physically constrains
> (Shigley [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4) to [§3-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/126[data-uuid-1b9466531f3646d89742f4a50316f953]!/4/2[data-uuid-aaaf99774ec348cebe9c232c35bf173c])). The lever-arm behavior you watched
> (*B*<sub>y</sub> = *P a*/*L*) is the same moment balance that will anchor
> every shear/moment diagram in [§3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/128[data-uuid-f35a675932634df49c4b9921201b31d8]!/4).
