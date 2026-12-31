# L8 pre-class: combined loading I, picking the critical point

**Real parts carry several loads at once, so pick the point where those loads land together, write one stress element there, and let Mohr's circle finish the job.**

Pre-class for the Week 4 check-in, due Monday, September 21 at noon. Day one of three on combined loading. The second half is review: the three-circle Mohr's diagram was in mechanics of materials, and Lecture 2's plane-stress transformation is the tool it uses.

## 1. Everyday example: every pedal stroke bends the spindle and twists it at the same instant

<img src="" alt="Everyday example: every pedal stroke bends the spindle and twists it at the same instant" width="720">

Stand on a pedal and your weight bends the bottom-bracket spindle, the bending stress from Lecture 5. Push the crank around and you twist it, the torsional shear from Lecture 2. Both act at the same material point, so neither formula alone is the answer.

## 2. You do not check every section, you check the few that can govern

The sections that can govern are where the bending moment and the torque are largest, where the section changes, and at any stress concentration, which is what Lecture 7 was about. That leaves a short list of sections and a short list of points at each one.

<video controls preload="metadata" width="640" src="" poster="" title="You do not check every section, you check the few that can govern"></video>

<p style="color:#6b7280;font-size:0.9em">Shaft Design for INFINITE LIFE and Fatigue Failure in Just Over 10 Minutes, Less Boring Lectures (0:03 to 0:34). Excerpt shown for classroom instruction. <a href="https://youtu.be/Fp5-jjmaksM?t=3">Full video</a>.</p>

## 3. No single point carries every maximum, so the critical point is a choice

A round shaft leaves two candidates: the outer fiber, with bending, axial and torsion, and the side point on the neutral axis, with transverse shear, axial and torsion. Components add only at the same point, with their signs, so the critical point is the candidate where the surviving terms stack rather than cancel.

| Load | Stress | Largest at | Zero at |
|---|---|---|---|
| Axial P | σ = P/A | uniform over the section | nowhere |
| Bending M | σ = Mc/I | outer fiber | neutral axis |
| Torsion T | τ = Tr/J | outer surface | the axis |
| Transverse shear V | τ = VQ/(Ib) | neutral axis | outer fiber |

<ul>
  <li>\(\sigma\), normal stress, MPa</li>
  <li>\(\tau\), shear stress, MPa</li>
  <li>\(P\), axial force on the section, N</li>
  <li>\(A\), cross-sectional area, m²</li>
  <li>\(M\), bending moment at the section, N·m</li>
  <li>\(c\), distance from the neutral axis out to the point, m</li>
  <li>\(I\), second moment of area about the neutral axis, m⁴</li>
  <li>\(T\), torque on the section, N·m</li>
  <li>\(r\), distance from the shaft axis out to the point, m</li>
  <li>\(J\), polar second moment of area, m⁴</li>
  <li>\(V\), transverse shear force on the section, N</li>
  <li>\(Q\), first moment, about the neutral axis, of the area beyond the point, m³</li>
  <li>\(b\), width of the section at the point, m</li>
</ul>

