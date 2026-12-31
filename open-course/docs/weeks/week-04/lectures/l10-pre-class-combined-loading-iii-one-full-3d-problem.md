# L10 pre-class: combined loading III, one full 3D problem

**One problem, worked to the end: four simultaneous loads become a stress tensor, then a three-circle Mohr diagram, then σ1, σ2, σ3 and τmax.**

Pre-class for the Week 4 check-in, due Monday, September 21 at noon. The Week 4 pre-class pages for Lectures 8, 9 and 10 all feed that one check-in, so read this one before Monday, September 21, even though its class meets on Friday, September 25. Lecture 8 built the combined-loading pipeline and Lecture 9 ran it twice in 2D. This one runs it with two candidate points, a full stress tensor and the three-circle treatment.

## 1. One stub shaft carries bending, tension and torsion all at once.

<img src="" alt="One stub shaft carries bending, tension and torsion all at once." width="720">

A robot wrist's stub shaft, torqued by a coupler and loaded at the end: F is 4 kilonewtons downward, P is 8 kilonewtons in tension along the axis, and T is 150 N·m about the axis, on a solid 30 millimeter shaft cantilevered 120 millimeters. T and P are constant along it, and F makes a constant shear plus a moment that grows to F times L at the wall. Find all three principal stresses and the absolute τmax.

## 2. The wall section carries M = 480 N·m, V = 4 kN, P = 8 kN and T = 150 N·m.

<img src="" alt="The wall section carries M = 480 N·m, V = 4 kN, P = 8 kN and T = 150 N·m." width="720">

V is constant and the moment grows from zero at the tip to the wall, which makes the wall the critical section. Section properties: A is 707 square millimeters, pi d cubed over 32 is 2651 cubic millimeters, and pi d cubed over 16 is 5301.

<p style="margin-left:2em">\(\displaystyle M = F L = 4000 \times 0.120 = 480\ \mathrm{N}\cdot\mathrm{m}\)</p>

<p style="color:#6b7280;font-size:0.9em">bending moment at the built-in end, where it peaks</p>

<ul>
  <li>\(M\), bending moment at the wall, N·m</li>
  <li>\(F\), transverse load at the free end, N</li>
  <li>\(L\), cantilever length, m</li>
</ul>

## 3. At A, axial and bending normal stresses combine; at B, torsional and transverse shears combine

<img src="" alt="At A, axial and bending normal stresses combine; at B, torsional and transverse shears combine" width="720">

The Lecture 8 table gives two candidates. Point A is the top outer fiber: bending is at its maximum and tensile there, the axial stress adds to it, torsion is at its surface maximum, and the transverse shear is zero. Point B is a side point on the neutral axis, where the torsional and transverse shears add and the axial stress acts alone. Evaluate A in full, then enough of B to see which governs.

## 4. At point A, axial and bending normal stresses combine with the torsional shear; build its element

<img src="" alt="At point A, axial and bending normal stresses combine with the torsional shear; build its element" width="720">

Both σx terms are tensile at the top, so they add, and τ comes from the torque alone. σy is zero, and the face you look at is the free surface, so its stress is zero too. Q is zero at the outer fiber, so the transverse shear contributes nothing. Two slips: the unit error in d cubed, and forgetting the axial term.

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{P}{A} + \frac{32M}{\pi d^3}\)</p>

<p style="color:#6b7280;font-size:0.9em">axial and bending both act along the shaft, and both are tensile at the top fiber</p>

<ul>
  <li>\(\sigma_x\), normal stress along the shaft at point A, MPa</li>
  <li>\(P\), axial load, N</li>
  <li>\(A\), cross-sectional area of the shaft, m²</li>
  <li>\(d\), shaft diameter, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau = \frac{16T}{\pi d^3}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear, which is at its maximum everywhere on the surface</p>

<ul>
  <li>\(\tau\), torsional shear stress at the shaft surface, MPa</li>
  <li>\(T\), torque on the shaft, N·m</li>
</ul>

## 5. Point A's element: σx = 192.4 MPa, τ = 28.3 MPa, and the axial 6% stays

<img src="" alt="Point A&#x27;s element: σx = 192.4 MPa, τ = 28.3 MPa, and the axial 6% stays" width="720">

Bending is 181.1 MPa and the axial term 11.3, a ratio of 16 to 1, so σx is 192.4 MPa, and torsion gives 28.3 MPa. On the drawing the face toward you is bare, and that zero is a real stress value. A real part's wall fillet would need Lecture 7 factors on top of these nominal numbers.

