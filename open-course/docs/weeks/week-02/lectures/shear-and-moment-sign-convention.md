# Shear and moment sign convention: which way is positive, and four worked beams

Optional, about 15 minutes. For each beam, predict the sign of V just right of the left end; then draw V and M for Beam 3, check that both diagrams close, and compare signs with the lines below.

## Definitions

<p style="margin-left:2em">\(\displaystyle x \equiv \text{distance along the beam from its left end}\)</p>

<p style="margin-left:2em">\(\displaystyle \text{cut at } x \equiv \text{the beam sliced at } x \text{ into a left piece and a right piece}\)</p>

<p style="margin-left:2em">\(\displaystyle V \equiv \text{shear force at the cut: the transverse force one piece passes to the other}\)</p>

<p style="margin-left:2em">\(\displaystyle M \equiv \text{bending moment at the cut: the couple one piece passes to the other}\)</p>

<p style="margin-left:2em">\(\displaystyle V > 0 \equiv \text{up on the left face of a slice and down on the right face, so the slice turns clockwise}\)</p>

<p style="margin-left:2em">\(\displaystyle M > 0 \equiv \text{the slice sags (concave up); bottom fibers in tension}\)</p>

<p style="margin-left:2em">\(\displaystyle M &lt; 0 \equiv \text{the slice hogs (concave down); top fibers in tension}\)</p>

![Four slices: V positive and M positive, V positive and M negative, V negative and M positive, V negative and M negative. Positive V is up on the left face and down on the right face; positive M is clockwise on the left face and counterclockwise on the right face, which sags the slice](../../../static/shear-moment-signs/sign-convention.png)

At a cut, positive V acts down on the left piece and up on the right piece; positive M sags either piece.

<p style="margin-left:2em">\(\displaystyle F_{\text{up}} \equiv \text{a vertical force on the beam, counted positive upward; a load pointing down is negative, and a reaction is a force like any other}\)</p>

<p style="margin-left:2em">\(\displaystyle d \equiv \text{the horizontal distance from a vertical force to the cut, always positive}\)</p>

<p style="margin-left:2em">\(\displaystyle w \equiv \text{distributed load per unit length, positive downward (Shigley writes } q \text{, positive upward)}\)</p>

## Equations

Static equilibrium, for the reactions:

<p style="margin-left:2em">\(\displaystyle \sum F_y = 0\)</p>

<p style="margin-left:2em">\(\displaystyle \sum M_{\text{any point}} = 0\)</p>

Shear at a cut, from either piece (the sign flips between the two sides):

<p style="margin-left:2em">\(\displaystyle V(x) = \sum F_{\text{up}}\ \text{(forces left of the cut)}\)</p>

<p style="margin-left:2em">\(\displaystyle V(x) = -\sum F_{\text{up}}\ \text{(forces right of the cut)}\)</p>

The first value of V: walking left to right, V starts at zero and jumps by each point force, signed. If the first load met is a point force at x = 0, that force is the first value; otherwise V climbs or falls with the distributed load from zero:

<p style="margin-left:2em">\(\displaystyle V(0^+) = F_{\text{up}} \text{ at } x = 0 \qquad \text{(pushing up starts V positive; pulling down starts V negative)}\)</p>

Closure at the far end, Shigley p. 97, as a check on the reactions and the diagram signs:

<p style="margin-left:2em">\(\displaystyle V(L^+) = 0\)</p>

<p style="margin-left:2em">\(\displaystyle M = 0 \text{ at an end simple support, or at a free end with no applied end couple}\)</p>

Bending moment at a cut, from either piece (the sign does not flip), vertical forces only:

<p style="margin-left:2em">\(\displaystyle M(x) = \sum F_{\text{up}}\, d\ \text{(forces left of the cut)}\)</p>

<p style="margin-left:2em">\(\displaystyle M(x) = \sum F_{\text{up}}\, d\ \text{(forces right of the cut)}\)</p>

