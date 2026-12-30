# FEA lab start geometry

The start file for every Thursday FEA lab is already here, in your own
repository. You do not have to download anything before lab: clone your repo
(or open it in GitHub Desktop), and the file the lab sheet names is sitting in
this folder.

If you are on a lab machine and would rather grab one file directly, every file
below is also downloadable from the course template repository:
<https://github.com/ME-EN-372/me-en-372-student-template/tree/main/labs/geometry>

## Which file goes with which lab

| Lab | File | What it is |
|---|---|---|
| 1 | `lab01-onboarding-bracket.step` | 120 x 40 x 6 mm cantilever plate, 12 mm hole 30 mm from the fixed edge |
| 2 | `lab02-truss.step` | 7-member planar truss, drawn as line bodies, in mm |
| 5 | `lab03-plate-hole.step` | 100 x 40 x 5 mm plate, 10 mm hole on center, solid (named for the lab it used to belong to; Lab 3 now uses the beam files in your `lab-03/` folder) |
| 5 | `lab03-plate-hole-surface.step` | the same plate as a flat surface body, for the 2D plane-stress run |
| 5 | [`lab05-notched-rod.step`](lab05-notched-rod.step) | 24 mm diameter bar, 150 mm long, with a semicircular groove of radius 2 mm turned into it at mid-length, taking it down to 20 mm at the root |
| 5 | [`lab05-perpendicular-beams.step`](lab05-perpendicular-beams.step) | two 20 x 20 mm square beams meeting at a right angle, a 100 mm upright and a 100 mm arm, with a sharp inside corner and no fillet |
| 5 | [`lab05-tee-fillet.step`](lab05-tee-fillet.step) | optional: a tee of 20 x 20 mm square beams, a 200 mm base with a 100 mm branch rising from mid-span, and a 3 mm fillet where the two meet |
| 6 | `lab06-beam-line.step` | 2000 mm line body |
| 6 | `lab06-beam-solid.step` | the same beam as a solid, already split at the two bearing strips and the midspan load patch |
| 7 | `lab07-post.step` | 40 mm diameter by 200 mm cantilever post |
| 8 | `lab08-keyseat-shaft.step` | stepped 32 mm to 25 mm shaft with an end-milled keyseat and a 0.5 mm floor fillet |
| Not used | `lab11-cylinder-axisym.step` | thick-walled cylinder, 2D axisymmetric half-section |
| Not used | `lab11-pressfit-axisym.step` | press fit, 2D axisymmetric, with a 0.05 mm modeled overlap |
| Not used | `lab11-cylinder-sector-3d.step` | 5 degree 3D wedge of the same cylinder |
| 12 | `lab12-bolted-joint.step` | two plates plus an M10 bolt, as three separate bodies |
| 13 | `lab13-column-straight.step` | 12 mm diameter by 1000 mm round rod, the Lab 13 column until Dec 2, 2026; not used from Dec 3 |
| 13 | `lab13-column-bowed.step` | the same rod with a 2 mm midspan bow; not used from Dec 3 |
| 13 | [`lab13-ibeam-straight.step`](lab13-ibeam-straight.step) | **the Lab 13 column from Dec 3, 2026:** a steel I-beam 1000 mm long, 20 mm deep and 20 mm wide, with 2 mm flanges and a 2 mm web; the web lies in the YZ plane, so the weak axis is Y |
| 13 | [`lab13-ibeam-bowed.step`](lab13-ibeam-bowed.step) | the same I-beam with a 2 mm midspan bow in X, about the weak axis, about L/500 |
| Dynamics | [`dyn1-actuator.step`](dyn1-actuator.step) | an air cylinder on a mounting foot whose piston rod is a rack, driving a 16, a 32 and a 24 tooth gear; five separate parts |
| 11 | [`dyn4-slider-crank.step`](dyn4-slider-crank.step) | a single-cylinder engine: a crank of 40 mm radius, a 140 mm connecting rod and a 70 mm piston; three separate parts |
| Dynamics | [`dyn5-valve-spring.step`](dyn5-valve-spring.step) | a valve spring: 4 mm wire on a 28 mm mean coil diameter, 6 coils at 9 mm pitch |
| 11 | [`dyn6-gear-pair.step`](dyn6-gear-pair.step) | two identical involute spur gears in mesh (26 teeth, module 6 mm, 20 mm face, 80 mm bore); two separate parts |
| 2 | `lab02-torsion-helicoid.js` | not geometry: a DesignModeler script that draws the 45 degree spiral fracture surface of a twisted 10 mm by 80 mm chalk bar (see below) |

