[12-inch ruler]:Parts.yaml#Ruler12in
[C-clamp]:Parts.yaml#CClamp2in
[V-groove block]:Parts.yaml#VGrooveBlock
[kitchen scale]:Parts.yaml#KitchenScale
[worksheet]:Parts.yaml#Worksheet

# Ruler Column Buckling: Four Euler End Conditions

**Course:** ME EN 372, Machine Design  
**Activity:** BK-01 · Builds: buckling prediction · Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4)  
**Duration:** 50 min (long form) or 15 min (short form, skip quantitative tests)  
**Group size:** pairs

## Background: what is buckling?

Before you start, watch this short overview. **Buckling** is a failure mode
that occurs in columns and other members loaded in compression: a sudden
change in deformation that happens at a certain **critical load**
$P_{\mathrm{cr}}$. The video covers the key topics this lab is built around, 
**Euler's formula**, the effect of **end conditions**, and related ideas like
column slenderness, inelastic buckling, and the buckling of shells and plates.

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:720px;margin:0 auto 1em;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/21G7LA2DcGQ" title="Understanding Buckling. The Efficient Engineer" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

*Video: ["Understanding Buckling"](https://youtu.be/21G7LA2DcGQ) by The Efficient Engineer.*

### More videos

If you want to see the experiment and the underlying simulations in more
detail:

**Physical demo, ME 3501L: Column Buckling Experiment (CPP Mechanical Engineering)**

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:720px;margin:0 auto 1em;">
<iframe style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" src="https://www.youtube-nocookie.com/embed/Kq6Zl2_Mxbo" title="ME 3501L: Column Buckling Experiment" frameborder="0" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

![Side-by-side comparison of pinned-pinned (S-curve deflection) vs fixed-pinned (single-bulge deflection) boundary conditions, with close-ups of the dimple (pinned) and deep-hole (fixed) fixture faces](images/ME-3501L-Column-Buckling-Experiment-snapshots.png)

*Comparison of pinned-pinned vs. fixed-pinned boundary conditions. Frames from
[ME 3501L: Column Buckling Experiment](https://www.youtube.com/watch?v=Kq6Zl2_Mxbo),
a Cal Poly Pomona video, reproduced here with credit; this figure is not covered
by the site's Creative Commons license.*

- **Finite element analysis (FEA) simulation in Abaqus**, [Buckling of Columns (Euler!)](https://youtu.be/GqO3e5SjG90) by Dr. Jawed Qureshi: eigenvalue buckling of a column with varying length and end conditions.
- **FEA simulation in Ansys**, [Eigenvalue Buckling, Column buckling](https://youtu.be/RqxNTxqtadM) by Matej Dević: the same analysis in Ansys Mechanical.

## What you will build / measure

You will physically realize each of the four standard Euler end conditions on a
12-inch steel ruler, measure the critical buckling load $P_{\mathrm{cr}}$ in
each case with a flat-platform digital [kitchen scale]{Qty: 1, Cat: tool}, and
compare your measurements to the theoretical $1 / K^2$ ratios.

![Four standard Euler column end conditions, drawn as schematic columns with their first buckling mode shapes (dashed red)](images/euler-end-conditions.svg)

*Course drawing.*

**Figure 1.** The four standard Euler column end conditions, in the same
order the lab will measure them:
**(a)** fixed-fixed, $K = 0.5$, $P_{\mathrm{cr}} \times 4.0$;
**(b)** fixed-pinned, $K \approx 0.7$, $P_{\mathrm{cr}} \times 2.04$;
**(c)** pinned-pinned, $K = 1.0$, $P_{\mathrm{cr}} \times 1.0$ (reference);
**(d)** fixed-free (cantilever), $K = 2.0$, $P_{\mathrm{cr}} \times 0.25$.
Ratios are relative to the pinned-pinned baseline.
Dashed red curves show the first buckling mode shape.

> **Euler's formula:**
>
> $$P_{\mathrm{cr}} = \frac{\pi^2 E I}{(K L)^2}$$
>
> where:
>
> - $P_{\mathrm{cr}}$ = critical (Euler) buckling load (lb)
> - $E$ = Young's modulus of the column material (30 × 10⁶ psi for steel)
> - $I$ = second moment of area of the cross-section about the buckling axis (in⁴); for a rectangular ruler of width $b$ and thickness $h$, $I = b h^3 / 12$ about the thin axis
> - $K$ = effective-length factor (depends on end conditions: 0.5, 0.7, 1.0, 2.0; see figure above)
> - $L$ = unsupported length of the column (in)

## FEA: the four mode shapes, simulated

Before (or after) you measure, here is what the four end conditions look like
when simulated. The animation below shows **eigenvalue (linear) buckling FEA**
of *this exact ruler*, run with two independent finite-element solvers
(OpenSeesPy and CalculiX). Notice how the
**mode shape** changes with the end conditions. Your physical ruler should
adopt these same shapes when it buckles. Both solvers predict
$P_{\mathrm{cr}}$ within a few percent of the Euler closed-form value you will
calculate in this activity (and of each other), which is the kind of cross-check that
motivates the course's FEA outcome.

![Animated eigenvalue buckling FEA of the ruler for all four end conditions, computed with two finite-element solvers](images/buckling_composite.gif)

*Course figure, generated by docs/fea/buckling/buckling_viz.py.*

**Figure 2.** Columns left-to-right: pinned-pinned, fixed-fixed,
fixed-pinned, fixed-free. Each row is the same ruler solved with a different
finite-element program, so the matching shapes are an independent cross-check:

- **Top row, [OpenSeesPy](https://pypi.org/project/openseespy/) "(tangent-K)"**:
  OpenSeesPy is the Python interface to
  <a href="https://opensees.berkeley.edu/" target="_blank">OpenSees</a>, the open-source structural
  finite-element framework from UC Berkeley. "Tangent-K" is its route to the
  buckling load: it assembles the column's **tangent stiffness matrix**
  (elastic stiffness $K_e$ plus load-dependent geometric stiffness
  $K_g$) and solves the eigenvalue problem
  $K_e \phi = P_{\mathrm{cr}} K_g \phi$. The FEA version of
  finding where Euler's column first loses stiffness. This row draws the
  beam-model **centerline** of the ruler.
- **Bottom row, [CalculiX](https://www.calculix.de/) "mesh (\*BUCKLE)"**:
  CalculiX is a free finite-element package that uses Abaqus-style input
  files.
  [`*BUCKLE`](https://web.mit.edu/calculix_v2.7/CalculiX/ccx_2.7/doc/ccx/node167.html)
  is the keyword in that input file that requests a linear (eigenvalue)
  buckling step. The same analysis type commercial codes like Abaqus and
  ANSYS run. "Mesh" means this row animates CalculiX's actual **element
  mesh** (the ruler's cross-section, thickness exaggerated for visibility)
  rather than a centerline.
- The label $P = 1.00\,P_{\mathrm{cr}}$ under each row is the applied load as a
  multiple of that solver's predicted critical load $P_{\mathrm{cr}}$. The
  animation sweeps the load just past critical (up to $1.05\,P_{\mathrm{cr}}$):
  below 1.00 the column stays straight, and the sideways bow grows only once
  the load crosses $P_{\mathrm{cr}}$. The bifurcation you will feel in the lab.

The per-condition animation reappears on each test page. Source code and the
full numeric comparison live in `docs/fea/buckling/`.

## Practical notes

- **Swap out a kinked ruler.** A ruler that has taken a permanent set has a
  different *I* and a different history, so it gives a low reading and teaches
  the wrong lesson. Bin it rather than passing it to the next pair.
- **Do not steady the column mid-span with a finger while it is loaded.** A
  touch there acts as a lateral brace and raises the load you are trying to
  measure.
- **Check the capacity printed on your scale before the first test.** On a
  15 kg / 33 lb scale, the largest predicted load here, about 26 lb
  (fixed-fixed), is within range: stop at 30 lb. The supplier row in the
  parts list buys a 10 kg / 22 lb scale, and on that one the 26 lb
  fixed-fixed prediction is over-range: stop at 20 lb and observe the
  fixed-fixed case qualitatively instead of loading it to a reading. If the
  reading passes the ceiling with no bow, release and check that the ends
  are seated and the ruler is bowing about its weak axis.


## Where this shows up again

Once you have done this, you will start seeing it everywhere. Section 5 of the [everyday-examples guide](../everyday-examples/#5-buckling-of-slender-compression-members) collects the ones you already own: buckling of slender compression members. Photograph what you find and bring it to class.

The same physics turns up in more than one of the course's case studies: **the Quebec Bridge**, a compression chord that failed under a dead load nobody rechecked; **the Hartford Civic Center roof**, deflections measured at twice the prediction and dismissed as normal; **the I-35W gusset plates**, plates that were half the thickness the drawings should have called for. When we get to them, you will have already held the mechanism in your hands.


## Steps in this guide

1. [.](01-warm-up.md){step}
2. [.](02-setup.md){step}
3. [.](03-test-pinned-pinned.md){step}
4. [.](04-test-fixed-fixed.md){step}
5. [.](05-test-fixed-pinned.md){step}
6. [.](06-test-fixed-free.md){step}
7. [.](07-analysis.md){step}

---

📄 **Printable PDF:** [ruler-buckling-lab.pdf](ruler-buckling-lab.pdf)
(auto-generated by `gitbuilding build-pdf` on every Netlify deploy, share
this link with students who want a single-file copy).

📝 **Worksheet layout:**
[ruler-buckling-worksheet.pdf](ruler-buckling-worksheet.pdf) shows the tables to
reproduce: the warm-up questions, ruler geometry, the three measured $P_{\mathrm{cr}}$
trials per end condition, and the A-1-A-5 analysis. Type them into
[`scratch/ruler-buckling.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one partner's repository; nothing is printed or
handed in.
