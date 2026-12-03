# Lab 13: buckling of an I-beam in Ansys

Lab 13 meets Thu Dec 3. You find the loads at which a steel I-beam buckles with an Eigenvalue Buckling analysis, first with both ends pinned and then with one end fixed and the other free. It is a short model, and the rest of the lab period is for working on your project with your team.

Follow [the Lab 13 walkthrough video](https://youtu.be/b6orsvT_oVQ) (8 min). The start file is [`geometry/lab13-ibeam-straight.step`](../geometry/lab13-ibeam-straight.step).

**What to hand in (required):** this file, in your own repository, with the three screenshots below. Upload them to this folder and replace each `(add screenshot)` with one. Then paste the link to this file on the Canvas Lab 13 submission. Due Wed Dec 9 at 5:00 pm Mountain Time.

## Where each step is in the video

| Video time | Step |
|---|---|
| 0:06 | Find [`lab13-ibeam-straight.step`](../geometry/lab13-ibeam-straight.step) in your repository and open Workbench |
| 0:28 | Add a Static Structural system, then drag Eigenvalue Buckling onto its Solution cell |
| 0:38 | Import the geometry and open Model |
| 1:03 | Units: Metric (mm). Mesh: Element Size 4 mm, because the mode shapes depend on the mesh size |
| 1:31 | A Remote Displacement on the end face at Z = 1000 mm: X and Y Components 0, Z Component left Free |
| 1:52 | A Force on the same face: Z Component -1 N, which puts the beam in compression |
| 2:18 | A second Remote Displacement on the other end face: X, Y and Z Components 0, and Rotation Z 0 |
| 2:40 | Eigenvalue Buckling, Analysis Settings: Max Modes to Find 20 |
| 2:52 | Total Deformation under the Eigenvalue Buckling Solution, then Solve |
| 3:08 | Why Remote Displacements: each end acts as a pin, and the loaded end can still move along Z |
| 3:40 | The load multipliers. With a 1 N force, each one is a buckling load in newtons: 5,280 N for mode 1 |
| 4:03 | See a mode shape: click its bar in the Graph, then right-click and choose Retrieve This Result |
| 4:37 | Screenshot 1: the mode shape you like best |
| 4:59 | Screenshot 2: the Tabular Data, both ends pinned |
| 5:13 | Fixed-free: suppress both Remote Displacements, add a Fixed Support on the end opposite the Force, and solve again |
| 6:16 | Screenshot 3: the Tabular Data, fixed-free. Mode 1 is about a quarter of the pinned value |
| 7:01 | More mode shapes: not all of them are standing waves |

## 1. The mode shape you like best

Any mode, from either support case. Capture the whole graphics window with the legend and the load multiplier readable.

<img width="1626" height="739" alt="image" src="https://github.com/user-attachments/assets/9479596c-c3f4-4ebc-bb34-17ff7598e228" />


## 2. Load multipliers, both ends pinned

The Tabular Data with the load multiplier of each mode.

<img width="162" height="229" alt="image" src="https://github.com/user-attachments/assets/95eab869-a436-45cd-8791-a9e64679d7dd" />


## 3. Load multipliers, fixed-free

The Tabular Data again, after the Fixed Support replaces the two Remote Displacements.

(add screenshot)
