# Lab 3: Shear Versus Bending: How Short a Beam Has to Be Before Shear Matters

**Lab:** 3 of 14 (Th Sep 17)  
**Duration:** 50 min  
**Format:** computer lab; pairs at adjacent stations, three beams per person, one report per pair  
**What this lab certifies:** you can build a finite element model and work a problem based on it, and you can decide from data when the simpler model is good enough  
**Shigley:** [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4) (bending stress, p. 114); [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4) (transverse shear in beams, p. 118)  
**Deliverable:** **Lab 3 report**, written with your partner in the [example format](/lab-03-shear-versus-bending/figures/lab03-report-example-format.pdf). Each partner uploads the report as a PDF, with their own Workbench archive beside it, to `labs/lab-03/` in their own repository, and pastes that folder's link on the Canvas Lab 3 submission, due Wed Sep 23, 5:00 pm Mountain Time

> *Lecture 6 on Wed Sep 16 put the foam beam with the grid on it under a transverse load: the squares distort most at mid-depth and hardly at all at the top and bottom faces, which is where the bending stress is largest. Both stresses are in every loaded beam. The question is how long a beam has to be, compared with its depth, before the shear stress is small enough to leave out, and this lab answers it with the whole section's data. Each of you runs the same 100 N cantilever at three lengths, the section together covers 50 mm to 10 m, and the class workbook holds the answer.*

Read this page before your section meets. Nothing is due before the session.


## Materials & Safety

**Software / accounts:** Ansys Workbench and Mechanical; CAEDM login; GitHub access.

**Your start files (required):** the three STEP files in `labs/lab-03/` of your own course repository, named `lab03-beam-<length>mm.step`. They are the same beam, 100 mm wide and 100 mm deep, at three different lengths chosen so that your section as a whole covers the range. That folder also holds a short note listing your three lengths. Clone the repository or open each file on GitHub and download it. Nobody else has your three files, so do not swap them with your partner.

**The class workbook (required):** one shared Excel file per lab section. The link is on the Canvas Lab 3 page. Each beam has its own row, with your name on it, and you fill in two yellow cells per beam.

**The report format:** the [example report](figures/lab03-report-example-format.pdf), also available as a [Word file](figures/lab03-report-example-format.docx) you can write into. Write it in whatever editor you like (Google Docs has an equation editor under Insert, then Equation) and export it as a PDF.

- No food or drink at the workstations; save to your network home directory or a folder you can find again, not the desktop of a lab machine.

---

## Learning Objectives

By the end of this session you should be able to:

1. Import a STEP file into Ansys Workbench, fix one end, load the other, and read the largest bending stress and the largest transverse shear stress from the solved model.
2. Compare both against the hand formulas $\sigma_{\max} = Mc/I$ and $\tau_{\max} = 3V/(2A)$, and say where in the beam each maximum sits and why the model's number is not exactly the formula's.
3. Combine your three beams with the rest of the section's, plot both stresses against beam length, and state the depth-to-length ratio below which the shear stress can be left out of a stress calculation.

---

## Background

_Read before lab._

![A cantilever beam of length L and square section b by h, fixed at the left end, loaded by P at the right end. The bending stress is largest on the top and bottom faces at the wall; the shear stress is largest on the neutral axis at every section.](figures/lab03-beam-setup.png)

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

## Hand calculations

_Worked in your report._

**P-1.** For each of your three lengths, $\sigma_{\max} = 6PL/(bh^2)$ in MPa, with $P = 100$ N and $b = h = 0.1$ m. Show units. Keep $L$ in metres; a length left in millimetres puts the answer off by a factor of one thousand.

**P-2.** $\tau_{\max} = 3P/(2bh)$ in MPa. It is the same number for all three beams; say why.

**P-3.** Divide P-2 by P-1 and simplify until only $h$ and $L$ are left. This is the formula the class plot tests.

---

## Steps in this lab

1. [.](01-stage-a-your-longest-beam-the-theory-where-it-holds.md){step}
2. [.](02-stage-b-the-other-two-beams-and-the-class.md){step}
3. [.](03-upload-report-and-submit.md){step}
4. [.](04-record-your-data.md){step}
5. [.](05-what-to-hand-in.md){step}

