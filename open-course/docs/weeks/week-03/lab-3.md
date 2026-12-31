# Lab 3: Shear Versus Bending: How Short a Beam Has to Be Before Shear Matters

**Course:** ME EN 372, Machine Design &nbsp;|&nbsp; **Lab #:** 3 of 14 (Th Sep 17) &nbsp;|&nbsp; **Version:** 2.0 (2026-09-15)
**What this lab certifies:** you can build a finite element model and work a problem based on it, and you can decide from data when the simpler model is good enough
**Shigley sections:** [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4) (bending stress, p. 114); [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4) (transverse shear in beams, p. 118)
**Duration:** 50 min &nbsp;|&nbsp; **Format:** computer lab; pairs at adjacent stations, three beams per person, one report per pair
**Deliverable:** **Lab 3 report**, written with your partner in the [example format](../../lab-03-shear-versus-bending/figures/lab03-report-example-format.pdf). Each partner uploads the report as a PDF, with their own Workbench archive beside it, to `labs/lab-03/` in their own repository, and pastes that folder's link on the Canvas Lab 3 submission, due Wed Sep 23, 5:00 pm Mountain Time

> *Lecture 6 on Wed Sep 16 derived where a loaded beam carries its transverse shear: the shear stress is largest at mid-depth and close to zero at the top and bottom faces, which is where the bending stress is largest. Both stresses are in every loaded beam. The question is how long a beam has to be, compared with its depth, before the shear stress is small enough to leave out, and this lab answers it with the whole section's data. Each of you runs the same 100 N cantilever at three lengths, the section together covers 50 mm to 10 m, and the class workbook holds the answer.*

---

## 1 · Materials & Safety

**Software / accounts:** Ansys Workbench and Mechanical; CAEDM login; GitHub access.

**Your start files (required):** the three STEP files in `labs/lab-03/` of your own course repository, named `lab03-beam-<length>mm.step`. They are the same beam, 100 mm wide and 100 mm deep, at three different lengths chosen so that your section as a whole covers the range. That folder also holds a short note listing your three lengths. Clone the repository or open each file on GitHub and download it. Nobody else has your three files, so do not swap them with your partner.

**The class workbook (required):** one shared Excel file per lab section. The link is on the Canvas Lab 3 page. Each beam has its own row, with your name on it, and you fill in two yellow cells per beam.

**The report format:** the [example report](../../labs/figures/lab03-report-example-format.pdf), also available as a [Word file](../../labs/figures/lab03-report-example-format.docx) you can write into. Write it in whatever editor you like (Google Docs has an equation editor under Insert, then Equation) and export it as a PDF.

- No food or drink at the workstations; save to your network home directory or a folder you can find again, not the desktop of a lab machine.

---

## 2 · Learning Objectives

By the end of this session you should be able to:

1. Import a STEP file into Ansys Workbench, fix one end, load the other, and read the largest bending stress and the largest transverse shear stress from the solved model.
2. Compare both against the hand formulas $\sigma_{\max} = Mc/I$ and $\tau_{\max} = 3V/(2A)$, and say where in the beam each maximum sits and why the model's number is not exactly the formula's.
3. Combine your three beams with the rest of the section's, plot both stresses against beam length, and state the depth-to-length ratio below which the shear stress can be left out of a stress calculation.

---

## 3 · Background (read before lab)

![A cantilever beam of length L and square section b by h, fixed at the left end, loaded by P at the right end. The bending stress is largest on the top and bottom faces at the wall; the shear stress is largest on the neutral axis at every section.](../../labs/figures/lab03-beam-setup.png)

**The beam.** A square steel bar, $b = h = 100$ mm, fixed at one end and loaded by $P = 100$ N at the other, straight down. Its length $L$ is the only thing that changes between your three files, and between everyone in your section it runs from 50 mm to 10 m.

**Two stresses, from Lectures 5 and 6.** The load makes a bending moment that grows from zero at the free end to $M = PL$ at the wall, and a shear force $V = P$ that is the same at every section.

$$\sigma_{\max} = \frac{Mc}{I} = \frac{PL\,(h/2)}{bh^3/12} = \frac{6PL}{bh^2}$$

