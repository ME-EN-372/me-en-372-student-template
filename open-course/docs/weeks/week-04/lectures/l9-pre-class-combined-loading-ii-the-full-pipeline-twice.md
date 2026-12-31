# L9 pre-class: combined loading II, the full pipeline twice

**Two complete worked problems, from raw loads to principal stresses, until the order of the steps is automatic.**

Pre-class for the Week 4 check-in, due Monday, September 21 at noon. The Week 4 pre-class pages for Lectures 8, 9 and 10 all feed that one check-in, so read this one before Monday, September 21, even though its class meets on Wednesday, September 23. Lecture 8 built the combined-loading pipeline one step at a time; this lecture runs it end to end on two shafts. Work both examples before you read their answers.

## 1. Everyday example: one point on the blender's output shaft carries torsion and bending at once.

<img src="" alt="Everyday example: one point on the blender&#x27;s output shaft carries torsion and bending at once." width="720">

The motor delivers torque T to the blender's output shaft. The gear mesh pushes on the teeth with a tangential force, and because the gear sits outboard of the last bearing, that same force also bends the shaft. Torsion and bending at one point, which is Lecture 8's setup, except that Lecture 8 handed you M and T and here you produce them from a gear force.

## 2. Full credit on Homework 4 and Exam 2 means every box of this table on your page.

Every step needs the one before it. Step 4 is the one to write out in full: σx = P/A ± Mc/I, τ = Tr/J, and VQ/(Ib) as well if the point you chose is on the neutral axis, with σy = 0 on a free surface.

| Step | Deliverable on your page |
|---|---|
| 1. Free body and reactions | Loads with directions and magnitudes |
| 2. Cut the critical section | Internal P, V, M, T at that cut |
| 3. Pick the critical point | Outer fiber or neutral axis: where terms stack (Lecture 8 table) |
| 4. Stress element | σx, τxy numbers on a drawn square |
| 5 to 6. Circle, rank three | C, R → σ1, σ2; add the 0; τmax = (σ1−σ3)/2 |

<ul>
  <li>\(P\), axial force at the cut, N</li>
  <li>\(V\), transverse shear force at the cut, N</li>
  <li>\(M\), bending moment at the cut, N·m</li>
  <li>\(T\), torque at the cut, N·m</li>
  <li>\(\sigma_x\), total normal stress on the x face of the element, MPa</li>
  <li>\(\tau_{xy}\), total shear stress on that element, MPa</li>
  <li>\(C\), center of Mohr&#x27;s circle, on the σ axis, MPa</li>
  <li>\(R\), radius of Mohr&#x27;s circle, equal to the in-plane largest shear stress, MPa</li>
  <li>\(\sigma_1\), largest of the three principal stresses, MPa</li>
  <li>\(\sigma_3\), smallest of the three principal stresses, MPa</li>
  <li>\(\tau_{max}\), absolute largest shear stress, MPa</li>
</ul>

## 3. Example 1: a 300 N gear-mesh force on an overhung 10 mm shaft; find the internal loads at the bearing cut first

<img src="" alt="Example 1: a 300 N gear-mesh force on an overhung 10 mm shaft; find the internal loads at the bearing cut first" width="720">

The output shaft leaves its last bearing and the driven gear sits 30 millimeters outboard. The mesh pushes tangentially with 300 newtons at the gear's 20 millimeter pitch radius, and the shaft is 10 millimeters in diameter. Reduce that force to the internal loads at the cut beside the bearing before reading on. With no shoulder or keyway between gear and bearing, that cut is the critical section.

## 4. One 300 N mesh force makes both T = 6.0 N·m and M = 9.0 N·m.

<img src="" alt="One 300 N mesh force makes both T = 6.0 N·m and M = 9.0 N·m." width="720">

The same 300 newtons makes the torque through the gear radius and the bending moment through the overhang. T is constant all the way back to the motor. M is largest at the bearing, because it grows linearly from zero at the gear. V is 300 newtons everywhere in the overhang.

<p style="margin-left:2em">\(\displaystyle T = W_t r = 300 \times 0.020 = 6.0\ \mathrm{N}\cdot\mathrm{m}\)</p>

<p style="color:#6b7280;font-size:0.9em">the gear radius turns the mesh force into torque</p>

<ul>
  <li>\(W_t\), tangential force at the gear mesh, N</li>
  <li>\(r\), gear radius, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle M = W_t L = 300 \times 0.030 = 9.0\ \mathrm{N}\cdot\mathrm{m}\)</p>

<p style="color:#6b7280;font-size:0.9em">the overhang turns the same force into bending at the bearing</p>

<ul>
  <li>\(L\), overhang from the bearing to the gear, m</li>
</ul>

## 5. Transverse shear is zero exactly at the outer fiber, so that point governs here

<img src="" alt="Transverse shear is zero exactly at the outer fiber, so that point governs here" width="720">

Bending peaks at the outer fiber and Q is zero there, so V drops out exactly rather than being neglected, and the element carries σx from M and τ from T. At the side point on the neutral axis the transverse part would be 4V over 3A, 5.1 MPa, against 30.6 MPa of torsional shear.