Lab 11 uses [`dyn6-gear-pair.step`](dyn6-gear-pair.step) and
[`dyn4-slider-crank.step`](dyn4-slider-crank.step). The three `lab11-` files
are from the pressure-vessel version of Lab 11, which those two replaced, and
no lab uses them now.

`manifest.json` holds the same table in machine-readable form.

## One file is a script, not a part

`lab02-torsion-helicoid.js` goes with the chalk-versus-Tootsie-Roll torsion demo.
After you have modeled and solved the twisted chalk bar (10 mm diameter, 80 mm
long, sketched on the XY plane and extruded along Z, with **Units set to Millimeter**),
open the geometry in DesignModeler and use **File, then Run Script...** to run it. It
sweeps a helicoid surface that meets the outside of the bar at 45 degrees everywhere:
the shape a brittle bar breaks on. Right-click the solid body and **Hide Body** to see
the surface on its own. Do not save that surface into your solved project; it would
be meshed as a shell and change the model. Keep it in a scratch copy.

## The dynamics files are assemblies, on purpose

[`dyn1-actuator.step`](dyn1-actuator.step),
[`dyn4-slider-crank.step`](dyn4-slider-crank.step) and
[`dyn6-gear-pair.step`](dyn6-gear-pair.step) each hold one part per moving
body. Keep them that way: Motion and Rigid Dynamics treat a part made of several
bodies as one rigid body, so a merged file has nothing left to move. In the
transient gear-mesh lab one gear is Rigid and the other Flexible, which also
needs two parts.

Two kinds of rounded corner in them are deliberate. Every gear tooth and rack
tooth has a 0.75 mm fillet at its root, and the connecting rod has a 4 mm fillet
where the shank meets each eye. Both sit where stress concentrates, and a
sharp corner there would give a peak that keeps rising as the mesh gets finer
(Lab 5). Leave them in. The involute gears in `dyn6-gear-pair.step` have a
1.8 mm root fillet, 0.3 times the module, for the same reason.

## These files carry geometry only

A STEP file stores shape. It does not store the material, the mesh, the
supports, the loads, or the results. Each lab sheet prints a setup table in its
section 2 listing exactly what to set, and building the model from that table is
the graded skill: those four choices are what an FEA answer actually depends on.

So the click path in every lab is the same:

1. In Ansys Workbench, drop the analysis system the lab sheet names onto the
   schematic.
2. Right-click **Geometry**, then **Import Geometry**, then **Browse**, and pick
   the STEP file from this folder.
3. Work the schematic left to right, filling in each cell from the lab sheet's
   section 2 table.

## Two files that will mislead you if you rotate them

**The axisymmetric sections must stay where they are.** Ansys 2D axisymmetric
treats X as the radius and revolves about the Y axis, so
`lab11-cylinder-axisym.step` and `lab11-pressfit-axisym.step` are drawn at
X greater than or equal to zero with Y vertical. Turning one "so it looks right"
in a viewer breaks the analysis.

