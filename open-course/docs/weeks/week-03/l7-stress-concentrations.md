# L7: Stress concentrations

**Pre-class (required):** step through the
[L7 presentation](slides/l7-stress-concentrations-pre-class.html){target=_blank}
and read Shigley [§3-13, p. 136][S3-13], stress concentration.

## What you already know

From mechanics of materials you know that a hole, a groove or a sharp corner
raises the stress near it above the value $F/A$ or $Mc/I$ gives, and that the
ratio of the peak stress to that nominal value is the stress-concentration
factor $K_t$ ([§3-13, p. 136][S3-13]; [Figure 3-34, p. 136][F3-34], shows a
plate with a hole). Lecture 5 ([L5 page](l5-bending-stress.md)) located the
critical section of a part from $M/Z$; this lecture moves the critical point
to the edge of a feature, and decides when the peak matters.

## The idea: the peak is at the edge of the feature

The stress has to flow around a hole, a groove, a shoulder, a keyway or a
thread root, and it crowds together at the edge of the feature. For a
designer this means:

- **The critical point moves to the feature.** The peak is on the surface at
  the root of the notch or the edge of the hole, often at a section where the
  load is smaller than elsewhere in the part.
- **$K_t$ depends on the shape and on the type of load**, tension, bending or
  torsion, through ratios such as a hole's diameter over the plate's width
  or a fillet's radius over the shaft's diameter. It does not depend on the
  material or on the size, as long as the material stays elastic.
- **$K_t$ multiplies a nominal stress that each chart defines**, usually on
  the net section (the cut through the feature, less the material the
  feature removes) or the smaller diameter. Using a different nominal stress
  with the chart's $K_t$ is the most common error.
- **Sharper means higher.** $K_t$ grows as the root radius shrinks. A crack
  is a notch with almost no radius.
- **Whether the peak matters depends on the material and the loading.** In a
  brittle material, such as glass or a hardened, brittle steel, the peak
  starts a crack under any load. Gray cast iron is the exception: its
  graphite flakes already act as notches in the tensile test, so its tested
  strength includes them and $K_t$ is not applied
  ([§5-2, p. 257][S5-2]). A ductile metal under a steady load tolerates the
  local peak: if the peak reaches the yield strength, the metal at the root
  yields a little and passes load to its neighbors. So Shigley does not
  apply $K_t$ to a ductile part under static loading
  ([§3-13, p. 137][S3-13]; [§5-2, p. 257][S5-2]). Under a load that repeats,
  the peak starts fatigue cracks in any material; Week 8 handles that with a
  fatigue factor based on $K_t$.

The charts in Shigley [Table A-15, p. 1060][TA-15], cover one shape and one
type of load each: compute the ratios on the chart's axes, read $K_t$ from the
curve, and multiply the nominal stress the chart names.

## Photoelasticity: seeing the peak

A photoelastic plastic, seen between two crossed polarizing filters, shows
colored bands, called fringes, wherever it carries stress. Along each band the
difference between the two in-plane principal stresses is constant, and each
further band marks a larger difference, so where the bands crowd together the
stress rises quickly. At an edge with no load on it, one principal stress is
zero, so there the bands measure the stress along the edge itself.

**A notch.** A clear strip with a semicircular notch in each edge is loaded at
its ends by a clamp. Before you play the clip, predict where the bands will
crowd most tightly as the load grows.