- Solid round shaft, prismatic and linear-elastic, away from the ends and from section changes.
- The four formulas in the table are Shigley [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112 for P over A, [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114 for bending, [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118 for transverse shear and [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126 for torsion.

## 4. Put every stress acting at the critical point on one element

<img src="" alt="Put every stress acting at the critical point on one element" width="720">

At point A on the outer surface, x runs along the shaft axis and y is tangent to the surface. Bending and any axial force act on the x faces and add into one σx; the torsion gives τxy. The surface is traction-free, so σy is zero for this loading. Once the element is drawn, where the stresses came from stops mattering.

- The traction-free surface is the third direction: σz = τzx = τzy = 0.

## 5. The square along the axis shears; the one at 45 degrees keeps its right angles and changes its side lengths

Two marker squares on one rod, one along the axis and one at 45 degrees. The axial square shears into a rhombus, same side lengths and no right angles: pure shear. The 45-degree square keeps its right angles and becomes a rectangle, one pair of sides longer and one shorter: a pure normal-stress state. Same point, same load, and the 45-degree orientation is the principal one.

<video controls preload="metadata" width="640" src="" poster="" title="The square along the axis shears. The one at 45 degrees only stretches"></video>

<p style="color:#6b7280;font-size:0.9em">Principal stresses explained using an experiment (No Math), Solid Mechanics Classroom (0:13 to 0:51). Excerpt shown for classroom instruction. <a href="https://youtu.be/s4LfFwCidBc?t=13">Full video</a>.</p>

<img src="" alt="A square element in pure shear turned from 0 to 45 degrees in 5 degree steps beside its point on Mohr&#x27;s circle: the shear on its faces falls from tau to zero while the normal stress grows to plus tau on one pair of faces and minus tau on the other" width="720">

## 6. Hands-on demo: your marker square is the stress element

<img src="" alt="Hands-on demo: your marker square is the stress element" width="720">

On a foam rod (optional, on your own: half a pool noodle and a marker, the [foam-rod tutorial](../../../foam-rod-combined-loading/)), pull it and the marker square gets longer and thinner; twist it and the square shears, except the one drawn at 45 degrees, whose sides lie along the principal directions. Bend and twist together and the square on the fiber farthest from the neutral axis carries the largest normal stress. Write the element there.

## 7. Worked example: at point A on the outer fiber, bending and torsion combine and the transverse shear is zero

<img src="" alt="Worked example: at point A on the outer fiber, bending and torsion combine and the transverse shear is zero" width="720">

Point A is the outer-fiber candidate: bending plus torsion, no transverse shear. The spindle is 25 millimeters in diameter and carries M = 150 N·m and T = 100 N·m. Write σx and τxy, then take the center and radius of Mohr's circle for the two in-plane principal stresses and the largest shear. Work it before reading on.

## 8. Answer: C = 48.9 and R = 58.8 MPa, so the in-plane principal stresses are 107.7 and −9.9 MPa

<img src="" alt="Answer: C = 48.9 and R = 58.8 MPa, so the in-plane principal stresses are 107.7 and −9.9 MPa" width="720">

<img src="" alt="The spindle&#x27;s circle built in seven steps: X at 97.8 and 32.6, Y at 0 and minus 32.6, the center at 48.9, the radius 58.8, the circle, the principal stresses 107.7 and minus 9.9 MPa, and the in-plane largest shear at the top" width="720">

Call them σA and σB rather than σ1 and σ2: the third principal stress has not joined the list yet, and ranking comes two sections further down.

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{32M}{\pi d^3} = 97.8\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">bending stress at A, on the 25 mm diameter</p>

<ul>
  <li>\(\sigma_x\), bending stress at point A, along the shaft axis, MPa</li>
  <li>\(d\), spindle diameter, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau_{xy} = \frac{16T}{\pi d^3} = 32.6\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear at A, the same magnitude everywhere on the surface</p>

<ul>
  <li>\(\tau_{xy}\), torsional shear stress at point A, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle C = \frac{\sigma_x + \sigma_y}{2} = 48.9\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">the center of the circle, halfway between the two normal stresses</p>

<ul>
  <li>\(C\), center of Mohr&#x27;s circle, on the σ axis, MPa</li>
  <li>\(\sigma_y\), normal stress on the y face, zero on a free surface, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = 58.8\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">its radius, which is also the in-plane largest shear stress</p>

<ul>
  <li>\(R\), radius of Mohr&#x27;s circle, equal to the in-plane largest shear stress, MPa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \sigma_A,\ \sigma_B = C \pm R = 107.7,\ -9.9\ \mathrm{MPa}\)</p>

<p style="color:#6b7280;font-size:0.9em">the two in-plane principal stresses, not yet ranked against the third</p>

<ul>
  <li>\(\sigma_A\), larger of the two in-plane principal stresses, MPa</li>
  <li>\(\sigma_B\), smaller of the two in-plane principal stresses, MPa</li>
</ul>

## 9. In three dimensions there are three principal stresses and three circles

Three principal stresses on the axis, a circle on each pair, and every combination of normal and shear stress on any plane lands inside the shaded region.

<video controls preload="metadata" width="640" src="" poster="" title="In three dimensions there are three principal stresses and three circles"></video>

<p style="color:#6b7280;font-size:0.9em">Understanding Stress Transformation and Mohr&#x27;s Circle, The Efficient Engineer (6:12 to 6:50). Excerpt shown for classroom instruction. <a href="https://youtu.be/_DH3546mSCM?t=372">Full video</a>.</p>

## 10. A free surface is a principal direction, so zero is one of the three principal stresses

<img src="" alt="A circle on each pair of principal stresses" width="720">

<p style="color:#6b7280;font-size:0.9em">A circle on each pair of principal stresses</p>

σ1 ≥ σ2 ≥ σ3 by convention, and the absolute largest shear is half of σ1 minus σ3. A free surface carries no stress, which is what makes its direction principal, and where that zero ranks depends on the other two. Here 107.7 and minus 9.9 straddle zero, so zero is σ2. When both in-plane stresses share a sign, zero becomes an extreme and the biggest circle is one you would not otherwise have drawn, which is Shigley Figure [3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/10/6[data-uuid-d2a446c3cb834e8dba0047b0fe1dc00f]), p. 111.

## 11. Quick check: 100 and 50 MPa, both tensile and with no shear on those faces, are already principal; find the largest shear

<img src="" alt="Quick check: 100 and 50 MPa, both tensile and with no shear on those faces, are already principal; find the largest shear" width="720">

The face you look through carries nothing. Commit to a number for the largest shear before reading on. Away from its ends, the wall of a thin-walled closed-end pressure vessel is this state, with a hoop stress twice its axial stress.

## 12. With principal stresses of 100, 50 and 0 MPa the absolute largest shear is 50 MPa, on a plane tilted through the thickness

<img src="" alt="With principal stresses of 100, 50 and 0 MPa the absolute largest shear is 50 MPa, on a plane tilted through the thickness" width="720">

<img src="" alt="The three circles built in five steps: 100, 50 and 0 MPa ranked on the axis, a circle on each pair, and the largest, from 0 to 100, giving the absolute largest shear of 50 MPa" width="720">

Rank all three first: σ1 is 100, σ2 is 50, σ3 is 0. The three circles have radii 25, 25 and 50, so the absolute largest shear is 50 MPa, on a plane tilted 45 degrees through the thickness where in-plane work cannot see it. Answering 25 doubles the margin against a shear-based yield criterion.

## 13. The spindle's 107.7 MPa is well under yield, so the static check passes and the repeated pedal load is what will size it

Point A carries 107.7 MPa in tension and a largest shear of 58.8 MPa. A cold-drawn medium-carbon steel yields near 500 MPa, so the static margin is about four. Static yield is not what sizes a bottom-bracket spindle. Stiffness does, because a spindle that flexes wears its bearings, and fatigue does, because a pedal stroke repeats a few hundred thousand times a season. The stress scales with one over d cubed: a 22 millimeter spindle carries 158 MPa at A and a 20 millimeter one 210.

## 14. Rank the free-surface zero with the two in-plane principal stresses before taking the largest shear

<img src="" alt="Rank the free-surface zero with the two in-plane principal stresses before taking the largest shear" width="720">

Choose the critical point; write one stress element there; take the center and radius of Mohr's circle for the two in-plane principal stresses; rank all three, including the free-surface zero; the absolute largest shear is half of σ1 minus σ3. The spindle: 97.8 and 32.6 give 107.7 and minus 9.9, so the largest shear is 58.8 MPa. The trap state: 100 and 50 give 50 MPa, never 25.

- Lecture 9 on Wednesday, September 23 runs two full pipelines. Homework 3 is due Friday, September 25 at 5:00 pm; Homework 4, which is this material, Friday, October 2.

## 15. These equations carry a critical point from component stresses to the absolute largest shear

The two that get mixed up are the first two: pi d cubed over 32 for bending, pi d cubed over 16 for torsion. Rank all three principal stresses before using the last one. Shigley [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109 is the full treatment.

<p style="margin-left:2em">\(\displaystyle \sigma_x = \frac{32M}{\pi d^3}\)</p>

<p style="color:#6b7280;font-size:0.9em">bending stress at the outer fiber of a solid round shaft of diameter d</p>

<p style="margin-left:2em">\(\displaystyle \tau_{xy} = \frac{16T}{\pi d^3}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear at the outer surface of the same shaft</p>

<p style="margin-left:2em">\(\displaystyle C = \frac{\sigma_x + \sigma_y}{2}\)</p>

<p style="color:#6b7280;font-size:0.9em">center of Mohr&#x27;s circle for the element you drew</p>

<p style="margin-left:2em">\(\displaystyle R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}\)</p>

<p style="color:#6b7280;font-size:0.9em">its radius, which is also the in-plane largest shear stress</p>

<p style="margin-left:2em">\(\displaystyle \sigma_A,\ \sigma_B = C \pm R\)</p>

<p style="color:#6b7280;font-size:0.9em">the two in-plane principal stresses, read off the ends of the circle</p>

<p style="margin-left:2em">\(\displaystyle \tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}\)</p>

<p style="color:#6b7280;font-size:0.9em">principal direction. Keep σy in the denominator and use a two-argument arctangent</p>

<ul>
  <li>\(\theta_p\), angle from the x axis to a principal direction, degrees</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau_{max} = \frac{\sigma_1 - \sigma_3}{2}\)</p>

<p style="color:#6b7280;font-size:0.9em">absolute largest shear stress, once all three principal stresses are ranked</p>

<ul>
  <li>\(\tau_{max}\), absolute largest shear stress, MPa</li>
  <li>\(\sigma_1\), largest of the three principal stresses, MPa</li>
  <li>\(\sigma_3\), smallest of the three principal stresses, MPa</li>
</ul>

## Shigley for this lecture

Each link opens the online reader at that spot, which needs your VitalSource access. The section number and page beside it work in any copy of the book.

- [§3-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4), p. 101, Cartesian stress components: building the stress element at the critical point, and why a free surface makes it plane stress.
- [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102, Mohr's circle for plane stress, with worked Examples [3-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/32[data-uuid-fe39aedd869749f2bd84000a848c1a7e]/2[data-uuid-76624eabb9334c899f48777524fe3dde]/1:9[e%203%2C%E2%80%934]) and [3-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/30[data-uuid-4a53cb76dae2418d88309efdccd950ff]/2[data-uuid-31dd7072566e4e5da81f2793e807fe38]/1:9[e%203%2C%E2%80%935]), pp. 104 to 107, and [Figure 3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4/2[data-uuid-d629f411bebe426b9e36ce25ba1b0cb9]/36[data-uuid-460414f69c9a761300b194df6c6955a7]/18[data-uuid-f28628dbc4004e53999e5711364693ef]/4/2[data-uuid-a32f37b29fa844fca38917ffb31c41e5]/4), p. 106, the Mohr's circle diagram.
- [§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109, General three-dimensional stress, with worked [Example 3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]), p. 111: the three principal stresses, the principal shear stresses and the maximum shear stress. [Figure 3-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/14[data-uuid-7772f7e9cc254d22b99df521ea8f95ea]/4/2[data-uuid-e01b6261ae9e493b983b3e5682be0c70]/4/1:5[hr%E2%80%99%2Cs%20c]) (p. 110) is Mohr's circles for three-dimensional stress, and [Figure 3-16](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/10/6[data-uuid-d2a446c3cb834e8dba0047b0fe1dc00f]) (p. 111) is the plane stress element in which both non-zero principal stresses are positive, the case where the third circle sets the absolute maximum shear.