Load to shear relation and shear to moment relation, Shigley equations (3-3) and (3-4) ([section 3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 96), with the sign of w as defined above:

<p style="margin-left:2em">\(\displaystyle \frac{dV}{dx} = -w\)</p>

<p style="margin-left:2em">\(\displaystyle \frac{dM}{dx} = V\)</p>

Area under the load curve and area under the shear curve, Shigley equations (3-5) and (3-6), p. 96:

<p style="margin-left:2em">\(\displaystyle V_2 - V_1 = -\int_{x_1}^{x_2} w\, dx\)</p>

<p style="margin-left:2em">\(\displaystyle M_2 - M_1 = \int_{x_1}^{x_2} V\, dx\)</p>

Jump at a point force, Shigley p. 97:

<p style="margin-left:2em">\(\displaystyle V(x^+) - V(x^-) = F_{\text{up}} \text{ at } x\)</p>

Where V is zero, or changes sign across a jump, M is at an extreme.

## Four beams

**Beam 1 (the bracket from Lecture 3). A cantilever 0.25 m long, fixed at the wall A, carries 200 N down at the tip C; B is mid-span, x = 0.125 m. Draw V and M.**

![Beam 1 built step by step: the bracket with its tip load, the wall reaction of 200 N up and 50 N·m, V constant at +200 N, M falling from zero at the tip to −50 N·m at the wall](../../../static/shear-moment-signs/cantilever-tip-load.gif)

![Beam 1 finished: loading, V = +200 N along the whole bracket, M from −50 N·m at the wall to zero at the tip](../../../static/shear-moment-signs/cantilever-tip-load.png)

<p style="margin-left:2em">\(\displaystyle 1.\quad \text{Right-piece shortcut, no reactions needed yet: cut at } x \text{ and keep the tip piece}\)</p>

<p style="margin-left:2em">\(\displaystyle 1\text{a}.\quad \text{the only force to the right of the cut is } F_{\text{up}} = -200\ \text{N at } d = 0.25 - x\ \text{m}\)</p>

<p style="margin-left:2em">\(\displaystyle 2.\quad V(x) = -\sum F_{\text{up}}\ \text{(right)} = -(-200\ \text{N}) = \boxed{+200\ \text{N}}, \quad 0 &lt; x &lt; 0.25\ \text{m}\)</p>

<p style="margin-left:2em">\(\displaystyle 3.\quad M(x) = \sum F_{\text{up}}\, d\ \text{(right)} = \boxed{(-200\ \text{N})(0.25 - x)\ \text{m}}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{a}.\quad M(0.25) = 0 \text{ at C}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{b}.\quad M(0.125) = -25\ \text{N}\cdot\text{m at B}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{c}.\quad \boxed{M(0) = -50\ \text{N}\cdot\text{m}}\ \text{at the wall}\)</p>

<p style="margin-left:2em">\(\displaystyle 4.\quad \text{Wall reactions, from the whole beam: } R_A = 200\ \text{N up}, \qquad C_A = (200\ \text{N})(0.25\ \text{m}) = 50\ \text{N}\cdot\text{m counterclockwise}\)</p>

<p style="margin-left:2em">\(\displaystyle 5.\quad M &lt; 0 \text{ for } 0 \le x &lt; 0.25\ \text{m} \Rightarrow \text{top fibers in tension along the bracket; largest } |M| \text{ at the wall}\)</p>

**Beam 2 (Shigley [Example 3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/46[data-uuid-c2c7dcb178d948c28daa76bfde39f5e9]/2[data-uuid-a90079570a30405e822dd271e8097db0]/1:9[e%203%2C%E2%80%932]), p. 97, [Figure 3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4/2[data-uuid-bb26e482cf40414dbcfd3cb98e703a1a]/46[data-uuid-c2c7dcb178d948c28daa76bfde39f5e9]/6[data-uuid-20d378426fbc4ca59e00c6fdc5aabe6e]/4/2[data-uuid-9bc3ff66a9b946599c903364731dc412]/4[data-uuid-66d0430f16ab4f05a15474ba36d7bc7a]/2[data-uuid-007edcb218e3428d88c502471629aad7]/3:16[gra%2Cm%5E%3B]), p. 97). A simply supported beam 20 in long carries 200 lbf down at 4 in and 100 lbf down at 10 in from the left support O. Draw V and M.**

![Beam 2 built step by step: the beam and its two loads, reactions of 210 lbf up at O and 90 lbf up at 20 in, V at +210 then +10 then −90 lbf, M rising to 840 lbf·in at 4 in and 900 lbf·in at 10 in and back to zero](../../../static/shear-moment-signs/shigley-ex3-2.gif)

![Beam 2 finished: both reactions up, V starts at +210 lbf, M peaks at 900 lbf·in under the 100 lbf load, sagging throughout](../../../static/shear-moment-signs/shigley-ex3-2.png)

<p style="margin-left:2em">\(\displaystyle 1.\quad \sum M_O = 0: \quad R_2\,(20\ \text{in}) - (200\ \text{lbf})(4\ \text{in}) - (100\ \text{lbf})(10\ \text{in}) = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 1\text{a}.\quad R_2 = \frac{800 + 1000}{20}\ \text{lbf} = 90\ \text{lbf up}\)</p>

<p style="margin-left:2em">\(\displaystyle 2.\quad \sum F_y = 0: \quad R_1 + 90 - 200 - 100 = 0 \quad\Rightarrow\quad R_1 = 210\ \text{lbf up}\)</p>

<p style="margin-left:2em">\(\displaystyle 3.\quad V(0^+) = R_1 = \boxed{+210\ \text{lbf}}, \quad 0 &lt; x &lt; 4\ \text{in}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{a}.\quad V(4^+) = 210 - 200 = \boxed{+10\ \text{lbf}}, \quad 4 &lt; x &lt; 10\ \text{in}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{b}.\quad V(10^+) = 10 - 100 = \boxed{-90\ \text{lbf}}, \quad 10 &lt; x &lt; 20\ \text{in}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{c}.\quad V(20^+) = -90 + 90 = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 4.\quad M(4) = (210\ \text{lbf})(4\ \text{in}) = \boxed{840\ \text{lbf}\cdot\text{in}}\)</p>

<p style="margin-left:2em">\(\displaystyle 4\text{a}.\quad M(10) = 840 + (10\ \text{lbf})(6\ \text{in}) = \boxed{900\ \text{lbf}\cdot\text{in}}\)</p>

<p style="margin-left:2em">\(\displaystyle 4\text{b}.\quad M(20) = 900 + (-90\ \text{lbf})(10\ \text{in}) = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 5.\quad \text{Check from the right piece at } x = 10\ \text{in}: \quad M = (90\ \text{lbf})(10\ \text{in}) = 900\ \text{lbf}\cdot\text{in}\)</p>

<p style="margin-left:2em">\(\displaystyle 6.\quad M > 0 \text{ for } 0 &lt; x &lt; 20\ \text{in} \Rightarrow \text{bottom fibers in tension; largest } M \text{ at } x = 10\ \text{in, where V changes sign across the jump}\)</p>

**Beam 3 (the load past the roller). Pin at A (x = 0), roller at B (x = 2 m), 3 kN down at the free end C (x = 3 m). Draw V and M.**

![Beam 3 built step by step: the tip load past the roller, reactions of 1.5 kN down at A and 4.5 kN up at B, V at −1.5 kN then +3 kN closing to zero, M falling to −3 kN·m over B and back to zero](../../../static/shear-moment-signs/overhang-tip-load.gif)

![Beam 3 finished: the pin pulls down, V starts at −1.5 kN, jumps to +3 kN at the roller, M reaches −3 kN·m over the roller, hogging throughout](../../../static/shear-moment-signs/overhang-tip-load.png)

<p style="margin-left:2em">\(\displaystyle 1.\quad \sum M_A = 0: \quad R_B\,(2\ \text{m}) - (3\ \text{kN})(3\ \text{m}) = 0 \quad\Rightarrow\quad R_B = 4.5\ \text{kN up}\)</p>

<p style="margin-left:2em">\(\displaystyle 2.\quad \sum F_y = 0: \quad R_A + 4.5 - 3 = 0 \quad\Rightarrow\quad R_A = -1.5\ \text{kN, so } 1.5\ \text{kN down}\)</p>

<p style="margin-left:2em">\(\displaystyle 3.\quad V(0^+) = R_A = \boxed{-1.5\ \text{kN}}, \quad 0 &lt; x &lt; 2\ \text{m}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{a}.\quad V(2^+) = -1.5 + 4.5 = \boxed{+3\ \text{kN}}, \quad 2 &lt; x &lt; 3\ \text{m}\)</p>

<p style="margin-left:2em">\(\displaystyle 3\text{b}.\quad V(3^+) = 3 - 3 = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 4.\quad \text{Same V from the right piece: on BC, } V = -(-3\ \text{kN}) = +3\ \text{kN}; \quad \text{on AB, } V = -(4.5 - 3)\ \text{kN} = -1.5\ \text{kN}\)</p>

<p style="margin-left:2em">\(\displaystyle 5.\quad M(2) = (-1.5\ \text{kN})(2\ \text{m}) = \boxed{-3\ \text{kN}\cdot\text{m}}\)</p>

<p style="margin-left:2em">\(\displaystyle 5\text{a}.\quad M(3) = -3 + (3\ \text{kN})(1\ \text{m}) = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 6.\quad \text{If V were started at } +1.5\ \text{kN}: \quad V(2^+) = 1.5 + 4.5 = 6\ \text{kN}, \qquad V(3^+) = 6 - 3 = 3\ \text{kN} \ne 0\)</p>

<p style="margin-left:2em">\(\displaystyle 6\text{a}.\quad \text{and } M(2) = (1.5\ \text{kN})(2\ \text{m}) = 3\ \text{kN}\cdot\text{m}, \qquad M(3) = 3 + (6\ \text{kN})(1\ \text{m}) = 9\ \text{kN}\cdot\text{m} \ne 0 \quad \text{(neither diagram closes)}\)</p>

<p style="margin-left:2em">\(\displaystyle 7.\quad M &lt; 0 \text{ for } 0 &lt; x &lt; 3\ \text{m} \Rightarrow \text{top fibers in tension; largest } |M| \text{ over the roller, not between the supports}\)</p>

**Beam 4 (the overhanging beam from Lecture 3). Pin at A (x = 0), roller at B (x = 4 m), 2 kN/m down on AB, 4 kN down at the free end C (x = 6 m). Draw V and M.**

![Beam 4 built step by step: the distributed load and the tip load, reactions of 2 kN up at A and 10 kN up at B, V sloping from +2 kN through zero at 1 m to −6 kN then jumping to +4 kN, M rising to +1 kN·m at 1 m, through zero at 2 m, down to −8 kN·m over B and back to zero](../../../static/shear-moment-signs/overhang-distributed.gif)

![Beam 4 finished: V from +2 kN to −6 kN then +4 kN, M peaking at +1 kN·m at x = 1 m, zero at 2 m, and −8 kN·m at the roller](../../../static/shear-moment-signs/overhang-distributed.png)

<p style="margin-left:2em">\(\displaystyle 1.\quad \text{Resultant of the distributed load: } (2\ \text{kN/m})(4\ \text{m}) = 8\ \text{kN down at } x = 2\ \text{m}\)</p>

<p style="margin-left:2em">\(\displaystyle 2.\quad \sum M_A = 0: \quad R_B\,(4\ \text{m}) - (8\ \text{kN})(2\ \text{m}) - (4\ \text{kN})(6\ \text{m}) = 0 \quad\Rightarrow\quad R_B = 10\ \text{kN up}\)</p>

<p style="margin-left:2em">\(\displaystyle 3.\quad \sum F_y = 0: \quad R_A + 10 - 8 - 4 = 0 \quad\Rightarrow\quad R_A = 2\ \text{kN up}\)</p>

<p style="margin-left:2em">\(\displaystyle 4.\quad \boxed{V(x) = 2 - 2x} \text{ on AB} \quad (x \text{ in m, } V \text{ in kN})\)</p>

<p style="margin-left:2em">\(\displaystyle 4\text{a}.\quad V(0^+) = +2\ \text{kN} = R_A, \qquad V = 0 \text{ at } x = 1\ \text{m}, \qquad V(4^-) = 2 - 8 = \boxed{-6\ \text{kN}}\)</p>

<p style="margin-left:2em">\(\displaystyle 4\text{b}.\quad V(4^+) = -6 + 10 = \boxed{+4\ \text{kN}}, \quad 4 &lt; x &lt; 6\ \text{m}\)</p>

<p style="margin-left:2em">\(\displaystyle 4\text{c}.\quad V(6^+) = 4 - 4 = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 5.\quad \boxed{M(x) = 2x - x^2} \text{ on AB} \quad (x \text{ in m, } M \text{ in kN}\cdot\text{m})\)</p>

<p style="margin-left:2em">\(\displaystyle 5\text{a}.\quad M(1) = \boxed{+1\ \text{kN}\cdot\text{m}}, \qquad M(2) = 0, \qquad M(4) = 8 - 16 = \boxed{-8\ \text{kN}\cdot\text{m}}\)</p>

<p style="margin-left:2em">\(\displaystyle 6.\quad \boxed{M(x) = -8 + 4\,(x - 4)} \text{ on BC} \quad (x \text{ in m, } M \text{ in kN}\cdot\text{m}), \qquad M(6) = -8 + 8 = 0\)</p>

<p style="margin-left:2em">\(\displaystyle 7.\quad M > 0 \text{ for } 0 &lt; x &lt; 2\ \text{m}, \qquad M &lt; 0 \text{ for } 2 &lt; x &lt; 6\ \text{m} \Rightarrow \text{top fibers in tension for } 2 &lt; x &lt; 6\ \text{m; largest } |M| = 8\ \text{kN}\cdot\text{m over the roller}\)</p>
