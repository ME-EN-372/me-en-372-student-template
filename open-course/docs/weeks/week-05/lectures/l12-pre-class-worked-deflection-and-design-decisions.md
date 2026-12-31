# L12 pre-class: worked deflection and design decisions

**Use a table when it matches the beam, add geometry when it almost matches, and finish with a design decision.**

Pre-class for the Week 5 check-in, due Monday, September 28 at noon. L11 established why deflection matters and introduced the two solution methods. This page turns Table A-9 entries into answers for an off-table load, a closet rod and Wednesday's dial-gauge beam.

## 1. When the load is not at the tip, extend the tangent

<img src="" alt="A four-step cantilever construction for a point load at x equals a: the curved segment runs from the fixed end to the load, the zero-moment segment from a to L is straight, and extending the tangent gives v of L equals v of a plus theta of a times L minus a" width="720">

Start with a case that is almost in the table. For a cantilever carrying P at x = a, Table A-9 gives deflection and slope at the load. Beyond the load, M = 0, so the beam follows a straight tangent to the tip. Add that tangent extension to the deflection at a. Setting a = L recovers the familiar tip-load result.

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{tip}}=\delta(a)+\theta(a)(L-a)=\frac{Pa^2(3L-a)}{6EI}\)</p>

<p style="color:#6b7280;font-size:0.9em">tip deflection of a cantilever with a point load at x = a</p>

<ul>
  <li>\(\delta_{tip}\), deflection at the free end, m</li>
  <li>\(\delta\), deflection at the load, m</li>
  <li>\(\theta\), slope at the load, rad</li>
  <li>\(P\), point load, N</li>
  <li>\(a\), distance from the wall to the load, m</li>
  <li>\(L\), beam length, m</li>
  <li>\(E\), modulus of elasticity, Pa</li>
  <li>\(I\), second moment of area, m⁴</li>
</ul>

## 2. Try it: estimate the sag of a loaded closet rod

<img src="" alt="Try it: estimate the sag of a loaded closet rod" width="720">

Now use the same table on something familiar. Model the 1.2 m aluminum tube as simply supported with 15 kg of clothes spread uniformly along it. The outside diameter is 25 mm and the wall is 1.5 mm. Decide whether the sag is under 1 mm, a few millimeters or visible from across the room before reading on.

<p style="margin-left:2em">\(\displaystyle I=\frac{\pi(D^4-d^4)}{64}\)</p>

<p style="color:#6b7280;font-size:0.9em">second moment of area of a round tube</p>

<ul>
  <li>\(D\), outside diameter, m</li>
  <li>\(d\), inside diameter, m</li>
</ul>

## 3. The clothes alone produce 6.0 mm of midspan sag

<img src="" alt="The clothes alone produce 6.0 mm of midspan sag" width="720">

The tube has I = 7.68 times 10 to the minus 9 m⁴, and the clothes give w = 123 N/m. Table A-9 predicts 6.0 mm of sag, or span over 200. The tube is strong enough, but the deflection is easy to see.

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{mid}}=\frac{5wL^4}{384EI}=6.0\ \mathrm{mm}\)</p>

<p style="color:#6b7280;font-size:0.9em">simply supported beam with a uniform load</p>

<ul>
  <li>\(\delta_{mid}\), deflection at midspan, m</li>
  <li>\(w\), distributed load, N/m</li>
</ul>

## 4. A loaded garment bag raises the total sag to 13.7 mm

<img src="" alt="A loaded garment bag raises the total sag to 13.7 mm" width="720">

<img src="" alt="A three-step simply supported closet-rod calculation: distributed clothes produce 6.0 millimeters of sag, a loaded garment bag at midspan adds 7.7 millimeters, and the downward contributions combine to 13.7 millimeters" width="720">

A 12 kg garment bag at midspan adds a 118 N point load. Its 7.7 mm contribution adds to the 6.0 mm from the distributed clothes. The addition is valid while the material is linear elastic and the deflections are small. If the sag becomes large enough for clothes to slide toward the middle, the loading itself changes and this model no longer matches the rod.

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{total}}=\frac{5wL^4}{384EI}+\frac{PL^3}{48EI}=13.7\ \mathrm{mm}\)</p>

<p style="color:#6b7280;font-size:0.9em">uniform load plus a center point load on a simply supported beam</p>

## 5. Next, predict Wednesday's dial-gauge reading

<img src="" alt="The class measurement tests the hand prediction under a 10 N center load." width="720">

<p style="color:#6b7280;font-size:0.9em">The class measurement tests the hand prediction under a 10 N center load.</p>

The acrylic beam is 25 by 6 mm, simply supported over 400 mm, with E about 3.2 GPa and a 10 N center load. Use the center-load row of Table A-9. Write your result and identify the input you trust least before reading the prediction.

## 6. The model predicts 9.3 mm; the measurement tests its inputs

<img src="" alt="Compare the prediction with the measured value and trace the gap to uncertain inputs." width="720">

<p style="color:#6b7280;font-size:0.9em">Compare the prediction with the measured value and trace the gap to uncertain inputs.</p>

