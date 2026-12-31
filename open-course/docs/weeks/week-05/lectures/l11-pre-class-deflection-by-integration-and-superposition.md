# L11 pre-class: deflection by integration and superposition

**Strength asks whether a part breaks. Stiffness asks whether it moves too far to do its job.**

Pre-class for the Week 5 check-in, due Monday, September 28 at noon. Read the L11, L12 and L13 pages before the check-in. Begin here with why deflection matters, then learn the two Exam 1 methods for predicting it: integration and superposition.

## 1. A strong shaft can still move its gears out of alignment

The clip opens on the mechanism being modeled: two meshing gears on parallel shafts. The upper shaft is the jackshaft being checked. Its stress checks pass, but the predicted deflection at the gear is 0.36 mm, almost three times the 0.127 mm guidance in Shigley [§7-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/288[data-uuid-4b8cc6ed97ee414089cdf1682d891bab]!/4), p. 403, Table 7-2. The shaft remains elastic while the gears move far enough apart to run poorly, skip or damage a tooth. This is a stiffness failure: the part is strong enough, but it no longer holds the geometry the machine needs. Stiffness limits often govern before strength.

<video controls preload="metadata" width="640" src="" poster="" title="A shaft can pass every stress check and still deflect its gears apart"></video>

<p style="color:#6b7280;font-size:0.9em">Shigley 7.5 | Shaft Deflection | SolidWorks, Kelly Crittenden (mechanism view 5:35 to 5:39; analysis 46:13 to 46:50). Excerpt shown for classroom instruction. <a href="https://youtu.be/TLYvDjn06tU?t=2773">Full video</a>.</p>

## 2. The same stiffness failure appears in a loaded shelf

<img src="" alt="The shelf is safe against yielding but not stiff enough for its job." width="720">

<p style="color:#6b7280;font-size:0.9em">The shelf is safe against yielding but not stiff enough for its job.</p>

The scale is different, but the design question is the same. A 0.9 m particleboard shelf carrying 25 kg of books sags about 6.0 mm, while its bending stress is only about 2 MPa against an assumed 12 MPa strength. Nothing breaks. The shelf still fails its job because it has moved too far.

## 3. Integrate the moment-curvature equation twice; the supports determine the constants

<img src="" alt="A four-step cantilever construction: a downward tip load and x coordinate, the fixed-end translation condition v of zero equals zero, the fixed-end rotation condition theta of zero equals zero, and the resulting downward deflected curve after the two conditions determine the integration constants" width="720">

To predict that motion, start with bending moment as a function of position. Integrate once to obtain slope and again to obtain deflection. The constants come from boundary conditions supplied by the supports: a cantilever has zero deflection and zero slope at its wall, while a simply supported beam has zero deflection at both supports. Open the derivation below to carry the tip-loaded cantilever from its moment equation to the full elastic curve.

<p style="margin-left:2em">\(\displaystyle EI\frac{d^2v}{dx^2}=M(x)\)</p>

<p style="color:#6b7280;font-size:0.9em">beam moment-curvature equation for small deflections</p>

<ul>
  <li>\(E\), modulus of elasticity, Pa</li>
  <li>\(I\), second moment of area, m⁴</li>
  <li>\(v\), transverse deflection, m</li>
  <li>\(M\), internal bending moment, N·m</li>
  <li>\(x\), position along the beam, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{tip}}=\frac{PL^3}{3EI}\)</p>

<p style="color:#6b7280;font-size:0.9em">tip deflection of a cantilever with a point load at its free end</p>

<ul>
  <li>\(\delta_{tip}\), deflection at the free end, m</li>
  <li>\(P\), point load, N</li>
  <li>\(L\), beam length, m</li>
</ul>

