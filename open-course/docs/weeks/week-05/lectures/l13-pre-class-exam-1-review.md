# L13 pre-class: Exam 1 review

**Exam 1 follows one chain: external loads, internal loads, stress and deflection.**

This page completes the Week 5 pre-class reading and doubles as an Exam 1 study guide. Work the five-question self-test yourself, without notes, before opening the answers.

## 1. One bracket connects the Exam 1 topics

<img src="" alt="The bracket arm connects statics, stress and deflection on one free-body diagram." width="720">

<p style="color:#6b7280;font-size:0.9em">The bracket arm connects statics, stress and deflection on one free-body diagram.</p>

<img src="" alt="A four-step Exam 1 workflow connecting a free-body diagram and reactions to shear and moment, critical-section stress, and deflection, ending with the reminder to check both strength and stiffness" width="720">

Return to the bracket arm from L11 and ask three questions in order. What reactions does the wall supply? Which section and point carry the largest elementary stress? How far does the tip move? That sequence organizes the review below.

## 2. Set the Exam 1 boundary before choosing what to study

Exam 1 includes free-body diagrams and reactions; shear and moment diagrams; axial, torsional, bending and transverse shear stress; Mohr's circle for plane stress (Shigley [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102); and deflection by integration, superposition and Table A-9. The three-dimensional Mohr's diagram ([§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109), stress concentration factors and combined loading belong to Exam 2.

| ON Exam 1 (certified) | NOT on Exam 1 (moves to Exam 2) |
|---|---|
| Free-body diagrams, loads and reactions | Mohr's circle in 3D (three circles) |
| Shear and moment diagrams | Stress concentrations (Kt) |
| Stress basics: axial, torsion, bending, transverse shear | Combined loading and critical points |
| Mohr's circle in 2D (plane stress) | Failure theories (not taught yet) |
| Deflection: integration, superposition, Table A-9 |  |

## 3. Draw one reaction for each motion the support prevents

<img src="" alt="Draw one reaction for each motion the support prevents" width="720">

A pin supplies two force components, a roller supplies one force and a fixed support supplies two forces plus a moment. The fixed-end moment is the reaction most often omitted. Declare one sign convention on the sketch and keep it through the solution.

## 4. Read shear and moment diagrams from four relationships

<img src="" alt="Read shear and moment diagrams from four relationships" width="720">

A point force steps V. A concentrated couple steps M but not V. A distributed load sets the slope of V, and the area under V gives the change in M. The bending moment is extreme where V crosses zero.

<p style="margin-left:2em">\(\displaystyle \frac{dV}{dx}=-w(x)\)</p>

<p style="color:#6b7280;font-size:0.9em">distributed load sets the slope of the shear diagram</p>

<ul>
  <li>\(V\), internal shear force, N</li>
  <li>\(w\), distributed load, N/m</li>
  <li>\(x\), position along the beam, m</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \frac{dM}{dx}=V(x)\)</p>

<p style="color:#6b7280;font-size:0.9em">shear sets the slope of the moment diagram</p>

<ul>
  <li>\(M\), internal bending moment, N·m</li>
</ul>

## 5. Choose the section and point before selecting a stress formula

<img src="" alt="Match each internal load to the stress it creates at the chosen point." width="720">

<p style="color:#6b7280;font-size:0.9em">Match each internal load to the stress it creates at the chosen point.</p>

Once the internal-load diagrams are clear, use them to locate the governing section and then choose the point within it. Bending stress is largest at the outer fiber and zero at the neutral axis. For a rectangular section, transverse shear is largest at the neutral axis and zero at the outer surface.

<p style="margin-left:2em">\(\displaystyle \sigma=\frac{P}{A}\)</p>

<p style="color:#6b7280;font-size:0.9em">axial normal stress</p>

<ul>
  <li>\(\sigma\), normal stress, Pa</li>
  <li>\(P\), axial force, N</li>
  <li>\(A\), cross-sectional area, m²</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau=\frac{Tr}{J}\)</p>

<p style="color:#6b7280;font-size:0.9em">torsional shear stress in a circular shaft</p>

<ul>
  <li>\(\tau\), shear stress, Pa</li>
  <li>\(T\), torque, N·m</li>
  <li>\(r\), distance from the shaft axis, m</li>
  <li>\(J\), polar second moment of area, m⁴</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \sigma=\frac{Mc}{I}\)</p>

<p style="color:#6b7280;font-size:0.9em">bending normal stress</p>

<ul>
  <li>\(c\), distance from the neutral axis, m</li>
  <li>\(I\), second moment of area, m⁴</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \tau=\frac{VQ}{Ib}\)</p>

<p style="color:#6b7280;font-size:0.9em">transverse shear stress</p>

<ul>
  <li>\(Q\), first moment of area, m³</li>
  <li>\(b\), section width at the point, m</li>
</ul>

## 6. Support conditions change this deflection by a factor of 16

<img src="" alt="Support conditions change this deflection by a factor of 16" width="720">