## 6. σx = 91.7 MPa and τ = 30.6 MPa give in-plane principal stresses of 100.9 and −9.3 MPa, so τmax = 55.1 MPa

<img src="" alt="C = 45.8, R = 55.1 → in-plane 100.9 and −9.3; ranked 100.9, 0, −9.3; τmax = 55.1 MPa" width="720">

<p style="color:#6b7280;font-size:0.9em">C = 45.8, R = 55.1 → in-plane 100.9 and −9.3; ranked 100.9, 0, −9.3; τmax = 55.1 MPa</p>

<img src="" alt="The blender shaft&#x27;s circle built in seven steps: X at 91.7 and 30.6, Y at 0 and minus 30.6, the center at 45.8, the radius 55.1, the circle, the principal stresses 100.9 and minus 9.3 MPa, and the in-plane largest shear at the top" width="720">

The in-plane principal stresses straddle zero, so the free-surface zero is the middle one and the in-plane radius is already the absolute τmax. A 300 newton force reaches 100 MPa because the shaft is 10 millimeters and the gear is overhung.

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{32M}{\pi d^3} = 91.7\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">bending stress at the outer fiber of a solid round shaft</p>

<ul>
  <li>\(d\), shaft diameter, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau = \frac{16T}{\pi d^3} = 30.6\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear at the surface of the same shaft</p>

<ul>
  <li>\(\tau\), torsional shear stress at the shaft surface, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle C = \frac{\sigma_x + \sigma_y}{2} = 45.8\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">center of the circle, with σy = 0 because the surface is free</p>

<ul>
  <li>\(\sigma_y\), normal stress on the y face, zero on a free surface, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau^2} = 55.1\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">its radius, which is also the in-plane largest shear stress</p>

## 7. Kt and Kts scale the nominal stresses at a shoulder, a keyway or a groove

<img src="" alt="Kt and Kts scale the nominal stresses at a shoulder, a keyway or a groove" width="720">

Trace the load path of a small geared machine and ask at each interface what load crosses it: torque at couplings, a tangential and a radial force at a gear mesh, bending wherever a force is offset from a bearing. Then check the shoulder, the keyway and the snap-ring groove. Kt scales the bending stress and Kts the torsional shear, and the circle is redrawn from the scaled components. Example 1's 101 MPa is what Shigley [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136 calls the nominal stress, and the crack starts at the feature rather than in the smooth run of shaft you sized.

## 8. Example 2: tension, bending and torsion act on the same rod at once, so σx has two terms

<img src="" alt="Example 2: tension, bending and torsion act on the same rod at once, so σx has two terms" width="720">

Tension, bending and torsion arrive together on a 20 millimeter rod: P = 10 kN, M = 50 N·m, T = 40 N·m. The one new move is that σx now has two terms, P over A and 32M over pi d cubed. They add on the tension side of the bending and fight on the other, so picking the side is part of picking the critical point. Two slips: dropping P over A, and mixing up A, pi d squared over 4, with the d cubed.

## 9. On the tension side the terms add: σ1 = 101.9 MPa and τmax = 54.1 MPa.

<img src="" alt="On the tension side the terms add: σ1 = 101.9 MPa and τmax = 54.1 MPa." width="720">

P over A is 31.8 MPa and bending is 63.7 MPa, so on the tension-side outer fiber σx is 95.5 MPa and τ is 25.5 MPa. C is 47.7, R is 54.1, and the principal stresses are 101.9, 0 and minus 6.4 MPa. On the other side σx is minus 31.9 MPa and τmax only 30.1 MPa, so the tension side governs.

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{P}{A} + \frac{32M}{\pi d^3} = 31.8 + 63.7 = 95.5\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">two normal-stress terms at the tension-side outer fiber</p>

<ul>
  <li>\(A\), cross-sectional area of the rod, m²</li>
</ul>

