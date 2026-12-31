# Lab 11: A thick-walled cylinder and a press fit, modeled against hand calculations

## Purpose

A hub pressed onto a shaft is held by the pressure the interference creates.
The hand formula for that pressure takes the shaft and the hub to be the same
length, free at their ends, so the pressure is the same all along the fit; on
a machine the shaft usually runs on past the hub. In this lab you build two axisymmetric finite element models in Ansys Workbench.
The first, a thick-walled cylinder under internal pressure, has an exact
answer, so it checks your setup. The second, a press fit, shows what the hand
formula cannot: the contact pressure rising toward the hub's ends. You
decide which of the model's pressures to use for the torque the fit carries
and which for the check at the hub's face, and defend both.

**Before the session (required):** work H-1 and H-2 below. Every click is in
the [step-by-step tutorial](../../lab-11-pressure-vessel-press-fit/index.html);
this page says what to do and why.

**Background (optional):** Shigley covers thick-walled cylinders in
[§3-14, p. 138][S3-14] and press fits in [§3-16, p. 144][S3-16]. Symbols
follow the course [notation page](../../course/notation.md).

## Hand calculations (in your report)

Both models are steel, $E = 200$ GPa and $\nu = 0.3$.

**H-1.** The cylinder has inner radius $r_i = 50$ mm and outer radius
$r_o = 80$ mm, with internal pressure $p_i = 40$ MPa. Find the hoop
(tangential) stress $\sigma_t$ at the bore and at the outside, and the radial
stress $\sigma_r$ at the bore. At radius $r$ in a thick-walled cylinder under
internal pressure, the hoop stress and the radial stress are

$$
\sigma_t = \frac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 + \frac{r_o^2}{r^2}\right)
$$

$$
\sigma_r = \frac{p_i r_i^2}{r_o^2 - r_i^2}\left(1 - \frac{r_o^2}{r^2}\right)
$$

**H-2.** The press fit is a solid shaft in a hub of outer radius $r_o = 50$ mm
and length $l = 40$ mm, at an interface radius $R = 25$ mm, with a radial
interference $\delta = 0.05$ mm. Find the interface pressure $p$, the hoop
stress at the hub bore, and the total normal force a uniform $p$ would put on
the interface, $F_n = 2\pi R l\,p$. For a solid shaft and a hub of the same
material, the interface pressure is

$$
p = \frac{E\,\delta\,(r_o^2 - R^2)}{2 R\, r_o^2}
$$

and the hub-bore hoop stress is H-1's at $r = R$, with $p$ as the internal
pressure of a cylinder from $R$ to $r_o$:

$$
\sigma_t = p\,\frac{r_o^2 + R^2}{r_o^2 - R^2}
$$

**H-3.** The von Mises stress at the hub bore, with $\sigma_r = -p$ there
([§5-5, p. 261][S5-5]), and the factor of safety $n = S_y/\sigma'$ against a
yield strength $S_y = 420$ MPa, a value stated for this lab:

$$
\sigma' = \sqrt{\sigma_t^2 - \sigma_t \sigma_r + \sigma_r^2}
$$

**H-4 (optional).** The torque the fit can carry before it slips, if the
pressure were uniform, with a friction coefficient $f = 0.2$:
$T = f F_n R$.

## What you do, and why

The cylinder (about 15 minutes):

1. **Make the analysis two-dimensional and axisymmetric before the geometry is
   attached, and import the cylinder section, a 30 by 50 mm rectangle.** Both
   parts are solids of revolution under loads that do not change around the
   axis, so one half-section carries the whole answer. A plane-stress model
   solves without complaint and gives the wrong stresses.
2. **Apply 40 MPa to the bore edge, and hold both flat end edges in the axial
   direction only.** The pressure is the load in H-1; holding the ends axially
   keeps the cross sections plane, as in a long cylinder, and leaves the wall
   free to grow in radius.
3. **Mesh with 1 mm quadratic elements, solve, and read the stresses along a
   path across the wall at mid-length.** With the Y axis as the axis of
   revolution, X is radial, Y axial and Z the hoop direction. With both ends
   held axially the stresses are the same at every height, so any path gives
   H-1; reading at mid-length is the habit the press fit needs. If
   the bore hoop stress is not within 1 percent of H-1, fix the setup before
   you go on: the press fit uses the same settings.

The press fit (about 30 minutes):

4. **Import the press-fit section: a shaft drawn at radius 25.05 mm, 60 mm
   long, and a hub from radius 25.00 to 50 mm, 40 mm long, centered on it.**
   The 0.05 mm overlap of the two bodies is the interference. The contact
   solution pushes them apart, and the pressure that takes is the fit's.
