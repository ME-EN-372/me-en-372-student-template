# Pull it, then twist it (6 minutes)

Before each load, sketch what you expect A, A′ and B to do. Then load the
rod and hold it while you look.

## Axial

1. Grip the rod near both ends and pull straight apart, slowly, keeping it
   straight.
   - A and B get longer along the axis and slightly narrower. They are
     rectangles now, but every corner is still a right angle: no shear on
     those faces.
   - A′ distorts too. Its corner angles change even though you pulled
     straight, because a 45° face in a uniaxial state carries shear
     $\tau = \sigma / 2$ along with a normal stress of $\sigma / 2$. That
     $\sigma / 2$ is the largest shear anywhere in the state, which is why the
     45° plane matters when ductile metals yield.
   - The rings stay parallel, just farther apart.
2. Push the ends together gently. A and B get shorter and fatter, the
   mirror of tension. Push harder until the rod bows sideways: that is
   buckling, and from that moment the elements stop deforming uniformly, the
   concave side compressing more than the convex side. Back off.

Axial load produces normal stress only on axis-aligned faces,
$\sigma = F / A$, the same at A and B, and the surviving right angles are
the sign of zero shear there. The slight narrowing in tension is the Poisson
effect.

## Torsion

1. Grip the ends and twist them in opposite directions, with no pull and no
   bend.
   - The lines along the length become helices.
   - A (and B, check it) shears from a square into a rhombus: the sides
     barely change and the corners are no longer 90°. That angle change is
     the shear strain γ.
   - A′, the square drawn at 45°, does the opposite. One pair of sides
     lengthens, the perpendicular pair shortens, and its corners stay nearly
     square. It becomes a rectangle, not a rhombus: tension along one 45°
     direction and compression along the other, with no shear on those
     faces.
   - The rings stay round, stay the same distance apart, and do not tilt.
     Cross-sections rotate rigidly.
2. Reverse the twist. A shears the other way and A′ swaps its stretched and
   shortened sides.

| Observation | Sketch or note |
|---|---|
| Axis line shape under twist | |
| Element A corner angles | |
| Element A′: which pair of sides lengthened | |
| Rings distorted? | |

Torsion puts the surface element in pure shear, $\tau = T c / J$ on the
axial and circumferential faces with zero normal stress. Rotate the frame
45° and the same state is $\sigma_1 = +\tau$ and $\sigma_3 = -\tau$ with zero
shear, which is what A′ showed you. Its Mohr's circle is centered at the
origin with radius τ, and that is why brittle shafts such as chalk and cast
iron crack along 45° helices while ductile shafts shear off flat (Shigley
[§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4)).
