[polycarbonate specimens]:Parts.yaml#PolycarbonateSpecimens
[C-clamp]:Parts.yaml#CClamp
[worksheet]:Parts.yaml#Worksheet
[tension fixture]:Parts.yaml#TensionFixture
[jaw pads]:Parts.yaml#JawPads
[indenter]:Parts.yaml#Indenter

# Load the specimens & observe (5 min)

The instructor loads; the class reads fringes and scores predictions. For each specimen: hold it
**unloaded** in the polariscope first and photograph the frozen residual
fringes, because that pattern is the baseline every later reading sits on
top of. Then load it **gradually** and watch fringes emerge and multiply at
the hot spots.

Tension comes from the [tension fixture]{Qty: '1 per section', Cat: tool},
which grips the strip at both ends and pulls it with a screw. A C-clamp
cannot do this: it pushes. Bending and contact loads come from a padded
[C-clamp]{Qty: '2 per section', Cat: tool} with
[jaw pads]{Qty: '4 per section', Cat: part} between the jaw and the plastic.
Hand-tight is all any specimen needs: the first fringe order appears within
about a quarter turn past contact, and more torque cracks the plastic
without improving the pattern. Back the screw off gradually to unload.
Deburr any freshly cut specimen edge before class; a chipped edge is a
crack starter that fails the specimen early.

Run the set of
[polycarbonate specimens]{Qty: '1 set per section', Cat: part} in this order:

1. **Plain strip (control), tension then bending.** In uniform tension a
   feature-free strip has the same $\sigma_1 - \sigma_2$ everywhere,
   so away from the grips it goes a **single flat color that deepens as you
   pull**, not a set of bands. If you do see bands in the middle, they are
   telling you about grip misalignment, accidental bending, thickness
   variation, or residual stress, which is itself worth pointing out. In
   **four-point** bending the middle span carries constant moment,
   $\sigma = M y / I$, so integer fringe orders come out **evenly spaced through
   the depth**: order zero at the neutral axis, climbing steadily to the
   surfaces. They do not crowd at the surfaces. (Under three-point or
   cantilever bending the moment varies along the beam and you get a
   two-dimensional pattern instead, which is harder to read and not the
   picture you want first.) Read this one first so the class can calibrate
   what a plain stress field looks like.
2. **Plate with hole, tension.** Watch the two points on the hole's sides,
   perpendicular to the load, light up first and develop the most tightly
   packed fringes. The points at the top and bottom of the hole, in line with
   the pull, are in **compression** at about the far-field magnitude, so they
   are not blank either. Any large dark region that sweeps when you rotate
   both sheets together is an isoclinic, not a low-stress zone. Compare
   **where** the crowding is against the equator you predicted in P-1.
3. **Notched strip.** Fringes concentrate at the notch roots. Load the two
   notch radii in series with the same fixture setting: the sharper root
   packs visibly more fringes into less space.
4. **Sharp corner vs. fillet (stepped strip).** Same load path, two corners:
   the small-radius corner erupts in crowded fringes while the generous
   fillet spreads a calm, wide pattern. This is the most design-relevant
   image of the day.
5. **Contact point.** Press the rounded
   [indenter]{Qty: '1 per section', Cat: tool} against a specimen edge, once
   bare and once through a jaw pad, with the specimen supported so it cannot
   skate. A bulls-eye of fringes blooms under the contact and decays with
   depth, and padding visibly spreads and weakens it. Treat this as a
   qualitative contact-stress field rather than a check on Hertz theory: the
   real contact here is against a finite edge, the plastic yields locally,
   and you are viewing a three-dimensional stress state through a
   plane-stress instrument.

## Observation record

| Specimen | Residual fringes before load | Observed hot spot(s) | Fringes crowd more or less than predicted | Prediction correct? |
|---|---|---|---|---|
| Plain strip (control) | | | |  |
| Plate with hole | | | | |
| Notched strip | | | | |
| Sharp corner vs. fillet | | | | |
| Contact point | | | | |

Also note on the [worksheet]{Qty: '1 per student', Cat: tool}: one place
where **residual** (unloaded) fringes appeared, and what that implies
about molded plastic parts.

> **What this shows:** an isochromatic fringe is a contour of constant
> $\sigma_1 - \sigma_2 = 2 \tau_{\max}$, so fringe *spacing* is
> the stress gradient. That is the reading the demonstration supports, and
> it is a real one: you have just watched a full-field shear-stress map
> appear on a part, and the hot spot is where you said it would be.
>
> **It is not a measurement of $K_t$, and it is worth being exact
> about why.** Getting a number out of a fringe pattern needs four things
> this setup does not have: a monochromatic source so orders can be counted
> instead of colors guessed at, the fringe constant $f_\sigma$ for
> this particular sheet, the specimen thickness at the point being read, and
> a way to subtract the residual pattern that was there before any load
> (normally by stepping the load and watching orders sweep past a point).
> On top of that, the ratio of two fringe counts is not $K_t$ even
> when both counts are right, because fringe order gives
> $\lvert \sigma_1 - \sigma_2 \rvert$ rather than $\sigma_1$, and it loses
> the sign.
>
> **Where to get the number instead.** Read $K_t$ off the Shigley
> Table A-15 chart at your specimen's own $d/w$, which is what you did in
> P-1b. Then say **which nominal stress it is on**: for a hole taking a
> quarter of the strip width, the same hot spot is about $K_t = 2.4$
> on the net section and about 3.2 on the gross section. Quoting a
> $K_t$ without its basis is the most common way this number gets
> misread. And **3.0 is neither of them**: it is the infinite-plate limit
> that a hole approaches as it becomes negligible next to the plate.
