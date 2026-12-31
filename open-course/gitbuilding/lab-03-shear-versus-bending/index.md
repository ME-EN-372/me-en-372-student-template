# Lab 3: Shear against bending, and how short a beam has to be before shear matters

**Lab:** 3 of 14  
**Duration:** 50 min  
**Format:** computer lab; pairs at adjacent stations, three beams per person, one report per pair  
**Shigley:** [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4) (bending stress, p. 114); [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4) (transverse shear in beams, p. 118)  
**Handout:** the purpose, the hand calculations, the decision you make, and what to hand in and how it is scored are in the [Lab 3 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-03/lab-3.html). This tutorial holds the clicks.

Read the handout before your section meets.


## Materials & Safety

**Software / accounts:** Ansys Workbench and Mechanical; a computer-lab login; GitHub access.

**Your start files (required):** the three STEP files in `labs/lab-03/` of your own course repository, named `lab03-beam-<length>mm.step`, with a short note listing your three lengths. They are the same beam, 100 mm wide and 100 mm deep, at three lengths chosen so that your section as a whole covers 50 mm to 10 m. Nobody else has your three files, so do not swap them with your partner.

**The section's workbook (required):** a shared spreadsheet with one row per beam, set up and linked by your instructor. You fill in two cells per beam.

- No food or drink at the workstations; save to your network home directory or a folder you can find again, not the desktop of a lab machine.

---

## The model, the same for every file

| Item | Setting |
|---|---|
| Geometry | your STEP file; 100 x 100 mm section, length along X, fixed face at X = 0 |
| Material | Structural Steel (the default). The stresses in this beam do not depend on the modulus; only the deflection does |
| Unit system in Mechanical | Metric (mm, kg, N, s, mV, mA), so stresses read in MPa |
| Mesh | Element Size 20 mm: five brick elements through the depth, and about 12 500 elements on the 10 m beam |
| Support | Fixed Support on one square end face |
| Load | Force on the other square end face, Define By Components, Y = -100 N |
| Results | Normal Stress (X Axis) and Shear Stress (XY Plane), on the whole beam and along two paths |

---

## Steps in this lab

1. [.](01-stage-a-your-longest-beam-the-theory-where-it-holds.md){step}
2. [.](02-stage-b-the-other-two-beams-and-the-class.md){step}
3. [.](03-upload-report-and-submit.md){step}
4. [.](04-record-your-data.md){step}
5. [.](05-what-to-hand-in.md){step}
