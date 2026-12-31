# Lab 2: Chalk in torsion, a finite element model against a hand calculation

## Purpose

Chalk twisted until it breaks does not break straight across. In this lab you
build that chalk stick as a finite element model in Ansys Workbench, check its
surface shear stress against the hand value, and make the software show the
direction of the largest tension. Finite element
analysis (FEA) splits a part into small elements and solves for the stress in
each; the hand value tells you whether the model is right, and the model shows
you what the hand value cannot.

**The demonstration from class.** A stick of chalk is pulled until it breaks,
and another is twisted until it breaks. Which way does each crack run,
compared with the stick's axis?

<details class="demo-video" markdown>
<summary>Play the video: Breaking chalk under tension and torsion (BYU Machine Design, on YouTube)</summary>
<iframe src="https://www.youtube-nocookie.com/embed/6IcgO29wcUk" title="Breaking chalk under tension and torsion" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" style="width:100%;max-width:640px;aspect-ratio:16/9;border:0"></iframe>

[Open it on YouTube](https://youtu.be/6IcgO29wcUk).
</details>

??? note "Answer"
    Pulled, the chalk breaks straight across, perpendicular to the axis, which
    is the direction of the largest tension. Twisted, it breaks along a
    45 degree spiral: the surface is in pure shear, and the largest tension
    acts at 45 degrees to the axis (H-2 below finds it). Chalk is brittle, so
    in both cases it breaks across the largest tension.

**Before the session (required):** watch the
[walkthrough video](https://www.youtube.com/watch?v=HzHSXQVIxHg) (16:50,
recorded by a teaching assistant) and work the hand calculations below. Every
click is in the [step-by-step tutorial](../../lab-02-chalk-torsion/index.html);
this page says what to do and why.

**Background (optional):** two testing-machine clips show both kinds of break:
[a cast iron specimen](https://www.youtube.com/watch?v=E1RY7uMI_jE) (brittle,
0:47) and [a steel specimen](https://www.youtube.com/watch?v=c1pdKquxLo8)
(ductile, 3:17), both from iSopromat. Shigley covers torsion in
[§3-12, p. 126][S3-12] and Mohr's circle in [§3-6, p. 102][S3-6].

## Hand calculations (in your report)

The model is a solid round bar, $d = 10$ mm and $l = 80$ mm, twisted by
$T = 1$ N m, with chalk-like $E = 10$ GPa and $\nu = 0.24$.

- **H-1.** The largest shear stress at the surface,
  $\tau_{\max} = Tr/J = 16T/(\pi d^3)$
  ([Shigley Eqs. (3-37) and (3-40), p. 127][E3-37]), where $r = d/2$ is the
  bar's outer radius and $J = \pi d^4/32$ its polar second moment of area.
- **H-2.** For that state of pure shear, the principal stresses and the angle of
  their planes to the bar's axis.
- **H-3 (optional).** The angle of twist, $\theta = Tl/(GJ)$
  ([Eq. (3-35), p. 126][E3-35]), with $G = E/(2(1 + \nu))$.

## What you do, and why

1. **Build the bar, 10 mm by 80 mm, and give it $E = 10$ GPa and
   $\nu = 0.24$.** It is the size of a stick of classroom chalk. $E$ and $\nu$
   change the twist but not the stress, which depends only on $T$ and $d$.
2. **Mesh it with hexahedral (brick) elements, starting at 1.5 mm.** Bricks
   swept along a round bar give a smooth stress at the surface, where the
   largest stress is; 1.5 mm is a first guess that you test in the decision
   below.
3. **Fix one end face.** It stands in for the hand holding one end of the
   chalk.
4. **Apply a 1 N m moment about the bar's axis to the other end face.** It is
   the torque in your hand calculation. In a millimeter unit system it is
   typed as 1000 N mm; typing 1 makes every stress a thousand times too small,
   and the model still solves.
5. **Solve for maximum shear stress, maximum principal stress and the vector
   principal stress plot.** The first is compared with H-1; the other two
   show where the tension is and which way it points.
6. **Make the decision below and record it.** A number read from a model is
   only as good as where it was read and how fine the mesh was.
7. **Zoom the vector plot until the tension arrows are plainly visible, and
   capture it.** The arrows are the evidence for the 45 degree spiral; a plot
   with arrows too small to see shows nothing.
8. **Save the project and make a Workbench archive (`.wbpz`).** The archive
   holds the geometry, mesh and results, so the grader can open your model.

## The decision you make: where to read the stress, and whether the mesh is fine enough

The model reports one maximum for the whole bar, and that maximum can sit where
the support or the load is applied, or where the mesh is coarsest. You choose
the section you read and defend it. Use these criteria:

- **Away from the ends.** Read where the result no longer depends on how the
  support and the moment are applied. A common rule is at least one diameter
  from either end face. Probe the shear stress along a line on the surface from
  one end to the other and say where it is flat.
- **Independent of the mesh.** Solve again with a different element size (for
  example 0.75 mm or 3 mm) and compare your reading. If it changes by less than
  2 percent, the coarser mesh is fine enough for this result.
- **Stated.** Report the section you chose, both element sizes and both
  readings, and the model's overall maximum and where it occurs if it is not
  at your section.

More than one section can earn full marks; the points are for the reasons you give.

## Deliverable (required)

One report per pair, at most three pages, written together in the
[lab report format](../../labs/lab-writeup-rubric.md) (its
[example layout](../../labs/figures/lab02-report-example-format.pdf) shows the
parts), as a PDF. Each partner uploads it with their own Workbench archive to
the `labs/lab-02/` folder of their course repository and submits the link to
that folder. The report is due in the week
after the lab; the day and time are listed on the
[Week 3 page](../week-03/index.md). The report contains:

- **Hand calculations:** H-1 and H-2 typed as equations, with units.
- **Table 1:** your hand shear stress, the model's shear stress at the section
  you chose, and the percent difference.
- **The decision:** the section, the two meshes and their readings, and why
  you trust the number in Table 1.
- **Figure 1:** the zoomed vector principal plot, with a short explanation
  under it: why does chalk break on a 45 degree spiral, and why does a ductile
  bar under the same torque tear straight across?
- **Conclusion:** what the agreement shows, and what it does not.
- **AI use:** the one line the
  [lab report format](../../labs/lab-writeup-rubric.md#what-a-report-contains)
  asks for.

| Scoring (10 points, graded for accuracy) | Points |
|---|---:|
| H-1 worked with units, and Table 1 within a few percent with the percent difference right | 3 |
| The decision: a section away from the ends, a second mesh, and a stated reason | 3 |
| Figure 1 readable at 45 degrees, and a correct explanation (tension on the 45 degree plane, brittle against ductile) | 3 |
| Conclusion | 1 |

<!-- shigley-links -->
[E3-35]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/14[data-uuid-c32ff8312b61439790c131d310f9a93c]/2[data-uuid-2f0da1185ee7449dac48bd95c84715bf]/2[data-uuid-0ada269c47bd47c0bd7707423ddf213e]/2/2/4[data-uuid-7cb609f8fdad489495a2c9235bdc2e02]
[E3-37]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4/2[data-uuid-15a9d78d08b1446cb871480aecdb85c1]/26[data-uuid-4a93923b499949a09fc8af8c222f2574]/2[data-uuid-1d3937441fe24ff3a62358ccd036a098]/2[data-uuid-c97fffca52624b56b1d92c99dca74c63]/2/2/4[data-uuid-b0f9e091ab1b4c55a241d923db3a7036]
[S3-12]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4
[S3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4
