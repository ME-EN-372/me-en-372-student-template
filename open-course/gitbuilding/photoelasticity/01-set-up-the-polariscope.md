[polarizer sheet]:Parts.yaml#PolarizerSheet
[light source]:Parts.yaml#LightSource
[clear protractor]:Parts.yaml#ClearProtractor
[document camera]:Parts.yaml#DocumentCamera

# Set up the polariscope (2 min)

A "polariscope" is just a sandwich: **light source → polarizer → specimen →
analyzer → viewers**. Build it at the front of the room where the whole
class can see.

1. **Light source.** Set the [light source]{Qty: 1, Cat: tool}, an LCD
   monitor or laptop at full brightness showing a plain white image
   (a blank document zoomed in works), facing the class. Use a screen or
   a diffuse lamp, not the sun, a laser, or a bare high-power LED: a
   polarizer does not make an intense source safe to stare at.
2. **Polarizer.** Hold or prop one [polarizer sheet]{Qty: 2, Cat: tool}
   flat against the screen.
   *Shortcut:* an LCD already emits polarized light, so you can usually
   **skip this first sheet entirely** and use the screen as the polarizer.
3. **Analyzer.** Hold the second sheet ~30-50 cm in front of the first and
   **rotate it slowly** while watching the screen through it. At one
   orientation the view goes nearly **black**, the polarizers are now
   **crossed** (90° apart). This dark field is your working configuration:
   anything that appears bright between them is being lit by
   stress-induced birefringence.
4. **Verify with a scrap.** Slip any clear plastic object, a
   [clear protractor]{Qty: 1, Cat: part} is perfect, between the crossed
   sheets. Even unloaded, it should bloom with frozen color bands
   (molded-in residual stresses). Squeeze it and watch new fringes move.
   If you see nothing, the sheets are not crossed, the plastic is not
   birefringent (glass and some PET are weak), or the "polarizer" is not
   actually polarizing.
5. **Separate the two kinds of dark band.** With a stressed scrap in place,
   rotate **both** sheets together, keeping them crossed. The bands that
   sweep across the specimen as you turn are **isoclinics**: they mark where
   a principal direction lines up with a polarizer and carry no stress
   information. The bands that stay put are the **isochromatics**, the
   contours of $\sigma_1 - \sigma_2$. Do this once at the front so
   the class knows which bands to read for the rest of the demonstration.
6. **Camera and projector (required for whole-class mode).** Point a
   [document camera]{Qty: '1 per section', Cat: tool} through the analyzer
   and project the feed. A 1.5 in wide specimen at the front of a lecture
   hall is not readable from row six, and a 12 in analyzer does not give
   ninety people a common viewing axis, so the projected image is the
   demonstration rather than an enhancement of it. It also lets you
   screenshot each specimen for the debrief. At desk-scale group stations
   the camera is genuinely optional.

> **What this shows:** crossed polarizers **nearly extinguish** the light
> unless something between them retards one component of the polarization.
> Stressed transparent plastic does exactly that, so the apparatus is a
> full-field analogue computer for the shear-stress distribution, working
> long before finite element analysis (FEA) could draw the same contour plot.
>
> "Nearly" is doing real work in that sentence. For an ideal crossed plane
> polariscope the transmitted intensity is
>
> $$\frac{I}{I_0} = \sin^2(2\theta)\,\sin^2(\pi N)$$
>
> where $\theta$ is the angle between
> a principal direction and the polarizer and $N$ is the fringe order. A
> point goes dark either because the retardation is a whole order (an
> isochromatic) **or** because a principal axis lines up with a polarizer
> (an isoclinic). Real polarizer film also has finite extinction, so the
> dark field is never black. Brightness therefore reports both the
> stress difference and the principal-axis direction, which is exactly why
> step 5 above is not optional.