<p style="margin-left:2em">\(\displaystyle \sigma_x = 11.3 + 181.1 = 192.4\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">axial plus bending at the top fiber, and the axial term is 6 percent of it</p>

<p style="margin-left:2em">\(\displaystyle \tau = \frac{16(150)}{\pi (0.030)^3} = 28.3\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear at the surface of the 30 mm shaft</p>

## 6. As a tensor the cubic gives λ = 0, so the principals are 196.5, 0 and −4.1 MPa

<img src="" alt="As a tensor the cubic gives λ = 0, so the principals are 196.5, 0 and −4.1 MPa" width="720">

Write the full stress tensor: the x-y block holds 192.4 and 28.3, and every z entry is zero because the surface is free. The principal stresses are the eigenvalues of that tensor. Because z is uncoupled the cubic factors into λ = 0 times a quadratic, and that quadratic is the Mohr's circle equation of Shigley [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102: C is 96.2, R is 100.3, giving 196.5 and minus 4.1. Ranked: 196.5, 0, minus 4.1 MPa. Check: the three sum to 192.4, the trace.

<p style="margin-left:2em">\(\displaystyle \mathrm{det}\left(\sigma - \lambda I\right) = 0\)</p>

<p style="color:#6b7280;font-size:0.9em">the principal stresses are the roots of this, in two dimensions and in three</p>

<ul>
  <li>\(\sigma\), the stress tensor, the 3 by 3 array of stress components, MPa</li>
  <li>\(\lambda\), an eigenvalue of the tensor, which is a principal stress, MPa</li>
  <li>\(I\), the 3 by 3 identity matrix</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \left(-\lambda\right)\left(\lambda^2 - 192.4 \lambda - 28.3^2\right) = 0\)</p>

<p style="color:#6b7280;font-size:0.9em">the empty z row and column factor it: λ = 0, then 196.5 and −4.1 MPa</p>

## 7. The big circle runs 196.5 to −4.1, so the absolute τmax = 100.3 MPa

<img src="" alt="Circles on (196.5, 0), (0, −4.1), (196.5, −4.1) MPa: τmax = 100.3 MPa on the outer circle" width="720">

<p style="color:#6b7280;font-size:0.9em">Circles on (196.5, 0), (0, −4.1), (196.5, −4.1) MPa: τmax = 100.3 MPa on the outer circle</p>

<img src="" alt="The stub shaft&#x27;s three circles built in five steps: 196.5, 0 and minus 4.1 MPa ranked on the axis, a circle on each pair, and the largest, from minus 4.1 to 196.5, giving the absolute largest shear of 100.3 MPa" width="720">

Draw the three circles to scale with a compass, as in Shigley Figure [3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/14[data-uuid-7772f7e9cc254d22b99df521ea8f95ea]/4/2[data-uuid-e01b6261ae9e493b983b3e5682be0c70]/4/1:5[hr%E2%80%99%2Cs%20c]), p. 110. The in-plane principals straddle zero, so zero is the middle principal and the in-plane circle is already the big one. The small circle is nearly a point, because torsion is weak here relative to bending.

## 8. Check point B, because the transverse shear is largest on the neutral axis

<img src="" alt="Check point B, because the transverse shear is largest on the neutral axis" width="720">

At B the torsional and transverse shears run the same way and add. Bending is zero there, so σx is the axial 11.3 MPa alone, and τ is the torsional 28.3 plus the transverse 4V over 3A, 7.5 MPa, giving 35.8 MPa. Before computing the circle, decide whether 35.8 MPa of shear with almost no normal stress can beat 100.3.

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{P}{A} = 11.3\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">bending is zero on the neutral axis, so the axial term stands alone</p>

<p style="margin-left:2em">\(\displaystyle \tau = \frac{16T}{\pi d^3} + \frac{4V}{3A} = 28.3 + 7.5 = 35.8\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional plus transverse shear, on the side of the shaft where they add</p>

<ul>
  <li>\(V\), transverse shear force at the wall, N</li>
</ul>

## 9. Point B reaches only τmax = 36.3 MPa, so point A governs by 2.8 times

<img src="" alt="Point B reaches only τmax = 36.3 MPa, so point A governs by 2.8 times" width="720">

At B, C is 5.7 and R is 36.3, so the in-plane principals are 41.9 and minus 30.6 MPa with the free-surface zero in the middle again. That is 36.3 MPa against 100.3 at A. Bending often makes an outer fiber govern, but compare the candidates whenever the shear is substantial. On Homework 4 and Exam 2, show the point B check or a one-line argument for why it cannot govern.

- Short stubby members can flip this verdict, and Homework 4 has one waiting.

## 10. The same stress-to-principal-stress step, inside a solver

A solver on a shaft with a keyway. The contours it labels maximum and minimum principal stress are the largest and smallest eigenvalues of the stress tensor in each element, the hand calculation above repeated everywhere in the mesh. The keyway version of this shaft is Lab 8 on October 22.

<video controls preload="metadata" width="640" src="" poster="" title="The same pipeline, on the same geometry, inside the solver"></video>

<p style="color:#6b7280;font-size:0.9em">Shaft with Keyway Analysis, ME 372 BYU (0:30 to 1:04). Excerpt shown for classroom instruction. <a href="https://youtu.be/rHcrcP1rI3g?t=30">Full video</a>.</p>

## 11. With all six components nothing factors, but the tensor eigenvalues are the principals

<img src="" alt="With all six components nothing factors, but the tensor eigenvalues are the principals" width="720">

A general stress state has six independent components: σx, σy, σz, τxy, τyz and τzx. With shear coupling all three axes the characteristic equation is a genuine cubic, but the recipe does not change: the principal stresses are the eigenvalues of the 3 by 3 tensor, which is Shigley [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109, they get ranked, and τmax is σ1 minus σ3 over 2. One line of NumPy on this tensor returns minus 4.07, 0 and 196.48.

<p style="margin-left:2em">\(\displaystyle \lambda^3 - I_1 \lambda^2 + I_2 \lambda - I_3 = 0\)</p>

<p style="color:#6b7280;font-size:0.9em">the general characteristic equation: a real cubic, whose three roots are σ1, σ2 and σ3</p>

<ul>
  <li>\(I_1\), first stress invariant, the trace σx + σy + σz, MPa</li>
  <li>\(I_2\), second stress invariant, MPa²</li>
  <li>\(I_3\), third stress invariant, the determinant of the tensor, MPa³</li>
</ul>

## 12. At 30 mm the stub shaft has a static margin near 1.75 against a 350 MPa yield, so the wall fillet decides whether that is enough

Give the stub shaft a plain medium-carbon steel yielding near 350 MPa. Point A's 196.5 MPa puts the static factor near 1.75, by the maximum-normal, maximum-shear and von Mises criteria alike, so the 30 millimeter shaft passes and not by much; at 32 millimeters the margin is about 2.1. Any Kt above about 1.75 at the wall fillet puts the local peak at yield on the first cycle, so the fillet radius is the decision this calculation hands the designer.

## 13. 480 N·m with 8 kN and 150 N·m became 196.5, 0 and −4.1 MPa with τmax = 100.3, on one page.

<img src="" alt="480 N·m with 8 kN and 150 N·m became 196.5, 0 and −4.1 MPa with τmax = 100.3, on one page." width="720">

One pass back down the page: free-body diagram; the wall section at 480 N·m, 4 kilonewtons, 8 kilonewtons and 150 N·m; two candidate points; A's element at 192.4 and 28.3 MPa; the tensor; the principals, 196.5, 0 and minus 4.1; the three circles; τmax of 100.3 MPa; B checked and dismissed at 36.3. That layout is the full-credit template for Homework 4 and Exam 2.

- In class on Friday, September 25: the full 3D combined-loading problem worked start to finish on the whiteboard. Homework 4 is due Friday, October 2; the in-class Exam 1 is Thursday, October 8, in your lab slot.

## 14. These equations carry four loads at a wall section to the absolute largest shear at one point

Use this while working Homework 4; the stress tensor itself is in the section that factors the cubic.

<p style="margin-left:2em">\(\displaystyle M = F L\)</p>

<p style="color:#6b7280;font-size:0.9em">bending moment at the built-in end of a cantilever, where it peaks</p>

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{P}{A} + \frac{32M}{\pi d^3}\)</p>

<p style="margin-left:2em">\(\displaystyle \tau = \frac{16T}{\pi d^3}\)</p>

<p style="margin-left:2em">\(\displaystyle \tau_V = \frac{4V}{3A}\)</p>

<p style="color:#6b7280;font-size:0.9em">maximum transverse shear in a solid circular section, which occurs at the neutral axis</p>

<ul>
  <li>\(\tau_V\), maximum transverse shear stress, at the neutral axis, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \mathrm{det}\left(\sigma - \lambda I\right) = 0\)</p>

<p style="margin-left:2em">\(\displaystyle R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}\)</p>

