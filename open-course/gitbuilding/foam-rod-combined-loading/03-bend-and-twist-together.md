# Bend and twist together, then draw the Mohr's circle (6 minutes)

A gear or a pulley on a rotating shaft applies bending and torsion at the
same time, the combined-loading case of Shigley [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4) and of the
shaft-design chapters.

## Bend and twist

1. Turn the rod so B is on top and A is on the side.
2. Bend the rod into an arc with B on the outside of the bend, and twist it
   at the same time. Keep the twist modest: a large twist carries A and B
   around the rod, so B is no longer at the outer fiber and A is no longer
   near the neutral axis. If the elements have wandered, write down what you
   see, not what the table expects.
   - B, on the convex side: stretched along the axis by bending and sheared
     by torsion. Longer sides and non-right corners at once. That is a
     genuine combined σ and τ state.
   - A, on the side near the neutral axis of bending: mostly pure shear
     from torsion, with little axial stretch.
3. Roll the rod half a turn so B is on the concave side and repeat. B is
   now compressed and sheared.

| Element | Bending gives | Torsion gives | Combined shape |
|---|---|---|---|
| B, convex side | tension $\sigma = M c / I$ | shear $\tau = T c / J$ | |
| A, neutral axis | about zero | shear $\tau = T c / J$ | |
| B, concave side | compression | shear $\tau = T c / J$ | |

## Mohr's circle for the worst element

In your notes, for the element you judged most distorted:

1. Draw it with $\sigma_x$ from bending, $\tau_{xy}$ from torsion, and
   $\sigma_y \approx 0$.
2. Sketch the circle: center $C = \sigma_x / 2$, radius
   $R = \sqrt{(\sigma_x / 2)^2 + \tau_{xy}^2}$.
3. Read off $\sigma_{1,2} = C \pm R$ and $\tau_{\max} = R$, and get the
   principal direction from

   $$\theta_1 = \tfrac{1}{2}\, \operatorname{atan2}(2\tau_{xy}, \sigma_x)$$

   Use `atan2` with the arguments in that order rather than
   $\tan 2\theta_p = 2\tau_{xy} / \sigma_x$. The tangent form throws away the
   quadrant, so it cannot tell the tension side from the compression side
   and will hand you an angle 90° off half the time.
4. Check the sign against the rod. On the convex side $\sigma_x > 0$, and
   with a positive $\tau_{xy}$ the angle comes out between 0° and 45°. On the
   concave side $\sigma_x < 0$ with the same $\tau_{xy}$, and it comes out
   between 45° and 90°: the maximum-tension direction tilts the other way.
   Pure axial load put the principal directions at 0° (A stayed square),
   pure torsion put them at 45° (A′ stretched), and under combined load the
   direction sits in between, which is the tilted stretch you saw on B.

When a shaft problem asks for $\sigma' = \sqrt{\sigma^2 + 3\tau^2}$, the von
Mises stress of [§5-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/214[data-uuid-8d2915d4bd5c4e61a635c05b5d388b71]!/4) for this plane-stress case, the element it applies to is
B on the convex side of your rod.