$\sigma_{\max}$ is the largest bending stress, on the top and bottom faces at the wall; $M = PL$ is the bending moment there; $c = h/2$ is the distance from the neutral axis to the surface; $I = bh^3/12$ is the second moment of area of the rectangle ([§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114).

$$\tau_{\max} = \frac{3V}{2A} = \frac{3P}{2bh}$$

$\tau_{\max}$ is the largest transverse shear stress, on the neutral axis, at every section along the beam; $V = P$ is the shear force; $A = bh$ is the section area. It is the peak of the parabola Lecture 6 derived, zero at the top and bottom faces ([§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118).

One of these grows with $L$ and one does not. That is the whole lab: the ratio of the two depends only on how deep the beam is compared with how long it is, and the section's data will show where the ratio becomes small enough to ignore.

**The model, the same for every file:**

| Item | Setting |
|---|---|
| Geometry | your STEP file; 100 x 100 mm section, length along X, fixed face at x = 0 |
| Material | Structural Steel (the default). The stresses in this beam do not depend on the modulus; only the deflection does |
| Unit system in Mechanical | Metric (mm, kg, N, s, mV, mA), so stresses read in MPa |
| Mesh | Element Size 20 mm: five brick elements through the depth, and about 12 000 elements on the 10 m beam |
| Support | Fixed Support on one square end face |
| Load | Force on the other square end face, Define By Components, Y = -100 N |
| Results | Normal Stress (X Axis) and Shear Stress (XY Plane); the Maximum of each |

**What "largest" means in the model.** The formulas give the largest stress a beam of this shape can have away from its ends. Ansys reports the largest stress anywhere in the part, and on every beam that is at the fixed face, where the support stops the material from moving sideways and the corners pick up a little extra. So expect the model's maximum to sit a bit above the hand value, and expect the gap to be worse on the short beams, where the fixed face and the loaded face are one element apart. That is not an error to fix. It is what a stubby beam does, and it is part of what the class plot shows.

---

## 4 · Hand calculations (worked in your report)

**P-1.** For each of your three lengths, $\sigma_{\max} = 6PL/(bh^2)$ in MPa, with $P = 100$ N and $b = h = 0.1$ m. Show units. Keep $L$ in metres; a length left in millimetres puts the answer off by a factor of one thousand.

**P-2.** $\tau_{\max} = 3P/(2bh)$ in MPa. It is the same number for all three beams; say why.

**P-3.** Divide P-2 by P-1 and simplify until only $h$ and $L$ are left. This is the formula the class plot tests.

---

## 5 · Procedure

Work in pairs at adjacent stations, each on your own three beams; swap who drives and who checks at stage B.

### Stage A: your longest beam, the theory where it holds (0-20 min, 4 pts)

1. Start **Workbench**; in the Toolbox double-click **Static Structural**.
2. Right-click **Geometry**, then **Import Geometry**, then **Browse**, and pick your **longest** beam file. (A first launch may pop an *ANSYS LICENSE MANAGER MESSAGE* about a license expiring in some days. It is a server notice. Click OK.)
3. Double-click **Model** to open Mechanical. **Set the unit system first**: the **Units** menu, **Metric (mm, kg, N, s, mV, mA)**. Every stress below is read in MPa. To rotate the view hold the middle mouse button and drag; to pan, hold Ctrl and the middle button; to see the whole beam, press the **Zoom to Fit** button.
4. Select **Mesh**, set **Element Size** to `20` mm, right-click **Mesh**, then **Generate Mesh**. The beam sweeps into bricks, five through the depth.
5. Select **Static Structural**, then right-click **Insert**, then **Fixed Support**. Pick **one square end face** (rotate to reach it; the status bar shows an area of 10 000 mm² when you have an end face and not a side) and **Apply**.
6. Right-click **Static Structural**, **Insert**, then **Force**. Pick the **other square end face**, **Apply**. Set **Define By** to **Components** and type `-100` N in the **Y** component. Check the triad in the corner of the graphics window: Y runs through the 100 mm depth, and the length runs along X. A force typed into X pulls the beam instead of bending it, and the model still solves.
7. Right-click **Solution**, **Insert**, **Stress**, **Normal**, and set its **Orientation** to **X Axis**. Then **Insert**, **Stress**, **Shear**, and set its **Orientation** to **XY Plane**. Click **Solve**.
8. Click **Normal Stress**. On the **Result** ribbon tab set the scale to **True Scale**. The **Maximum** in the Details panel is the largest bending stress: write it into Table 1 for this beam, and note where it sits (rotate to the fixed end: top and bottom faces, at the wall). This contour is **Figure 1** of the report. Zoom in on the fixed end so the colour band on the top face is readable, with only the beam in frame.
9. Click **Shear Stress**. Its Maximum is the largest shear stress; write it into Table 1. Look at a side face at mid-length: a band of one colour along the middle, and the top and bottom faces at nearly zero. That is the shear Lecture 6 derived, computed.
10. Draw the parabola. Right-click **Model**, **Insert**, **Construction Geometry**, then right-click it and **Insert**, **Path**. Set **Path Type** to **Two Points** and type the coordinates in millimetres: start at X = half your length, Y = `-50`, Z = `0`; end at X = the same, Y = `50`, Z = `0`. Right-click **Solution**, **Insert**, **Stress**, **Shear**, set **Orientation** to **XY Plane**, set **Scoping Method** to **Path** and pick the path, then **Solve**. The graph under the result window is the shear stress through the depth: about `0.015` MPa at mid-depth and about zero at both faces. Read the mid-depth value and the two face values into Table 2. This graph is **Figure 2** of the report.
11. Type your two maxima into the class workbook on the row that carries your name and this beam's file name: the yellow cells only, in MPa, exactly as the Details panel shows them.

### Stage B: the other two beams, and the class (20-45 min)

*(Swap who drives.)*

12. Back in Workbench, right-click the title bar of the **Static Structural** system and choose **Duplicate**. On the copy, right-click **Geometry**, **Replace Geometry**, **Browse**, and pick your **middle** beam file. Open **Model**. The support and the force usually stay on their faces; if either shows a question mark, click it, pick the end face again, and **Apply**. Check that the force is still `-100` N in Y. Generate the mesh and **Solve**.
13. Read the two maxima into Table 1 and into the workbook, as in steps 8, 9 and 11. Look where the shear maximum sits now.
14. Duplicate once more for your **shortest** beam and repeat. On a beam this short there is no mid-length to speak of: the loaded face and the fixed face are a few elements apart, and both maxima sit in the corners of the fixed face. Record them anyway. They are real numbers for this beam, and the point of the shortest rows in the class plot.
15. Open the class workbook's charts. Rows from the whole section fill in as people finish. On the first chart, one set of points climbs with length and one stays flat; on the second, the ratio falls as h/L falls. Note, with your partner, roughly the length and the h/L at which the shear points sit at one tenth of the bending points, and at one twentieth. A-2 asks for it, with your criterion stated.

### Upload, report and submit (45-50 min, and at home)

16. **Archive the project** (required). In Workbench, **File**, then **Save As** into a folder you can find again, with a name like `Lab_3_beams_<netid>`. Then **File**, then **Archive**, tick every box, and save: one `.wbpz` holding all three systems.
17. **Open the folder on GitHub** (required). Your course repository has `labs/lab-03/` with your three STEP files in it. In that folder, **Add file**, then **Upload files**, pick the `.wbpz`, and **Commit changes**.
18. **Write the report with your partner** (required) in the [example format](../../labs/figures/lab03-report-example-format.pdf), with the class plot from the workbook as Figure 3. The workbook fills in through the week, so take the plot for the report on the evening of Fri Sep 18 or later, when both sections have solved their beams, and say in the caption when you took it.
19. **Download the report as a PDF and upload it** (required) to the same `labs/lab-03/` folder, beside the archive. Each partner uploads the same PDF to their own repository.
20. **Canvas** (required): open the Lab 3 submission, paste the link to your `labs/lab-03/` folder, and submit.

---

## 6 · Data Tables

*Hand* is the value from your own calculation; *Ansys* is the finite element analysis (FEA) result Mechanical reports, the Maximum of the named result.

### Table 1: your three beams

| Beam | L (m) | h/L | Bending stress, hand (MPa) | Bending stress, Ansys max (MPa) | Shear stress, hand (MPa) | Shear stress, Ansys max (MPa) | Shear/bending, Ansys |
|---|---:|---:|---:|---:|---:|---:|---:|
| longest | | | | | | | |
| middle | | | | | | | |
| shortest | | | | | | | |

### Table 2: the shear stress through the depth at mid-length, longest beam

| Point on the path | Hand (MPa) | Ansys (MPa) |
|---|---:|---:|
| Top face | 0 | |
| Mid-depth (neutral axis) | 0.015 | |
| Bottom face | 0 | |

---

## 7 · Analysis

**A-1.** *(Table 1, required.)* For each beam, the percent error between the hand value and the Ansys maximum, for both stresses. Where in the beam did Ansys put each maximum, and why is the model's number above the formula's there? Which of your three beams agrees best with the formulas, and why is it that one?

**A-2.** *(The class plot, required.)* From your section's workbook: the beam length and the h/L at which the largest shear stress falls to one twentieth of the largest bending stress. State the criterion you used (5 percent is the usual one; say so if you chose another) and read the value off the class data, then compare it with what P-3 predicts.

**A-3.** *(Required.)* Of your own three beams, for which could you have skipped the shear calculation entirely, and for which would leaving it out have been a mistake? One sentence each.

**A-4.** *(Conclusion.)* What you learned, and what you are curious about.

---

## 8 · Deliverables and scoring

**One report per pair**, written together in the [example format](../../labs/figures/lab03-report-example-format.pdf), exported as a PDF. **Each partner** uploads that PDF, with their own `.wbpz` archive beside it, to `labs/lab-03/` in their own repository. **Canvas:** paste the link to that folder on the Lab 3 submission, and nothing else. The report should contain:

- **Introduction** (required): about three lines on what the lab did.
- **Hand Calculations** (required): the two stress equations typed as equations, the P-3 ratio, and **Table 1** for both partners' beams (six rows), with A-1 under it.
- **Ansys Results** (required): **Figure 1**, the bending stress contour on one partner's longest beam, zoomed on the fixed end with only the beam in frame; **Figure 2**, the shear stress through the depth at mid-length from the path (Table 2 beside it); and one paragraph on where each maximum sits and why.
- **Class Results** (required): **Figure 3**, the section's plot of both stresses against beam length from the workbook, with log axes, and the A-2 paragraph with your h/L conclusion and the A-3 sentences.
- **Conclusion** (required): A-4.

### Scoring (10 points, graded for accuracy)

| Item | Pts |
|---|---:|
| Stage A: the longest beam built as specified, P-1 and P-2 worked with units, Table 1 and Table 2 rows for it within a few percent of the hand values, Figures 1 and 2 readable | 4 |
| Stage B: all six beams in Table 1 and in the workbook, the class plot as Figure 3, the h/L conclusion read from the data with the criterion stated and compared with P-3, A-1 and A-3 answered, and the conclusion | 6 |

---

## 9 · Wrap-up / Debrief Prompts (instructor-led)

- Which number in Table 1 stayed the same across all three beams, and which one changed by a factor of two hundred across the section? (The shear stress is $3P/(2A)$ for every length; the bending stress is proportional to $L$.)
- The ratio of the two is $h/(4L)$. At $L = 10h$ that is 2.5 percent. Ask the room where their section's data crosses 5 percent, and whether the short beams sat on the line or above it. (Above it: on the stubby beams both maxima live in the corners of the fixed face, and the formulas are not the right model there anyway.)
- Ansys put every maximum at the fixed face. Is the wall a place the formulas describe? (No. The support restrains the sideways strain the rest of the beam is free to have, and the corners are singular: refine the mesh there and the number keeps climbing. The mid-length path reads the textbook number because it is away from both ends.)
- Where in a machine is a beam short and deep? (A gear tooth, a bolt in single shear, a shaft between a bearing and a gear hub, a key. Lab 8 measures one of them.)
- The 10 m beam deflects about 20 mm under 100 N. Would a 3 m version of the same beam deflect a twenty-seventh of that? (Yes, $PL^3/(3EI)$. Lecture 12 comes back to it.)

---