<details style="margin:1em 0">
<summary><strong>Show the full double-integration derivation</strong></summary>
<div style="padding:0.5em 1em 0.25em">
<p>Let x run from the fixed wall to the free end, and take downward deflection as positive. For a downward tip load P, the bending-moment magnitude at a cut is</p>
<p style="margin-left:2em">\(\displaystyle M(x)=P(L-x)\)</p>
<img src="" alt="Four aligned diagrams show a tip-loaded cantilever, its triangular bending-moment magnitude, parabolic slope, and cubic deflection." width="720">
<p style="color:#6b7280;font-size:0.9em">Each integration smooths the response: the triangular moment field becomes a parabolic slope and then a cubic deflection curve. The curves are normalized so their shapes can be compared.</p>
<p>Substitute that moment into the small-deflection beam equation.</p>
<p style="margin-left:2em">\(\displaystyle EI\frac{d^2v}{dx^2}=P(L-x)\)</p>
<p>Integrate once to obtain the slope.</p>
<p style="margin-left:2em">\(\displaystyle EI\frac{dv}{dx}=P\left(Lx-\frac{x^2}{2}\right)+C_1\)</p>
<p>Integrate again to obtain the deflection.</p>
<p style="margin-left:2em">\(\displaystyle EIv=P\left(\frac{Lx^2}{2}-\frac{x^3}{6}\right)+C_1x+C_2\)</p>
<p>At the fixed wall, the slope and deflection are both zero: v&#x27;(0) = 0 gives C1 = 0, and v(0) = 0 gives C2 = 0.</p>
<p style="margin-left:2em">\(\displaystyle v(x)=\frac{Px^2(3L-x)}{6EI}\)</p>
<p>Evaluate the curve at the free end, x = L.</p>
<p style="margin-left:2em">\(\displaystyle v(L)=\delta_{\mathrm{tip}}=\frac{PL^3}{3EI}\)</p>
<p>If upward deflection is positive instead, every deflection and slope carries a minus sign; the magnitude is unchanged.</p>
</div>
</details>

## 4. The same beam and load take different shapes under different supports

<img src="" alt="Support conditions determine which deflections and rotations must be zero." width="720">

<p style="color:#6b7280;font-size:0.9em">Support conditions determine which deflections and rotations must be zero.</p>

The applied load alone does not determine M(x) or the elastic curve; the support reactions change both. Before class on Monday, sketch a cantilever with a tip load, a simply supported beam with a center load and a fixed-fixed beam with an offset load. Mark where deflection, slope and curvature are zero. Changing the supports changes the deflected shape even when the beam and applied load are unchanged.

The short clip shows the three boundary conditions on one beam. Curvature follows M(x); the supports supply the conditions that turn curvature into one specific elastic curve.

<video controls preload="metadata" width="640" src="" poster="" title="Boundary conditions, not the load, supply the constants"></video>

<p style="color:#6b7280;font-size:0.9em">Understanding the Deflection of Beams, The Efficient Engineer (6:31 to 6:57). Excerpt shown for classroom instruction. <a href="https://youtu.be/MvBqCeZllpQ?t=391">Full video</a>.</p>

## 5. Superposition adds compatible Table A-9 cases

<img src="" alt="The loaded ruler&#x27;s two deflection contributions oppose each other at the middle station." width="720">

<p style="color:#6b7280;font-size:0.9em">The loaded ruler&#x27;s two deflection contributions oppose each other at the middle station.</p>

<img src="" alt="A three-step superposition build: the cantilever tip-load case contributes 1.30 millimeters downward, the distributed-load case contributes 0.15 millimeters downward, and the compatible signed contributions add to 1.45 millimeters at the tip" width="720">

This is the method we used in the [loaded ruler activity](../../../beam-bending-kit/). The pencils were at 5 and 20 cm, three load bundles hung at 12.5 cm, and one bundle hung from the 30 cm end. For the 2.0 mm plastic ruler drawn here, the middle load contributed 0.6 mm downward while the overhang load contributed 0.4 mm upward, leaving 0.2 mm downward. The small motion at the middle came from cancellation, not from a small bending moment. Table A-9 lets us solve each compatible case separately and add the signed responses at the same point. Superposition requires linear-elastic behavior and small deflections.

<p style="margin-left:2em">\(\displaystyle v(x)=v_1(x)+v_2(x)+\cdots\)</p>

<p style="color:#6b7280;font-size:0.9em">superposition of deflections</p>

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{mid}}=\frac{P_G L^3}{48EI}-\frac{P_CaL^2}{16EI}\)</p>

<p style="color:#6b7280;font-size:0.9em">middle-station deflection for the loaded ruler used in class</p>

<ul>
  <li>\(P_G\), load at the middle station, N</li>
  <li>\(P_C\), load at the overhang end, N</li>
  <li>\(a\), overhang length, m</li>
</ul>

## 6. Try it: split the bracket arm into two cantilever cases

<img src="" alt="Try it: split the bracket arm into two cantilever cases" width="720">