5. **Make the shaft-to-hub contact frictional, $f = 0.2$, and keep the
   drawn overlap (never "adjust to touch").** Adjusting to touch moves the
   surfaces until they just meet, which deletes the interference and gives a
   pressure near zero. Friction lets the interface slip where the real one
   would.
6. **Hold the shaft axially on one end edge only, turn on weak springs, and
   leave both ends of the hub free.** This stops the assembly sliding along
   its axis without holding either part against the axial stretch the fit
   causes. The hub's ends, with the shaft running on past them, are what
   the decision is about.
7. **Mesh at 1 mm with the two contact edges refined to 0.25 mm, and solve.**
   The pressure changes fastest near the hub ends, so that is where the small
   elements go.
8. **Read the contact pressure along the interface, the total normal contact
   force, and the hoop and von Mises stresses at the hub bore at
   mid-length.** These are the
   model's side of Table 1. The total force is an integral over the whole
   interface, so it checks the model against $F_n$ from H-2.
9. **Make the decision below and record it.** A pressure read from a contact
   model is only as good as where it was read and how fine the mesh was.
10. **Save the project and make a Workbench archive (`.wbpz`).** The archive
    holds the geometry, mesh and results, so the grader can open your models.

## The decision you make: which contact pressure to use, and where

The model reports a pressure at every point of the interface, and the largest
one sits at the hub's end face, where a sharp corner meets the contact. Choose
the value you report for each of two uses: the torque the fit can carry, and
the check for yielding or fretting (wear from small repeated slip) at the hub
face. For yielding, carry your value through H-3 to a factor of safety; in
those formulas $\sigma'$ is proportional to $p$. Use these criteria:

- **Independent of the mesh.** Solve again with the contact edges refined to
  0.125 mm and read every value again, including the peak at the end face. A
  value that changes by more than 2 percent is a property of the mesh, not of
  the fit.
- **Matched to its use.** The torque depends on the pressure over the whole
  interface; yielding and fretting depend on the pressure near the face. Say
  which value serves which use, and where along the interface you read it (its
  distance from the hub end).
- **Checked against the whole.** Compare the total normal force with $F_n$
  from H-2 and say why they differ.

More than one choice can earn full marks; the points are for the reasons you
give.

## Deliverable (required)

One report per pair, written together in the
[lab report format](../../labs/lab-writeup-rubric.md), as a PDF. Each partner
uploads it with their own Workbench archive to the `labs/lab-11/` folder of
their course repository and submits the link to that folder. If the folder's
README describes the Fall 2026 gear-pair lab, this report replaces it. The
report is due in the week after the lab; the day and time are listed on the
[Week 12 page](../week-12/index.md). The report contains:

- **Hand calculations:** H-1 to H-3 typed as equations, with units.
- **Table 1:** hand value, model value and percent difference, as the lab
  report format defines it, for the cylinder's hoop stress at the bore and at
  the outside and its radial stress at the bore, and for the fit's mid-length
  contact pressure, total normal force, and hoop and von Mises stresses at
  the hub bore.
- **The decision:** the value for each use, where you read it, the factor of
  safety at the face, both contact meshes with every reading, and the total
  force against $F_n$.
- **Figure 1:** the contact pressure along the interface at the finer mesh,
  with the values you chose marked, and a short explanation under it: why
  does the pressure rise toward the hub ends, why does the peak at the end
  face keep growing as the mesh is refined, and what does a real hub have
  there?
- **Conclusion:** what the agreement shows, and what it does not.
- **AI use:** the one line the
  [lab report format](../../labs/lab-writeup-rubric.md#what-a-report-contains)
  asks for.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| H-1 to H-3 worked with units, and Table 1 right: the cylinder within 1 percent of H-1, the mid-length pressure within 2 percent of H-2, the percent differences right | 3 |
| The decision: a value matched to each use, read away from the end face, the factor of safety at the face, both meshes reported with the end-face peak at each, and the total force compared with $F_n$ | 3 |
| Figure 1 readable with the chosen values marked, and a correct explanation (the shaft running on past the hub's ends, the sharp corner, a chamfer or radius on a real hub) | 3 |
| Conclusion | 1 |

<!-- shigley-links -->
[S3-14]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/148[data-uuid-4d23bd29553f49b6bc43346fa453bb28]!/4
[S3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/152[data-uuid-7c02016449ee4cf298dc0dfda0d0c4bb]!/4
[S5-5]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4