For the same P, L, E and I, a cantilever with an end load moves 16 times farther than a simply supported beam with a center load. Selecting the correct support and load case matters more than the arithmetic.

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{tip}} = \frac{PL^3}{3EI}\)</p>

<p style="color:#6b7280;font-size:0.9em">cantilever, load at the free end</p>

<ul>
  <li>\(\delta_{tip}\), deflection at the free end of the cantilever, m</li>
  <li>\(L\), beam length, m</li>
  <li>\(E\), modulus of elasticity, Pa</li>
</ul>

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{mid}} = \frac{PL^3}{48EI}\)</p>

<p style="color:#6b7280;font-size:0.9em">simply supported, load at midspan</p>

<ul>
  <li>\(\delta_{mid}\), deflection at midspan of the simply supported beam, m</li>
</ul>

## 7. Superposition requires linear elasticity and small deflections

<img src="" alt="Superposition requires linear elasticity and small deflections" width="720">

For superposition, split the beam into Table A-9 cases, evaluate each deflection or slope at the same point and direction, then add with signs. Read the row's curve, not just its largest value. For a cantilever tip-load case, substitute x = L/2 to find the midspan deflection rather than halving the tip value.

## 8. Self-test: answer these five questions without notes

Write all five answers before continuing. Then use each missed item to decide what belongs in your study plan or on your reference sheet.

| # | Question |
|---|---|
| 1 | A cantilever carries a 1.2 kN load at its tip, 0.2 m from the wall. What does the wall supply? |
| 2 | A 1 m simply supported span carries 2 kN at its center. What is the largest moment, and where? |
| 3 | On a rectangular section, where is transverse shear largest, and how large against the average? |
| 4 | What two conditions must hold before you may superpose deflection cases? |
| 5 | A cantilever of length L carries P at its tip. Table A-9 gives the tip deflection. How do you get the deflection at midspan? |

## 9. Answer key: use each answer to locate the gap

Question 5 is the one most likely to expose a table-reading error. Read the cantilever row as a function of x and substitute x = L/2. The result is 5PL cubed divided by 48EI, or 5/16 of the tip value.

| # | Answer |
|---|---|
| 1 | Both: a 1.2 kN force and a 240 N-m reaction moment. A fixed support supplies a moment. |
| 2 | M_max = PL/4 = 500 N-m at midspan, and the area under V confirms it: 1 kN over 0.5 m. |
| 3 | At the neutral axis, tau_max = 3V/(2A), which is 1.5 times the average V/A. |
| 4 | Linear-elastic material and small deflections, so undeformed geometry still governs. |
| 5 | Read the row as a curve: delta(x) = Px^2(3L - x)/6EI at x = L/2, which is 5PL^3/48EI, or 5/16 of the tip value. |

## 10. The bracket arm closes the loop from reactions to deflection

Now close the loop on the bracket. The wall supplies 520 N and 276 N·m. The largest bending moment occurs at the wall, so the outer fiber there governs at about 52 MPa. The two deflection cases add to 1.45 mm at the tip. Against a 2 mm alignment limit, the design would be acceptable.

## 11. Make the reasoning visible on every long-form problem

<img src="" alt="Make the reasoning visible on every long-form problem" width="720">

Before calculating, include the fixed-end moment when needed, state a sign convention, choose one unit system and write the symbolic equation. Finish with units and a short sanity check. A visible setup makes both your reasoning and any arithmetic error easier to follow.

Use the course template in order: Given, Find, Sketch, Assumptions, Equations, Solve and Sanity check. If the final number is wrong, a clean setup still shows which parts of the method were right.

## 12. Exam 1 is 75 minutes in the Testing Center

Bring one non-CAS calculator and one single-sided 8.5 by 11 inch reference sheet. The exam provides the BYU mechanical engineering formula sheet, including Table A-9, plus material properties. It is closed-AI, closed-internet and proctored; phones and smartwatches are not allowed.

## Shigley for this lecture

Each link opens the online reader at that spot, which needs your VitalSource access. The section number and page beside it work in any copy of the book.

- The sections Exam 1 draws on: [§3-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/122[data-uuid-f42e40e3b3574b09a8e7eda67255c657]!/4), p. 92; [§3-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/124[data-uuid-87851bc026194372be056b2973d2e791]!/4), p. 94; [§3-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4), p. 102 (Mohr's circle for plane stress); [§3-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/138[data-uuid-5154b2b40db1422cb8ac0ae537a0244b]!/4), p. 112; [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4), p. 114; [§3-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4), p. 118; [§3-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4), p. 126; [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4), p. 182; [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187. The three-dimensional Mohr's diagram, stress concentration and combined loading ([§3-7](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4), p. 109, and [§3-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4), p. 136) are held for Exam 2.
- Their worked examples, 3-1 to 3-5, 3-7 to 3-15 and 4-1 to 4-4, are the closest thing the book has to practice problems with answers. The exam allows a prepared reference sheet, so note the equation numbers as you go.