Now combine two standard cases. The steel arm has L = 0.6 m, E = 207 GPa and I = 1.07 times 10 to the minus 7 m⁴. It carries a 400 N tip load and a 200 N/m load along its length. Identify the two Table A-9 rows and write both symbolic terms before reading the answer.

## 7. The two cases add to 1.45 mm at the tip

<img src="" alt="The two cases add to 1.45 mm at the tip" width="720">

The point load contributes 1.30 mm and the distributed load contributes 0.15 mm, both downward. The sum is 1.45 mm. Doubling the length would multiply the point-load term by 8 and the distributed-load term by 16.

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{tip}}=\frac{PL^3}{3EI}+\frac{wL^4}{8EI}=1.45\ \mathrm{mm}\)</p>

<p style="color:#6b7280;font-size:0.9em">cantilever tip deflection from a tip load plus a uniform load</p>

<ul>
  <li>\(w\), distributed load, N/m</li>
</ul>

## 8. Choose the method from the answer you need

The choice is practical. Use integration when you need v(x) over the whole beam or when standard cases cannot reproduce the loading. Use superposition when Table A-9 matches the supports and loads and you need deflection or slope at a particular point.

| Method | Use it when | Main check |
|---|---|---|
| Integration | You need the whole elastic curve | Apply every boundary and continuity condition |
| Superposition | Standard cases reproduce the beam | Add responses at the same point and direction |

## 9. Thickness and span are the strongest levers on shelf deflection

Return to the shelf. For a rectangular section, I = bh cubed divided by 12, so deflection varies with 1 over h cubed. Making the 18 mm shelf 10 percent thicker cuts sag by about 25 percent; using 25 mm reduces it to about 2.2 mm. A center support halves L, and the L to the fourth dependence cuts the uniform-load sag by a factor of 16.

<p style="margin-left:2em">\(\displaystyle I=\frac{bh^3}{12}\)</p>

<p style="color:#6b7280;font-size:0.9em">second moment of area of a rectangular section</p>

<ul>
  <li>\(b\), shelf width, m</li>
  <li>\(h\), shelf thickness, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{mid}}=\frac{5wL^4}{384EI}\)</p>

<p style="color:#6b7280;font-size:0.9em">midspan deflection of a simply supported beam under a uniform load</p>

<ul>
  <li>\(\delta_{mid}\), deflection at midspan, m</li>
</ul>

## Shigley for this lecture

Each link opens the online reader at that spot, which needs your VitalSource access. The section number and page beside it work in any copy of the book.

- [Chapter 4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/164[data-uuid-ee61bd98efdd41e19eec3e781557ff76]!/4), Deflection and stiffness, opens with this lecture.
- [§7-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/288[data-uuid-4b8cc6ed97ee414089cdf1682d891bab]!/4), pp. 403 to 406, Deflection considerations, especially Table 7-2: the gear-shaft limit that motivates the opening case. Chapter 7 comes later; use this section here only to see why stiffness matters.
- [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4), p. 180, Spring rates, and [§4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/168[data-uuid-0f9d708f4a3f42d8852d3a6762e20f19]!/4/2[data-uuid-fb3f960131214b679126d881d15fd9b5]/8[data-uuid-06ab1fd1358e4b6faac03bcae660bccc]/11:62[ing%2C%20co]), p. 181, Tension, compression and torsion: a member's stiffness as a spring rate.
- [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182, Deflection due to bending, with worked [Example 4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/52[data-uuid-08394682a50147f2b9e473fac049bc3d]/2[data-uuid-6a570648959b40ed817a3a2e9ac74dc8]/1:9[e%204%2C%E2%80%931]), p. 184: the moment-curvature relation and double integration. [Figure 4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4/2[data-uuid-c0fe2eb5cd614bbfaaa4beab1f4d3154]/6[data-uuid-7da25ef874677b75fd5ffaf5728386f7]/44[data-uuid-dfbf803c1a984927ba691e9ae01d41c1]/22/2[data-uuid-173e2fc5e1a74247b7dfbd663ad426af]/4/1:12[ppo%2Crte]) (p. 183) is the simply-supported beam with uniform load that illustrates the integral relationships between load, shear, moment, slope and deflection.
- [§4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/172[data-uuid-e7d2f304bc194794b78de135a435ec6a]!/4), p. 186, Beam deflection methods, then [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, Beam deflections by superposition, with worked Examples [4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]) to [4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]), pp. 187 to 189, built on the beam cases tabulated in [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]) (p. 1047) of [Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4). Skip §4-6, singularity functions.