The calculation gives 9.3 mm, but a useful model also helps explain disagreement. Handbook values for acrylic's modulus range from about 2.8 to 3.3 GPa, enough to shift the prediction by nearly 1 mm. Support contact and gauge force add smaller effects. In class, first check the measured span and mass, then ask whether the modulus range explains what remains.

<p style="margin-left:2em">\(\displaystyle \delta_{\mathrm{mid}}=\frac{PL^3}{48EI}=9.3\ \mathrm{mm}\)</p>

<p style="color:#6b7280;font-size:0.9em">predicted center deflection before the class measurement</p>

## 7. Increasing tube diameter cuts the closet-rod sag by more than half

<img src="" alt="Increasing tube diameter cuts the closet-rod sag by more than half" width="720">

The calculation now becomes a design choice. Keeping the same wall thickness but increasing the outside diameter from 25 to 32 mm raises I by a factor of 2.2. Because deflection is inversely proportional to I, the predicted sag falls from 13.7 to 6.3 mm. The tradeoff is a larger, heavier and more expensive tube.

## 8. Use superposition by default when the table matches the beam

The pattern is consistent: use superposition for combinations of Table A-9 cases, and use integration when the table cannot reproduce the loading or when you need the full curve v(x). Either way, identify the supports, the point of interest and the sign convention before calculating.

| Method | Best when | Watch out |
|---|---|---|
| Integration | You need the full curve v(x) | Constants and segments multiply |
| Superposition + Table A-9 | You need δ at one point | Linear and small deflections only |

## 9. Lab 5 on Thu Oct 1 doubles as the Exam 1 question session; the in-class exam is Thu Oct 8 in the same lab slot

Lab 5 on Thursday, October 1 rebuilds the acrylic beam in Ansys against the hand calculation and measurement, with time for Exam 1 questions; bring your draft reference sheet. Homework 4, deflection, all Exam 1 material, is due Friday, October 2 at 5:00 pm. Lecture 13, the review, is Friday, October 2. The in-class Exam 1 is Thursday, October 8 in your lab slot; the take-home closes at 7:00 pm on Saturday, October 10. HW 5, indeterminate members and von Mises stress, is due Friday, October 9.

- Lab 5 Thu Oct 1: stage A rebuilds this beam in Ansys and compares deflections; stage B is mesh convergence and Kt
- Homework 4 (deflection, Exam 1 material) due Fri Oct 2, 5:00 pm. HW 5 (indeterminate members and von Mises) due Fri Oct 9
- Fri L13: Exam 1 review · in class Thu Oct 8 in your lab slot · take-home to 7:00 pm Sat Oct 10
- Exam 1 deflection scope: integration, superposition and Table A-9, including the untabulated-load case
- As of Wed Sep 30, every Exam 1 topic has been taught. L14 (Mon Oct 5) adds mixed worked examples; L15 (Wed Oct 7) uses compatibility for indeterminate members.

## Shigley for this lecture

Each link opens the online reader at that spot, which needs your VitalSource access. The section number and page beside it work in any copy of the book.

- [§4-5](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4), p. 187, Beam deflections by superposition, with worked Examples [4-2](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/10[data-uuid-6165310aae5a4f539cbc8ee8fe8959a2]/2[data-uuid-c176317c087b448298a89787ed74fe99]/1:9[e%204%2C%E2%80%932]) to [4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/22[data-uuid-4ea4b0e8ef3542eb989ddf89c96beef3]/2[data-uuid-1334b421f8d54d9b9fc0a79b664339db]/1:9[e%204%2C%E2%80%934]) (pp. 187 to 189) again and [Table A-9](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4/2[data-uuid-74b6291f54ef42d193479954c2b63c4d]/46[data-uuid-38d1d6cccd6f4dedb6c0635308559592]/2[data-uuid-1b9a28275136405fb1b029e47dfea2e5]/2[data-uuid-926669fbdbe34be78734353e80d926c1]/2/2[data-uuid-20fbe5d3a65e4c4086721465777d25b7]/4/1:25[lec%2Ctio]) (p. 1047) in [Appendix A](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/668[data-uuid-7cac8d576e854ee2b85bdaa7ebd569b1]!/4): superposition carried all the way to a design decision. [Figure 4-4](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/174[data-uuid-9148f9ab8072413f9f04a96be1b0301e]!/4/4[data-uuid-63c579043f7c4a43a2e93d0088c7385b]/18[data-uuid-30a43377afbd483fbbc4e96f50b0703b]/6[data-uuid-d55d2f7144ce4dbeb34d671770926bc0]/4/2[data-uuid-3bd3837b4533405ea02fdff69e545c20]/4/3:22[ly%20%2Cdis]) (p. 188) is the beam with a uniformly distributed load and an overhang force, solved as the deflections due to the uniform load only, plus the rest.
- [§4-1](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/166[data-uuid-721353a9321c4ceca3abd01d2955cc20]!/4), p. 180, Spring rates: reading a stiffness requirement as a spring rate.
