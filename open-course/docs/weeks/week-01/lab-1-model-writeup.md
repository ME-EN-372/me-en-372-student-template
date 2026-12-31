# Lab 1 model submission: FEA Onboarding (Th Sep 3)

Lab 1 has no written writeup (the sheet says so in its header), so this is the model of the two things a student hands in: the results file committed in the repository, and the Canvas writeup submission. Numbers marked *hand* are worked in the key; numbers marked *typical* are what a correctly built model on the lab image reads, taken from the sheet's prep checklist bands, since no reference run for this bracket is committed in the repository.

## What a TA looks for

Lab 1 is completion-graded (the instructor's rule of Thu Sep 3: the file anywhere in the repository plus the Canvas item is full credit). The bands below are for answering "what should it read", not for deducting.

| Row | Pts | Full | Partial | Zero |
|---|---:|---|---|---|
| Results file committed | 2 | a file in the repository carrying the Table 6-1 numbers, anywhere in the repository | a file committed but empty or without the numbers (ask for the numbers, then full credit) | no file in the repository and no upload sent to the instructor |
| Canvas submission complete | 8 | both blocks of Table 6-1, A-1 and A-2 answered in a sentence or two, the reflection sentence, a repository link that opens | a block or an answer missing (ask, then full credit) | not submitted |

Exit question: none for Lab 1. The reflection sentence is unscored and read.

The two most common "wrong" things, neither of which costs points: the legend maximum copied into a graded row (the row wants the probe at the drawn point), and a probe 2 value far from 18.8 MPa with a bright line in the plot (a load or support on an edge instead of the end face). Both are worth a comment back to the student, because Lab 2 grades accuracy.

## Model results file: `labs/lab-01/results-<netid>.md`

```
Lab 1 results, <name>, Thu Sep 3, 2026

Table 6-1, graded rows
- Von Mises at probe 1 (hole edge, flank, region B): 95 MPa
- Von Mises at probe 2 (top face, centerline, 75 mm from the support): 18.9 MPa
- Total deformation at probe 3 (center of the loaded end face): 0.41 mm

Table 6-1, diagnostic rows
- Global max von Mises on the legend: 160 MPa
- Region of the global max: A (the fixed end)
- Global max after the optional refinement: 215 MPa (probe 1 read 97 MPa, probe 3 read 0.41 mm on the same refined mesh)
```

Reading the numbers: probe 1 is *typical* (band 80 to 110 MPa; hand estimate about 96 MPa from 1.8 × 53.6 MPa on the net section); probe 2 is *hand* 18.8 MPa (band 17.5 to 20.0); probe 3 is *hand* 0.400 mm, and the solid model reads 0.40 to 0.43 mm. The global maximum is *typical* only in its behavior: order 100 to 200 MPa on the default mesh, sitting in region A, and rising by tens of percent on refinement while the two probes barely move. Its value is not graded and has no right answer.

## Model Canvas submission

**Table 6-1, graded rows:** 95 MPa at probe 1; 18.9 MPa at probe 2; 0.41 mm at probe 3.

**Table 6-1, diagnostic rows:** legend maximum 160 MPa, region A; after the optional refinement 215 MPa.

**Session checklist:** CAEDM login works and files are on the network home directory; Workbench launched with the license; SolidWorks launched with the license; organization invite accepted and repository opened; `labs/lab-01/results-<netid>.md` committed and carrying the numbers; demo model opened, solved, Table 6-1 recorded.

**A-1.** The highest stress that survives refinement is at the hole edge (region B), about 95 MPa, where the bending moment is already 75 percent of its value at the wall, the section has lost 12 of its 40 mm, and the hole concentrates what is left. The legend maximum sits at the fixed face (region A), which is a zero-radius restraint, so that number rises with every refinement and is a property of the mesh rather than of the bracket.

**A-2.** The animation's display scale factor was 200; the probe-3 deflection was 0.41 mm. The scale factor exaggerates the deformed shape so that a movement of a fraction of a millimeter can be seen on screen; the part itself moves 0.41 mm.

**Reflection:** "The number at the wall kept growing when I refined the mesh and the number at the hole did not, and I would have reported the wrong one."

**Repository link:** `https://github.com/ME-EN-372/me-en-372-<username>` (the file can be anywhere in it for Lab 1).