<details class="demo-video" markdown>
<summary>Play the video: Photoelasticity, stress concentration at a notch (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/JPdHLSSYpQc" title="Photoelasticity: stress concentration at a notch, BYU Machine Design" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

The clip is slowed down and plays in a loop.
[Open it on YouTube](https://youtu.be/JPdHLSSYpQc).
</details>

??? note "Answer"
    At the root of each notch. The stress flows around the notches and crowds
    at their edges, as it does at the hole in
    [Example 1](#example-1-a-drilled-hole-in-a-tie-bar).

**A fillet.** A plate that steps from a wide section to a narrow one is loaded
the same way. Before you play the clip, predict whether the highest stress is
in the narrow section, away from the step, or at the step itself.

<details class="demo-video" markdown>
<summary>Play the video: Photoelasticity, stress at a fillet (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/vhfmSxrq-pg" title="Photoelasticity: stress at a fillet, BYU Machine Design" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

Parts of the clip are silent on purpose.
[Open it on YouTube](https://youtu.be/vhfmSxrq-pg).
</details>

??? note "Answer"
    At the step, in the fillet where the narrow section meets the shoulder.
    Away from the step the narrow section carries its nominal stress; at the
    fillet the peak is $K_t$ times that nominal stress, and a smaller fillet
    radius makes it larger.

In both clips the bands also crowd at the clamp's jaws, which press on a small
patch of the plate. They fade within about one plate width of the jaws.

## The equations

**Stress-concentration factor, normal stress:**

$$
K_t = \frac{\sigma_{\max}}{\sigma_0}
$$

**Stress-concentration factor, shear stress:**

$$
K_{ts} = \frac{\tau_{\max}}{\tau_0}
$$

Here $\sigma_{\max}$ and $\tau_{\max}$ are the peak stresses at the feature
and $\sigma_0$ and $\tau_0$ the nominal stresses the chart defines.

**Nominal stress, plate with a central hole in tension**, on the net section,
for a plate of width $w$ and thickness $t$ with a hole of diameter $d$,
carrying a force $F$:

$$
\sigma_0 = \frac{F}{(w - d)\, t}
$$

**Nominal stress, shaft with a shoulder fillet in bending**, on the smaller
diameter $d$, carrying a bending moment $M$:

$$
\sigma_0 = \frac{32 M}{\pi d^3}
$$

The fillet chart's ratios use the fillet radius $r$ and the two diameters.

Three closed-form results replace a chart for the simplest shapes. In each,
$\sigma$ is the uniform stress far from the feature.

**Small circular hole in a wide plate in tension** (Kirsch, 1898):

$$
\sigma_{\max} = 3\sigma
$$

**Central hole in a strip of width $w$ in tension** (Heywood, 1952), with
$\sigma_0$ on the net section:

$$
K_t = 2 + \left(1 - \frac{d}{w}\right)^3
$$

**Elliptical hole in a wide plate**, loaded across its long axis (Inglis,
1913):

$$
K_t = 1 + \frac{2a}{b} = 1 + 2\sqrt{\frac{a}{r}}
$$

Here $a$ is the half-axis of the ellipse across the load, $b$ the half-axis
along it, and $r = b^2/a$ the radius at the end of the long axis.

Kirsch's result is exact for linear elasticity. Heywood's is a fit to the
exact solution for a hole in a strip; the course's CalculiX model,
[ccx_l7_heywood.py](checks/ccx_l7_heywood.py), finds it within about
2 percent, and slightly low, for $d/w$ up to 0.5.

The sources: G. Kirsch, "Die Theorie der Elastizität und die Bedürfnisse der
Festigkeitslehre," *Zeitschrift des Vereines deutscher Ingenieure* 42 (1898),
pp. 797 to 807; C. E. Inglis, "Stresses in a plate due to the presence of
cracks and sharp corners," *Transactions of the Institution of Naval
Architects* 55 (1913), pp. 219 to 241; R. B. Heywood, *Designing by
Photoelasticity* (London: Chapman and Hall, 1952).

**When they apply.** Linear elastic material and the geometry and type of
load of the chart or formula. Use $K_t$ for brittle materials and, through the
fatigue factor of Week 8, for repeated loads. For a ductile part under a
steady load, check the nominal stress on the net section against the yield
strength instead.

## Example 1: a drilled hole in a tie bar

![CAD model of a flat steel tie bar welded at each end to a frame bracket, with a hole drilled through the middle of its width for a cable clip](figures/l7-ex1-tie-bar.png)

*Flat tie bar in a machine frame, with a drilled hole for a cable clip.
Computer-aided design (CAD) model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l7-ex1-tie-bar.step)).*

**Given.** A flat steel tie bar in a machine frame is 60 mm wide and 6 mm
thick and carries a steady tension of 18 kN. A 15 mm hole is drilled through
the middle of its width to hold a cable clip. The steel's yield strength is
250 MPa.

**Find.** The peak stress at the hole, the factor of safety against yielding
under the steady load, and whether a smaller hole would bring the peak below
150 MPa.

![Peak stress at the hole against hole diameter for this bar, falling from 161.5 MPa at 15 mm toward 150 MPa as the hole shrinks to nothing, with the net-section nominal stress below it](figures/l7-ex1-peak.png)

*Peak and nominal stress at the hole against its diameter, for the 60 by 6 mm
bar at 18 kN, from Heywood's fit. Drawn by
[make_diagrams.py](figures/make_diagrams.py).*

**Solution.**

1. Away from the hole: $\sigma = \dfrac{18\,000\ \text{N}}{(60\ \text{mm})(6\ \text{mm})} = 50.0\ \text{MPa}$.
2. Nominal stress on the net section:
   $\sigma_0 = \dfrac{18\,000}{(60 - 15)(6)} = 66.7\ \text{MPa}$.
3. With $d/w = 15/60 = 0.25$:
   $K_t = 2 + (1 - 0.25)^3 = 2.422$.
4. Peak: $\sigma_{\max} = K_t \sigma_0 = (2.422)(66.67\ \text{MPa}) = 161.5\ \text{MPa}$,
   at the two edges of the hole on the line across the bar.
5. The peak, 161.5 MPa, is below the yield strength, so the bar stays
   elastic everywhere. For a ductile part under a steady load, Shigley's rule
   uses the nominal stress on the net section ([§3-13, p. 137][S3-13]):
   **$n = 250/66.7 = 3.75$, the factor of safety asked for.** The peak sets
   only the margin to first yield at the edge of the hole,
   $n = 250/161.5 = 1.55$. The bar tolerates the local peak: were the load raised until the edge
   yielded, the rest of the net section would take up the extra load.
6. A smaller hole does not help much. As $d \to 0$, $K_t \to 3$ and
   $\sigma_0 \to 50.0$ MPa, the stress away from the hole, so
   $\sigma_{\max} \to 3 \times 50.0 = 150$ MPa; a 5 mm hole still gives
   $2.770 \times 54.55 = 151.1$ MPa. **No hole of any size brings the peak
   below 150 MPa.** That peak is what matters if the load cycles or if
   the bar is brittle.

**Check it against the chart.** Shigley's chart for a bar in tension with a
transverse hole, in [Table A-15, p. 1060][TA-15], takes $d/w$ on its
horizontal axis. Read $K_t$ at $d/w = 0.25$, and check which area the chart's
$\sigma_0$ uses before you multiply. If it is the net section, as here, your
reading should land within a few percent of Heywood's 2.422.

## Example 2: stop-drilling a crack in an aircraft skin

![CAD model of a curved aluminum skin panel with a straight crack across it and a drilled hole at each end of the crack](figures/l7-ex2-skin-crack.png)

*An aluminum skin panel with a crack, stop-drilled at both tips. CAD model and
render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/l7-ex2-skin-crack.step)).*

**Given.** A fatigue crack 24 mm long has grown across an aluminum skin panel,
at right angles to the tension in the skin, which is 50 MPa away from the
crack. Take the radius at a crack tip as 0.01 mm. The repair is to drill a
6 mm hole centered on each tip, so each hole's radius is $r_h = 3$ mm. The
alloy's yield strength is 325 MPa. Treat the crack, and then the crack with
its holes, as an elliptical hole in a wide plate with the same half-length
and tip radius.

**Find.** The peak elastic stress at the ends of the crack before and after
drilling, and whether the drilled skin stays elastic there.

**Solution.**

1. Before drilling, $a = 12$ mm and $r = 0.01$ mm:
   $K_t = 1 + 2\sqrt{12/0.01} = 70.28$, so $\sigma_{\max} = (70.28)(50) = 3514\ \text{MPa}$.
   No metal carries that. The tip yields and, under the next load cycles,
   the crack grows; the elastic number only shows how sharp the tip is.
2. After drilling, each end of the opening is the hole's edge, so the tip
   radius is $r = r_h = 3$ mm and the half-length grows to
   $a = 12\ \text{mm} + r_h = 15$ mm: $K_t = 1 + 2\sqrt{15/3} = 5.47$, so
   $\sigma_{\max} = (5.472)(50) = 273.6\ \text{MPa}$. The ellipse is a rough
   model of a slit with a round hole at each end, and it grows rougher as
   the holes grow.
3. $273.6 < 325$ MPa, so **the skin stays elastic at the edges of the stop
   holes**, $n = 325/273.6 = 1.19$. The round holes blunted the crack's tips
   and took the peak from far above yield to below it, so the crack stops
   growing for now. A peak of 274 MPa on a
   skin that is loaded on every flight is still high for fatigue, so stop
   drilling is usually a temporary repair until a reinforcing patch is
   fitted.

## Check yourself

**1.** The tie bar of Example 1 is moved to a machine where its load cycles
between zero and 18 kN on every revolution. Which stress at the hole matters
now, 66.7 MPa or 161.5 MPa, and why?

??? note "Answer"
    The peak, 161.5 MPa. Under a steady load a ductile part tolerates the
    local peak, so the steady check used the net-section stress. Under a
    load that cycles, the metal at the edge of the hole is cycled at the
    peak stress, and that is where a fatigue crack starts. Week 8 turns
    $K_t$ into the fatigue factor used there.

**2.** In Example 2, what stop-hole diameter would bring the peak down to
250 MPa?

??? note "Answer"
    The peak is 250 MPa when $K_t = 250/50 = 5$, so
    $\sqrt{(12 + r_h)/r_h} = 2$, with $r_h$ the hole radius:
    $12 + r_h = 4 r_h$, $r_h = 4$ mm, an 8 mm hole. Each millimeter of
    radius buys less: as $r_h$ grows, $K_t$ falls toward 3, so no stop hole
    brings the peak below $3(50) = 150$ MPa. A 200 MPa target would need a
    19.2 mm hole and an opening 43 mm long, where the ellipse is a poor
    model of the slit and its holes. That is one reason the permanent repair
    is a patch.

**3.** Two stepped shafts have the same ratios of large to small diameter and
of fillet radius to small diameter, and the same type of load. One has a
20 mm small diameter and the other 80 mm. Do they have the same $K_t$?

??? note "Answer"
    Yes. For an elastic material $K_t$ depends only on the shape, through
    those ratios, and on the type of load. The peak stresses differ only
    because the nominal stresses differ.

## Equation summary

| Name | Equation | Used for | Applies when |
|---|---|---|---|
| Stress-concentration factor | $K_t = \dfrac{\sigma_{\max}}{\sigma_0}$, $K_{ts} = \dfrac{\tau_{\max}}{\tau_0}$ | the peak stress at a hole, groove, shoulder or keyway | elastic; $\sigma_0$ as the chart defines it |
| Nominal stress, plate with a hole | $\sigma_0 = \dfrac{F}{(w - d)t}$ | the net-section stress for the hole chart | central hole, tension |
| Nominal stress, shaft with a fillet | $\sigma_0 = \dfrac{32M}{\pi d^3}$ | the bending stress on the smaller diameter | shoulder fillet, bending |
| Small hole, wide plate (Kirsch) | $\sigma_{\max} = 3\sigma$ | a quick value for a small hole; a hole in a strip peaks higher, as in Example 1 | hole small next to the width, tension |
| Hole in a strip (Heywood) | $K_t = 2 + \left(1 - \dfrac{d}{w}\right)^3$ | $K_t$ for a central hole without the chart | net-section $\sigma_0$; $d/w$ up to 0.5 |
| Elliptical hole (Inglis) | $K_t = 1 + 2\sqrt{\dfrac{a}{r}}$ | how sharpness raises the peak; cracks and slots | wide plate, tension across the long axis |

Symbols: $\sigma_{\max}$, $\tau_{\max}$ peak stresses and $\sigma_0$, $\tau_0$
nominal stresses (MPa); $F$ force (N); $M$ bending moment (N mm); $w$, $t$
width and thickness of a plate, $d$ hole or small diameter, $a$ and $b$
half-axes of an ellipse, $r$ tip radius (mm). Shigley
[§3-13, p. 136][S3-13], with worked [Example 3-16, p. 137][X3-16], and the
charts of [Table A-15, p. 1060][TA-15].

<!-- shigley-links -->
[F3-34]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/22[data-uuid-5a6841ae6b4d49a88acc478bf8d1eb76]/4/2[data-uuid-bcc43b26c8d34b9a846f2ba53ed8ab2f]/4/1:19[nsi%2Con%20]
[S3-13]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4
[S5-2]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/208[data-uuid-fad1c3aa5578477d8370913b02ff3857]!/4
[TA-15]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/70[data-uuid-8f56cf9792c14501a4cc92e4b8bb3f8d]/2[data-uuid-f9cda5104a5a4fb19cd4ff359c449153]/2[data-uuid-72b935737b5a4129b6ee59e475ed7ffd]/2/2[data-uuid-b77def4fa12d4941be3f507d611f0556]/4/1:27[res%2Cs-C]
[X3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/34[data-uuid-f06a15aa872c49218b4957c7a9be20cf]/2[data-uuid-f989d49c6fb14f17ba43aacea15e822e]/1:10[%203%E2%80%93%2C16]
