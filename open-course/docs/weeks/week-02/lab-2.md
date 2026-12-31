# Lab 2: Chalk in Torsion: Why It Breaks on a 45 Degree Spiral

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 2 of 14 (Th Sep 10) &nbsp;|&nbsp; **Version:** 3.0 (2026-09-09)
**What this lab certifies:** you can build a finite element model and work a problem based on it
**Shigley sections:** [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4) (torsion, p. 126); [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4) (Mohr's circle, p. 102)
**Duration:** 50 min &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, one report per pair
**Deliverable:** **Lab 2 report**, written with your partner in the [example format](../../lab-02-chalk-torsion/figures/lab02-report-example-format.pdf). Each partner uploads the report as a PDF, with their own Workbench archive beside it, to `labs/lab-02/` in their own repository, and pastes that folder's link on the Canvas Lab 2 submission, due Wed Sep 16, 5:00 pm Mountain Time

> *You twisted a crayon on Wed Sep 2 and it broke on a spiral. We discussed why in Lecture 2, pure shear on the cross-section is pure tension on the plane 45 degrees away, and chalk is weak in tension. This lab builds that chalk stick in Ansys, checks the shear stress against the hand equation, and then makes the software draw the 45 degree direction the chalk found on its own.*

---

## 1 · Materials & Safety

**Software / accounts:** Ansys Workbench, with SpaceClaim for the geometry and Mechanical for the solve; CAEDM login; GitHub access. If you would rather sketch in SOLIDWORKS, you may: make the same bar there and import it (right-click **Geometry → Import Geometry**).

**No start file.** The video includes instructions on how to create the necessary shapes.

**The report format:** the [example report](../../labs/figures/lab02-report-example-format.pdf) the video opens with. Write yours in whatever editor you like (the video uses Google Docs, which has an equation editor under Insert → Equation) and export it as a PDF.

- No food or drink at the workstations; save to your network home directory or a folder you can find again, not the desktop of a lab machine.

---

## 2 · Learning Objectives

By the end of this session you should be able to:

1. Sketch and pull a solid round bar in SpaceClaim (or import one), mesh it, and apply a fixed support and a moment in Mechanical.
2. Read the maximum shear stress from the solved model and compare it with $\tau_{\max} = 16T/(\pi d^3)$.
3. Read the maximum principal stress and its direction, and explain why a brittle bar in torsion breaks on a 45 degree helix while a ductile one tears straight across.

---

## 3 · Background (read before lab)

At the surface of a round bar in torsion the stress is pure shear, $\tau_{\max} = 16T/(\pi d^3)$ for a solid bar. Rotate the stress element 45 degrees and the same state reads as tension of size $\tau$ along one diagonal and compression along the other: Mohr's circle for pure shear is centered on the origin, so the principal stresses are $\pm\tau$ at $\pm 45$ degrees.

| Direction | Stress there | Fails first in |
|---|---|---|
| Straight across (the cross-section) | maximum shear | ductile materials |
| The 45 degree helix | maximum tension | brittle materials |

Chalk is brittle, far weaker in tension than in shear, so it opens on the plane perpendicular to the maximum tension. That plane is at 45 degrees to the axis, and wrapped around a round bar it traces a helix. A Tootsie Roll is ductile, it yields in shear first and tears straight across.

**Both breaks shown on a testing machine.** The two clips below are from iSopromat's materials-lab series. The first twists a cast iron specimen, brittle like chalk: it fails after a few degrees of twist, and the break face runs at 45 degrees to the axis. The second twists a steel specimen, ductile like the Tootsie Roll: it turns through many revolutions, yields in shear, and tears straight across.

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/E1RY7uMI_jE" title="Torsion of a cast iron specimen (iSopromat, video lab 7)" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Torsion of a cast iron specimen](https://www.youtube.com/watch?v=E1RY7uMI_jE) (0:47). iSopromat.* Brittle: a few degrees of twist, then a clean break on the 45 degree helix.

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;margin:1rem 0;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/c1pdKquxLo8" title="Torsion of a steel specimen (iSopromat, video lab 8)" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*[Torsion of a steel specimen](https://www.youtube.com/watch?v=c1pdKquxLo8) (3:17). iSopromat.* Ductile: many turns of twist, then a flat tear across the section.

**The model:** $d = 10$ mm, length 80 mm, $T = 1$ N·m about the axis (1000 N·mm), chalk-like $E = 10$ GPa and $\nu = 0.24$. Targets: $\tau_{\max} = 5.09$ MPa, maximum principal stress 5.09 MPa at 45 degrees, twist 1.16 degrees. The stresses do not depend on $E$ or $\nu$; those change only the twist.

---

## 4 · Hand calculations (worked in your report)

**P-1.** For $d = 10$ mm and $T = 1$ N·m, $\tau_{\max} = 16T/(\pi d^3)$ in MPa. This is $\tau = Tr/J$ with $r = d/2$ measured from the centroid and $J = \pi d^4/32$ for a solid round section. A diameter left in millimeters cubed puts the answer off by a factor of one thousand. Two different lengths are in play: the torque is a force times the lever arm it acts on (in Lecture 2, the pedal force times the 170 mm crank), while the stress formula uses the bar's own outer radius, $r = d/2$: Shigley §3-12 writes it as $\tau_{\max} = Tr/J$ with $J = \pi d^4/32$ (Eq. 3-37 and 3-38, p. 127), and $16T/(\pi d^3)$ is the same thing with $r = d/2$ substituted. Here the torque is given, $r = 5$ mm.

**P-2.** For pure shear of size $\tau$: the two principal stresses, and the angle of the principal planes to the axis.

---

## 5 · Procedure

Work in pairs; swap driver and navigator at stage B. [The video](https://www.youtube.com/watch?v=HzHSXQVIxHg) (16:50) is the walkthrough; watch it before the session (required).

### Stage A: build the chalk stick and read its shear stress (0-15 min, 4 pts)

1. Start **Workbench**; in the Toolbox double-click **Static Structural**. (A first launch may pop an *ANSYS LICENSE MANAGER MESSAGE* about a license expiring in some days. It is a server notice. Click OK.)
2. **Tools → Options → Geometry Import**, and set the geometry editor to **SpaceClaim Direct Modeler**, then **OK**. Now double-click **Geometry** and SpaceClaim opens. (SOLIDWORKS route: build the same bar there, save it, right-click **Geometry → Import Geometry → Browse**, and skip to step 4.)
3. In SpaceClaim, sketch a **circle** on the grid with its center at the origin. Click **Dimension**, click the circle, place the dimension, then click the number and type `10`, and click away: the circle is now 10 mm. SpaceClaim works in millimeters by default. Click **Pull**, grab the face, and **while still holding the mouse button** type `80` and press **Enter**. Close SpaceClaim.
4. Double-click **Engineering Data**. Structural Steel is the material in the model. Under **Isotropic Elasticity** (you may have to click the expander to see it) change **Young's Modulus** to `1e10` Pa and **Poisson's Ratio** to `0.24`, chalk-like values. Return to the project.
5. Double-click **Model** to open Mechanical. **Set the unit system to millimeters first** (the **Units** menu, **Metric (mm, kg, N, s, mV, mA)**), because every number below is typed in millimeters and newton-millimeters. Select **Mesh**, set **Element Size** to `1.5`, right-click **Mesh → Generate Mesh**. The cylinder sweeps into hexahedral elements, bricks, which is what you want for reading surface stress. To rotate the view, hold the middle mouse button and drag; to pan, hold Ctrl and the middle button.
6. Select **Static Structural** in the tree, then either right-click **Insert → Fixed Support** and pick one flat **end face** and **Apply**, or pick the end face first and click **Fixed** on the **Environment** ribbon tab: it lands on the face you already had selected. Either way the support goes on an end cap, not the curved side. To reach the far end, rotate the view.
7. Right-click **Static Structural → Insert → Moment**, pick the **other end face**, **Apply**. Set **Define By = Components** (it opens in *Vector*, which has no place to type a direction) and type `1000` N·mm into the component along the bar's axis (Y in the video; check the triad in the corner of the graphics window). Typing `1` gives stresses a thousand times too small, and the model still solves.
8. Right-click **Solution → Insert → Stress → Maximum Shear**, then again **Insert → Stress → Maximum Principal**, then **Insert → Stress → Vector Principal**, and click **Solve**. 
9. Click **Maximum Shear Stress**. The deformed shape is exaggerated by default; on the **Result** ribbon tab set the scale to **True Scale**. The stress is largest all the way round the outer surface and zero on the axis. The **Maximum** in the details or the legend is the *numerical shear* for Table 1: about **5.15 MPa**.

### Stage B: the 45 degree direction (15-45 min)

*(Swap driver.)*

10. Click **Maximum Principal Stress**: about **5.19 MPa**, equal to the shear to within a percent, largest around the outer surface. Where there is shear stress there is principal stress of the same size, at 45 degrees, as shown in Mohr's circle.
11. **Vector Principal Stress** is difficult to read by default. On the **Result** ribbon tab, in the **Vectors** group, toggle off **Y Axis** and **Z Axis** so only the maximum principal (red, tension) arrows remain, then **zoom in** on the surface. Every red arrow now sits at **45 degrees to the axis**, all the way round. The bar is in tension along those arrows, and a brittle material opens perpendicular to the tension, so the crack runs along the 45 degree helix the arrows trace. **This is the screenshot your report needs.** Zoom in until the arrows are plainly visible, and capture only the part with its arrows on it.
12. For the twist, right-click **Solution → Insert → Deformation → Total** and **Solve** again. The moment end moves about 0.10 mm at the surface, a twist of about 1.16 degrees over 80 mm; on **Auto Scale** you can see the bar wind up and swell slightly (Poisson's ratio), then set it back to **True Scale**.
13. Back in Workbench, on the **Project** tab, **File → Save As** into a folder you can find again (your network home directory, or Downloads), with a name like `Lab_2_chalk_<netid>`. Then **File → Archive**, tick every box in the dialog, and save: that makes one `.wbpz` file that holds the geometry and the results.

### Upload, report and submit (45-50 min, and at home)

14. **Open the folder on GitHub** (required). Your course repository already has `labs/lab-02/`; open it. The video makes a folder by hand and calls it `lab_2`; use `lab-02`.
15. **Upload the archive** (required). In `labs/lab-02/`, **Add file → Upload files → choose your files**, pick the `.wbpz` you just saved, and **Commit changes**. Clicking the file on GitHub afterwards should offer to download it.
16. **Write the report with your partner** (required) in the [example format](../../labs/figures/lab02-report-example-format.pdf).
17. **Download the report as a PDF and upload it** (required) to the same `labs/lab-02/` folder, beside the archive. Each partner uploads the same PDF to their own repository.
18. **Canvas** (required): open the Lab 2 submission, paste the link to your `labs/lab-02/` folder, and submit.

---

## 6 · Data Tables

*Calculated* is the value from your own hand calculation; *numerical* is the finite element analysis (FEA) result Ansys reports.

### Table 1: shear stress at the surface, hand against Ansys

| Calculated shear (P-1), MPa | Numerical shear (Maximum Shear Stress result), MPa | Percent error |
|---:|---:|---:|
| | | |

Record beside it, for your own reference, the unit system Mechanical was in and the numbers behind the explanation: the maximum principal stress (about 5.19 MPa) and the angle of the arrows to the axis (45 degrees).

---

## 7 · Analysis

**A-1.** *(Table 1, required.)* The percent error between the calculated and the numerical shear.

**A-2.** *(The explanation under Figure 1, required.)* Why does chalk break at 45 degrees? What happens at the crack on the material level, and why does a ductile bar under the same twist tear straight across instead?

**A-3.** *(Conclusion.)* What you learned, and what you are curious about.

---

## 8 · Deliverables and scoring

**One report per pair**, written together in the [example format](../../labs/figures/lab02-report-example-format.pdf), exported as a PDF. **Each partner** uploads that PDF, with their own `.wbpz` archive beside it, to `labs/lab-02/` in their own repository. **Canvas:** paste the link to that folder on the Lab 2 submission, and nothing else. The report should contain:

- **Introduction** (required): about three lines on what the lab did.
- **Hand Calculations** (required): the shear equation, typed as an equation, and **Table 1** (calculated shear, numerical shear, percent error) with A-1 under it.
- **Ansys Results** (required): **Figure 1**, the zoomed vector principal plot with the arrows plainly visible and only the part in frame, and the A-2 explanation under it.
- **Conclusion** (required): A-3.

### Scoring (10 points, graded for accuracy)

| Item | Pts |
|---|---:|
| Stage A: the bar built as specified, P-1 worked with units, and Table 1 with the numerical shear within a few percent of it | 4 |
| Stage B: the vector plot zoomed and readable at 45 degrees, a correct explanation about tension planes and the helix, and the conclusion | 6 |

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- If the stresses do not depend on $E$, why did we enter chalk's modulus? (The twist: about 1.2 degrees here, about twenty times smaller with steel's modulus.)
- How hard is it to break a real stick? (Take classroom chalk as $d = 9.5$ mm with an ultimate shear strength of about 2 MPa: $T_{ult} = \tau_{ult}\,\pi d^3/16$ is about 0.34 N·m, about 70 N tangential at the surface, which is why two fingers can do it.)
- Where would you drill a hole in a shaft in torsion if you had to? (Near the center, where the stress is lowest, though a hole adds its own concentration: Lecture 7 on Fri Sep 18.)
- A Tootsie Roll left in the freezer breaks like chalk. What changed? (The ductile-brittle transition; Lecture 18 on Wed Oct 14 makes it precise.)
- Why a helix rather than a flat 45 degree cut? (A 45 degree plane meets a cylinder in an ellipse; the maximum tension direction rotates around the circumference, and the surface that stays perpendicular to it everywhere is a helicoid.)

---

