[worksheet]:Parts.yaml#Worksheet
[polarized sunglasses]:Parts.yaml#PolarizedSunglasses
[clear protractor]:Parts.yaml#ClearProtractor

# Connect to theory & wrap-up (5 min)

Close the loop on the [worksheet]{Qty: '1 per student', Cat: tool}. This is
where the pattern connects to the chart.

## C-1. Fringes → $K_t$

The stress-concentration factor is defined
**$K_t = \sigma_{\max} / \sigma_{\mathrm{nom}}$**, and it comes from a
chart, not from the fringe count. What the fringes gave you is the *place*
the chart's $\sigma_{\max}$ lives. Answer:

- **C-1a.** Did the crowding sit where the Table A-15 hot spot should be for
  your specimen's $d/w$, the two points on the hole equator? Name one
  reason a fringe count could not have given you the value of
  $K_t$ itself. *(Any of: fringes report
  $\lvert \sigma_1 - \sigma_2 \rvert$ rather than $\sigma_1$; the residual
  pattern was never subtracted; white light gives colors rather than
  countable integer orders; $f_\sigma$ for this sheet is unknown.)*
- **C-1b.** In Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4) and the Table A-15 charts, $K_t$
  depends only on **geometry ratios** ($d/w$, $r/d$), not on load or
  material. What did you see in the demo that supports this? *(Doubling the
  load multiplies fringes everywhere but the *pattern* and hot-spot
  locations don't move.)*

## C-2. Fringes → Mohr's circle

Each fringe is a contour of $\sigma_1 - \sigma_2 = 2 \tau_{\max}$, 
i.e., a contour of **Mohr's-circle diameter**. Answer:

- **C-2a.** The hole boundary is **traction-free**: no normal or shear
  traction acts on it, so the principal stress normal to the boundary is
  zero and the state there is uniaxial. What does the fringe order at the
  hole edge then tell you, and what does it not? *(It gives the magnitude of
  the tangential principal stress, after calibration. It does not give the
  sign, which is why the equator, in tension, and the load-axis points, in
  compression, cannot be told apart from the pattern alone. Note also that
  "traction-free" and "stress-free" are different: the tangential stress at
  the equator is the largest stress anywhere on the part.)*
- **C-2b.** A contour map of $\tau_{\max}$ is a direct map of the
  **Tresca** criterion, since Tresca is stated in terms of the maximum shear
  stress. Say why that is convenient for ductile machine parts, and why the
  same map is *not* a von Mises map: von Mises depends on all three
  principal stresses, and one in-plane principal-stress difference does not
  determine it in a general stress field.

## C-3. Fringes → failure prediction

One sentence each:

- **C-3a.** At the traction-free hole edge the stress state is uniaxial, so
  Tresca and von Mises both put first yield at the same place. Where is it
  on your specimen, and did the fringes agree? Then say why that agreement
  does not carry into the interior of the plate, where the state is biaxial.
- **C-3b.** For a **brittle** part, why is the same hot spot even more
  dangerous? *(No local yielding to blunt or redistribute the peak, so the
  full $K_t \sigma_{\mathrm{nom}}$ is what the material sees.)* Then
  name what you would still need before calling a brittle part safe: the
  sign of the local stress, both tensile and compressive strengths, and a
  brittle criterion such as Coulomb-Mohr or modified Mohr. A comparison
  against $S_{ut}$ alone is only the tensile half of the question, and
  photoelasticity supplies neither the sign nor the hydrostatic part of the
  stress state.
- **C-3c.** Name a design change today's fillet-vs-sharp-corner image
  argues for, in five words or fewer. *("Add a radius" is acceptable.)*

## Exit question (individual, turn in)

> A colleague says: "The plate is strong, average stress is only a third
> of yield." Using today's demo, explain in two sentences why the plate
> with the hole may still fail, and which number they should have checked.

## Try it at home (optional, free if you own polarized sunglasses)

Any clear plastic object works as a specimen: a
[clear protractor]{Qty: '1 per student', Cat: part}, a ruler, or a CD case.

**Against a phone or laptop screen**, which already emits polarized light,
you need only **one** lens: screen, then the plastic, then one lens of a pair
of [polarized sunglasses]{Qty: '1 pair per student', Cat: tool} at your eye,
rotated until the background goes dark. Adding a second lens against the
screen just adds a third polarizer and can black the whole thing out
depending on how it is turned.

**Against an ordinary lamp or a window**, which is unpolarized, you need
two: one lens between the light and the plastic, the other at your eye,
crossed.

Squeeze the plastic with your fingers and the fringes move. Cost is nothing
if a pair of polarized sunglasses is already in the house, which is the usual
case; there is no fixed price to quote for this.

## Going further

- Shigley's *Mechanical Engineering Design* (11th ed.): **[§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4)** (stress
  concentration and the definition of $K_t$), **Table A-15**
  ($K_t$ charts for holes, notches, fillets, and shoulders), and
  Ch. 5 on when to apply $K_t$ for brittle vs. ductile static
  loading.
- Full-scale instrumentation: reflection polariscopes with calibrated
  fringe constants (e.g., Vishay PhotoStress, BYU Civil Engineering
  structures lab has one) turn today's qualitative counts into quantified
  surface-stress maps on *opaque* parts via birefringent coatings.

## Cross-references

- This is Activity 4.3 in the [course tutorial gallery](/).
- Polarizer film and polycarbonate sheet are on this tutorial's parts list.
  A Vishay PhotoStress kit is worth borrowing, not buying.
- Related tutorials in this series: *Brittle vs. Ductile Failure* (which
  theory class the hot spot feeds) and *Chocolate Fracture Competition*
  (what a notch does under impact).
