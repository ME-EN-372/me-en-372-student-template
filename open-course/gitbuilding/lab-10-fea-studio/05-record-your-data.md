# Record your data and reconcile

Fill these in as you go. The reconciliation below is what the lab writeup is built on.

## Data Tables

### Model setup log

| Field | Entry |
|---|---|
| Geometry deviations from the posted scope (defeatured items) | |
| Material used (name, E, ν, S_y; and density if gravity or inertia is on) | |
| Load applied (magnitude, distribution) / matches Lab 9? | / ☐ Y ☐ N (deviation logged) |
| boundary conditions (BCs) applied / matches Lab 9? | / ☐ Y ☐ N (deviation logged) |
| Sanity sweep: deformed shape ☐ &nbsp; reactions balance ☐ &nbsp; displacement plausible ☐ | |

### Convergence checkpoint (committed before you leave)

| Run | Elements | Checkpoint quantity (units) | % change vs. previous |
|---:|---:|---:|---:|
| 1 (default) | | | n/a |
| 2 | | | |
| 3 | | | |
| 4 (if needed) | | | |

Trend call: ☐ converging &nbsp; ☐ still moving (plan: ____________ ) &nbsp; ☐ singular at ____________ (fix: ____________ )
Hot-spot location vs. team's P-1 predictions: ______________________ &nbsp;&nbsp; **Committed at:** ______

### First reconciliation row

| Hand calc (Lab 9) | Best finite element analysis (FEA) value | % difference | Front-runner cause (if > ~25%) |
|---:|---:|---:|---|
| | | | |

---

## Analysis

_Finish as a team before uploading; feeds P3 directly._

**A-1.** *(Reconciliation, individual.)* Was your P-1 hot-spot prediction right? If the FEA maximum appeared somewhere else, state what feature you under-weighted. Was your P-2 bracket (higher/within/lower ±25%) correct. And does your one-sentence reason survive contact with the result?

**A-2.** *(Team.)* If your trend call was "singular": what geometry fix will you make before P3, and how will you show the fixed model converges? If "converging": state the mesh (element count + local sizing) you will freeze for the P4 production runs, and why it's enough.

**A-3.** *(Team.)* Write the one-paragraph "model description" for P3: idealized geometry (what was removed and why), material values used, load and BCs (traceable to the posted scope), and the convergence evidence. This paragraph should let a stranger rebuild your model.

---