<p style="margin-left:2em">\(\displaystyle R = \sqrt{\left(\frac{\sigma_x}{2}\right)^2 + \tau^2} = 54.1\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">radius of the circle, and here also τmax, since the principals straddle zero</p>

## 10. The three mistakes that cost the most points are all procedural.

<img src="" alt="The three mistakes that cost the most points are all procedural." width="720">

One: combining stresses from different points. A maximum bending stress and a maximum transverse shear stress that occur at different points cannot be added, because stresses superpose only at the same point. Two: the missing P over A, which was 31.8 against 63.7 in example 2, a third of the margin. Three: reporting the in-plane radius as the largest shear when both in-plane principal stresses share a sign. Self-check: in-plane 120 and 30 MPa with nothing on the third face gives 60 MPa, not 45. Shigley Figure [3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/10/6[data-uuid-d2a446c3cb834e8dba0047b0fe1dc00f]), p. 111 draws that case: both in-plane principal stresses positive, and the biggest circle running from σ1 down to the free-surface zero.

## 11. This coupling failed at the key and keyseat, the corner Lecture 7 treats as a stress raiser

Example 1 turned a gear force into torque and bending and then into about 100 MPa. This is the same load path at its end. The pipeline gives the nominal stress and says the corner sees more; whether the key shears, crushes or fatigues under repeated starts are three separate checks from later in the course.

<video controls preload="metadata" width="640" src="" poster="" title="The key is the smallest part in the load path and the first to go"></video>

<p style="color:#6b7280;font-size:0.9em">key coupling failure between shaft and hub, jacques maurel (0:40 to 1:14). Excerpt shown for classroom instruction. <a href="https://youtu.be/2ra-CapAQeg?t=40">Full video</a>.</p>

## 12. Bring the torn-down product, bagged and binned, to the bazaar on Thu Sep 24.

Lab 4 meets Thursday, September 24 in the Weidman Center, not the computer lab; check Canvas the night before for the room. The teardown window closes Wednesday, September 23. The rest is in the table. The deliverable is individual and Lab 4 has no writeup.

| When / where | Thu Sep 24, your lab slot: venue on Canvas (not the computer lab) |
|---|---|
| Bring | Torn-down product, parts bagged/binned and labeled |
| Format | Gallery walk: half present, half circulate, swap midway |
| Your deliverable | 2 elements your product lacks + 1 sketched load path (individual) |
| At close | Parts into labeled storage bins |

## 13. The same six steps ran on two different load mixes, and the similar answers are a coincidence

<img src="" alt="The same six steps ran on two different load mixes, and the similar answers are a coincidence" width="720">

The blender shaft turned one 300 newton gear force into 6.0 and 9.0 N·m and then into σ1 of 100.9 MPa with τmax 55.1. The three-load rod started from 10 kilonewtons, 50 and 40 N·m and reached 101.9 with τmax 54.1. Three habits for Homework 4: one point per element, carry the axial term, rank three principals.

- In class on Wednesday, September 23: an instructor's pre-torn product, its load path traced in front of you. Homework 3 is due Friday, September 25 at 5:00 pm; Homework 4, this pipeline, Friday, October 2.

## 14. These equations carry a gear force to the absolute largest shear at one point

Use this while working Homework 4. Both worked examples had σy = 0, which is why C reduced to σx over 2, and the last line assumes all three principal stresses have been ranked. The transverse-shear relation is not here: it is Shigley [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118, with Table [3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]), p. 121 for the 4V over 3A of a round bar.

<p style="margin-left:2em">\(\displaystyle T = W_t r\)</p>

<p style="color:#6b7280;font-size:0.9em">a tangential force at a radius becomes torque</p>

<p style="margin-left:2em">\(\displaystyle M = W_t L\)</p>

<p style="color:#6b7280;font-size:0.9em">the same force, offset from a bearing, becomes a bending moment</p>

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{P}{A} + \frac{32M}{\pi d^3}\)</p>

<p style="color:#6b7280;font-size:0.9em">normal stress at the outer fiber of a solid round shaft, A = πd²/4</p>

<p style="margin-left:2em">\(\displaystyle \tau = \frac{16T}{\pi d^3}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear at the surface of a solid round shaft</p>

<p style="margin-left:2em">\(\displaystyle \sigma_{1,2} = C \pm R\)</p>

<p style="color:#6b7280;font-size:0.9em">the two in-plane principal stresses</p>

<ul>
  <li>\(\sigma_1,\ \sigma_2\), the two in-plane principal stresses, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}\)</p>

<p style="color:#6b7280;font-size:0.9em">radius of Mohr&#x27;s circle, with center C = (σx + σy)/2</p>

<p style="margin-left:2em">\(\displaystyle \tau_{\max} = \frac{\sigma_1 - \sigma_3}{2}\)</p>

<p style="color:#6b7280;font-size:0.9em">absolute maximum shear, after ranking all three principals</p>

## Shigley for this lecture

Each link opens the online reader at that spot, which needs your VitalSource access. The section number and page beside it work in any copy of the book.

- The stress formulas the pipeline uses: [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112 for P/A; [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 for bending, Equation 3-27; [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126 for torsion.
- The circle: [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102 for plane stress, with worked Examples [3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934]) and [3-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/2[data-uuid-31dd7072566e4e5da81f2793e807fe38]/1:9[e%203%2C%E2%80%935]), pp. 104 to 107, and [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109 for the three principal stresses, with worked [Example 3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]), p. 111.
- [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136 when a feature concentrates the stress: Kt and Kts, with worked [Example 3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/34[data-uuid-f06a15aa872c49218b4957c7a9be20cf]/2[data-uuid-f989d49c6fb14f17ba43aacea15e822e]/1:10[%203%E2%80%93%2C16]), p. 137.
- [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118, [Table 3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4/2[data-uuid-9a169ff7014748ce94fb686ed2ece18d]/70[data-uuid-3b55811d1cec42d39dda477a7c599e3f]/3:6[he%20%2Cpro]), p. 121, for the transverse shear check at the neutral axis.