**Two Lab 5 files are required, and the sharp corner in
[`lab05-perpendicular-beams.step`](lab05-perpendicular-beams.step) is
deliberate.** The required files are
[`lab05-notched-rod.step`](lab05-notched-rod.step) and the perpendicular beams.
The beams have no fillet because the peak stress at a sharp inside corner never
settles down, however fine you make the mesh, and finding that out is half of
[Lab 5](https://byu-machine-design.netlify.app/lab-05-mesh-convergence/). Do not
round it off before you run the study.

[`lab05-tee-fillet.step`](lab05-tee-fillet.step) is optional, and the lab
sheet's steps do not use it. It is the same kind of inside corner with a 3 mm
radius on it: run the same Convergence study on it and the peak stress levels
off, which is what the fillet on a real part does.

**The press-fit overlap is the physics, not a modeling error.** In
`lab11-pressfit-axisym.step` the shaft is drawn at R = 25.05 mm and the hub bore
at R = 25.00 mm. That 0.05 mm of overlap is the interference the lab measures.
If contact detection is left on **Adjust to Touch**, Ansys quietly removes the
interference and the model reports zero contact pressure.

## If a file will not open

Ansys reads STEP across versions, so a file that fails to import is usually a
download problem rather than a version problem. Check the file size against the
table in `manifest.json` first: a browser that saved an HTML error page under a
`.step` name produces a file of a few hundred bytes. Re-clone or re-download,
and if it still fails, raise a hand in lab rather than spending the session on
it.

You are welcome to edit these files or build your own geometry from the
dimensions in the lab sheet. If you overwrite one and want the original back,
`git checkout labs/geometry/<file>` restores it, or download it again from the
template repository linked above.

## Where these files come from, and what has changed

Every file here is **generated**, not drawn by hand: a CadQuery script in the
course's own repository builds each one and checks its volume and bounding box
against the dimensions in the lab sheet. The copies you are reading were
mirrored out of there, so **editing a file here changes only your copy**. The
next mirror overwrites it. A fix belongs in the generator, so tell the
instructor and it gets fixed for everyone at once.

Revisions so far. Every one was found by actually solving the model on a
licensed Ansys seat, not by looking at the file:

| date | file(s) | what was wrong |
|---|---|---|
| 2026-08-26 | [`lab02-truss.step`](lab02-truss.step) | Exported as seven separate products, so Ansys read seven free bars that touch but transmit nothing, and no support could hold the truss. Now one product. |
| 2026-08-28 | [`lab02-stageA-beam.step`](lab02-stageA-beam.step) | Added; Stage A had no start file. |
| 2026-08-29 | [`lab03-stageA-cantilever.step`](lab03-stageA-cantilever.step), `lab05-stageA-beam.step` (removed 2026-09-30) | Added Stage A start files for both labs. |
| 2026-08-29 | [`lab06-beam-solid.step`](lab06-beam-solid.step), [`lab06-beam-line.step`](lab06-beam-line.step) | The solid was built on its side, so the 80 mm depth lay across the width and the second moment of area was wrong by 4x; the line body had no midspan vertex to hang the point load on. |
| 2026-08-30 | [`lab13-column-bowed.step`](lab13-column-bowed.step) | The top end was **two half-disc faces** rather than one. A swept bow trimmed at its own end leaves the tilted end cap clipped in half, so clicking "the top face" selected a half disc whose center sits 2.55 mm off the axis. The pinned support and the axial load then went through that point and the column showed a quarter of the deflection it should. |
| 2026-08-31 | [`lab12-bolted-joint.step`](lab12-bolted-joint.step) | Both plates now carry two imprinted rings on their outer faces, at the head/nut diameter and at 30 mm. Without them there was nowhere to apply the external load except a whole 6 000 mm² face, which is not where the theory introduces it, and the measured joint constant came out near 0.01 instead of Shigley's 0.21. |
| 2026-09-23 | [`lab05-notched-rod.step`](lab05-notched-rod.step), [`lab05-perpendicular-beams.step`](lab05-perpendicular-beams.step) | Added, both required by Lab 5. Lab 5 became a mesh-convergence study on 2026-09-22 and the plate with a hole is no longer its specimen. A draft of these two shipped briefly as four files, including a pre-filleted tee; filleting the corner was then the extra credit, so that file was withdrawn before any of them reached a student repository. |
| 2026-09-30 | [`lab05-tee-fillet.step`](lab05-tee-fillet.step), `lab05-stageA-beam.step` | Added the filleted tee as an optional Lab 5 file; Lab 5 no longer has extra credit. Removed the Lab 5 Stage A beam: Lab 5 no longer has a Stage A, and the file, two line segments with no solid, gave an error on import in Workbench. |
| 2026-11-09 | [`dyn1-actuator.step`](dyn1-actuator.step), [`dyn4-slider-crank.step`](dyn4-slider-crank.step), [`dyn5-valve-spring.step`](dyn5-valve-spring.step) | Added for the dynamics lab. These are the models in the dynamics-lab recordings, with root fillets on the gear and rack teeth and shank-to-eye fillets on the connecting rod added so their peak stresses converge. |
| 2026-11-10 | [`dyn6-gear-pair.step`](dyn6-gear-pair.step) | Added for the transient gear-mesh lab, which follows the Transient Structural gear tutorial at https://www.youtube.com/watch?v=r6xBZUw81ZY. The gears in `dyn1-actuator.step` cannot stand in for it: their teeth are trapezoids that do not roll on each other in a contact model. Set up and run in Ansys 2024 R1 on CAEDM before it was added, with every time step converging. |
| 2026-12-02 | [`lab13-ibeam-straight.step`](lab13-ibeam-straight.step), [`lab13-ibeam-bowed.step`](lab13-ibeam-bowed.step) | Added. Lab 13 moved from the 12 mm round rod to an I-beam of the same steel area, which has a weak axis: its first two buckling modes are in different planes at different loads, where the rod gave the same load twice. The rod files stay here but are not used. |

If a file here disagrees with what the lab sheet says, that is worth reporting:
it means the generator and the sheet have drifted, and both are ours to fix.
