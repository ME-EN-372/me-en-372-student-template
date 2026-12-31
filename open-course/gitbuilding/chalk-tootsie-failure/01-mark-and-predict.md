[chalk]:Parts.yaml#Chalk
[Tootsie Rolls]:Parts.yaml#TootsieRolls
[marker]:Parts.yaml#Markers

# Mark stress elements and commit to an answer (4 min)

Take two sticks of [chalk]{Qty: '2 per student', Cat: part} and two
[Tootsie Rolls]{Qty: '2 per student', Cat: part} (leave the Tootsie Rolls wrapped). Label
them with a [marker]{Qty: 1, Cat: tool}: **T** for the torsion specimens,
**B** for the bending specimens. The marked specimens are not food;
fresh ones at the door.

## Draw the stress elements

1. On each specimen draw a **straight longitudinal line** end to end, parallel
   to the axis. (On the Tootsie Roll, draw on the wrapper.) It is a reference
   axis: after the break, you measure the fracture surface's angle against it.

   Do not expect to watch it shear into a helix on the chalk. Chalk has almost
   no strain before it fractures, so the line will look straight right up
   until the stick lets go. On the Tootsie Roll the line does wind up
   visibly, but remember you drew it on the **wrapper**, so what you are
   watching is mostly the wrapper turning, not the candy straining.
2. Midway along each specimen, draw a small **square stress element**
   (~1/4 in) with two sides parallel to the axis and two sides
   circumferential. This square represents the stress element you draw in
   every Chapter 3 problem, now it's on a real surface.
3. Lightly add a small **diamond** (a square rotated 45°) next to the square.
   These are the planes the principal stresses act on.

## Fill in the prediction table

With your neighbor, fill in the prediction table **before touching anything**.
For each case, sketch the loaded stress element (which arrows act on which
faces?) and predict the orientation of the failure surface: **flat and
perpendicular to the axis**, **45° spiral/diagonal**, or **something else**.

| Specimen | Load | Stress on the element (your sketch) | Predicted failure plane |
|---|---|---|---|
| Chalk **T** | Torsion (twist) | | |
| Tootsie Roll **T** | Torsion (twist) | | |
| Chalk **B** | Bending | | |
| Tootsie Roll **B** | Bending | | |

Commit the table to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your repository (a photo of it is fine) before anything is twisted. Nobody is graded on getting it right.

## What this shows

The square element on the surface *is* the plane-stress element from lecture:
in torsion its axial and circumferential faces carry pure shear $\tau = T c / J$
and zero normal stress, while the 45° diamond's faces carry pure normal
stresses $\sigma_1 = +\tau$ and $\sigma_3 = -\tau$ and zero shear.

The loading is what puts **both** of those candidate planes on the table at
once, in the same specimen at the same moment. What it does not do is choose
between them. That choice is the material's: does this one give way first in
shear (ductile) or in tension (brittle)? That is what you are predicting.