<p style="color:#6b7280;font-size:0.9em">radius of the in-plane circle, with center C = (σx + σy)/2, so σ1,2 = C ± R</p>

<ul>
  <li>\(R\), radius of Mohr&#x27;s circle, MPa</li>
  <li>\(\sigma_y\), normal stress on the y face, MPa</li>
  <li>\(\tau_{xy}\), shear stress on the element, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}\)</p>

<p style="color:#6b7280;font-size:0.9em">absolute maximum shear, after ranking all three principals including the free-surface zero</p>

<ul>
  <li>\(\tau_{max}\), absolute maximum shear stress, MPa</li>
  <li>\(\sigma_1\), largest principal stress, MPa</li>
  <li>\(\sigma_3\), smallest principal stress, MPa</li>
</ul>

## Shigley for this lecture

Each link opens the online reader at that spot, which needs your VitalSource access. The section number and page beside it work in any copy of the book.

- [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109, General three-dimensional stress, with worked [Example 3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]) (p. 111) and [Figure 3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/14[data-uuid-7772f7e9cc254d22b99df521ea8f95ea]/4/2[data-uuid-e01b6261ae9e493b983b3e5682be0c70]/4/1:5[hr%E2%80%99%2Cs%20c]), p. 110, Mohr's circles for three-dimensional stress: the three-circle diagram for a full stress state at a point.
- [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118, [Table 3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]), p. 121, formulas for maximum transverse shear stress: the round-bar entry, 4V/3A, for the check at the neutral axis.
- The stress formulas again: [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112, [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 and [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126.
