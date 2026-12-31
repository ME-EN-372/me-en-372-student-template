# Record your data and reconcile

Fill these in as you go. The reconciliation below is what the lab writeup is built on.

## Data Tables

### Table 6-1: Demo-model results (one per pair)

**Graded rows.** Each is a probe at a numbered point on the §3 drawing, and each has a converged value that a finer mesh will not move by much.

| Quantity | Value | Units |
|---|---:|---|
| Von Mises stress at probe point 1 (hole edge, at the **flank** where it meets the top face, 90 degrees around from the support side, region B on the drawing) | | MPa |
| Von Mises stress at probe point 2 (top face, on the centerline, 75 mm from the support) | | MPa |
| Total deformation at probe point 3 (center of the loaded end face) | | mm |

**Diagnostic rows, recorded but not graded on value.**

| Quantity | Value | Units |
|---|---:|---|
| Global max von Mises reported by the legend | | MPa |
| Region the global max sits in (A/B/C/D) | |  |
| Global max after the optional refinement (step 18; leave blank if you did not run it) | | MPa |

### Session checklist (tick as you go; you report these on the Canvas lab writeup submission)

| Item | Done |
|---|---|
| CAEDM login works; files saved to network home directory | |
| Ansys Workbench launches, license OK | |
| SolidWorks launches, license OK | |
| Org invite accepted and course repository opened (A0 Part 2) | |
| `labs/lab-01/results-<netid>.md` committed (step 4) and carrying your numbers (step 21) | |
| Demo model opened, solved, Table 6-1 recorded | |

---

## Analysis

_Discuss in pairs; jot two-sentence answers on the Canvas lab writeup submission._

These two are discussion prompts; jot your answers on the same Canvas lab writeup submission.

**A-1.** Look at your von Mises plot. In one or two sentences, explain where the highest trustworthy stress sits, using the two competing effects: bending moment growing toward the support versus the net-section loss and stress concentration at the hole. (The legend maximum at the fixed support is not the answer; §3 says why.)

**A-2.** The animation in step 17 showed the part swinging visibly, and Table 6-1 says the free end really moved a fraction of a millimeter. Write down both numbers, the display scale factor and the probe-3 deflection, and say in one sentence what the scale factor is for.

---
