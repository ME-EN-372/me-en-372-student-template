# HW3 Problem 4 on the board: the breaker bar's critical point

Instructor copy for the board. Unpublished on purpose: it gives away Problem 4 of Homework 3, which is due Friday, September 25 at 5 pm, and the solution guide releases Monday, September 28 at 8 am.

**The problem.** An L-shaped breaker bar is loosening a seized bolt. The handle arm is a = 250 mm long and the operator pushes F = 250 N straight down at its end. The shank, perpendicular to the handle, is solid steel of d = 16 mm and runs b = 200 mm from the handle joint to the socket. At the socket end of the shank: (a) the torque, bending moment and transverse shear; (b) the two candidate critical points and the stress components at each; (c) which one governs, shown with numbers; (d) σ and τ at the governing point, then σ1 and τmax from Mohr's circle.

<img src="" alt="The homework figure with the socket-end section circled in red, beside an end view of the 16 mm shank: H at the top and bottom in the plane of bending, K at the two sides on the neutral axis, the torque drawn as an arc and the 250 N shear force drawn downward" style="max-width:100%;height:auto;">

Shigley for the steps: <a href="https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/130[data-uuid-4ad6d09ce8bb48aca14950692a3f6cb6]!/4">§3-5</a>, p. 101, for the stress element, <a href="https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/142[data-uuid-d7e1c8fe1824457f9081df1c7cb241b5]!/4">§3-11</a>, p. 118, for the transverse shear at the neutral axis, <a href="https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/144[data-uuid-327684bb534f4144bf04ce8dd84d24de]!/4">§3-12</a>, p. 126, for torsion, and <a href="https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/132[data-uuid-cb5b1908f56e45d6870cdcbda4c23d82]!/4">§3-6</a>, p. 102, for Mohr's circle.

## The whole solution as a slow loop

<img src="" alt="The twelve whiteboard frames below as a slow loop, two boards, one step every four seconds" style="max-width:100%;height:auto;">

## 1. Given

<img src="" alt="Board 1 with the title and the givens: an L-shaped breaker bar on a seized bolt, handle a = 250 mm with F = 250 N straight down at its end, shank d = 16 mm and b = 200 mm from the joint to the socket, the section at the socket end" style="max-width:100%;height:auto;">

Write the numbers as the class reads them out. Underline which length is which: a is the handle, b is the shank.

## 2. Sketch

<img src="" alt="An oblique sketch: the fixed block and socket on the left, the shank along x to the joint, the handle coming toward the viewer to the grip, F = 250 N straight down at the grip, the dimensions b = 200 and a = 250, and an x, y, z triad" style="max-width:100%;height:auto;">

Shank along x, handle toward the room, force straight down. The question is about the far end of the shank, where the socket grips the bolt.

## 3. Find

<img src="" alt="The four parts to find: T, M and V at the socket end; the two candidate points and their stresses; which one governs, with numbers; sigma, tau, sigma 1 and tau max there" style="max-width:100%;height:auto;">

Part (c) is the point of the problem. The candidate is not asserted, it is compared.

## 4. Part (a), the load reduction

<img src="" alt="On the right of board 1: the handle twists the shank, T = F a = 250(0.250) = 62.5 N·m; the shank's own length is the bending arm, M = F b = 250(0.200) = 50 N·m; V = F = 250 N; all three boxed, with a green note that a goes with T and b goes with M" style="max-width:100%;height:auto;">

Give pairs two minutes for this before writing it. The push at the end of the handle twists the shank about its own axis, so the handle length is the torque arm: T = 62.5 N·m. The same push bends the shank, and the bending moment grows along the shank to reach M = 250(0.200) = 50 N·m at the socket. V = 250 N. The common slip is swapping the two arms; walk the load path from the hand to the bolt to settle it.

## 5. Part (b), the two candidates

<img src="" alt="The two candidate points listed: H at the top and bottom with sigma = 32M over pi d cubed and tau = 16T over pi d cubed and no transverse shear; K on the neutral axis with tau = 16T over pi d cubed plus 4V over 3A and sigma = 0; a small end view of the shank with H and K marked" style="max-width:100%;height:auto;">

Draw the end view. H is the top and bottom of the shank, in the plane of bending: bending stress plus torsional shear, and no transverse shear because that is zero at the outer fiber of the bending. K is the two sides, on the neutral axis: no bending stress, but the torsional shear and the transverse shear both act there. Ask which components add at K and which cancel: they add on one side and subtract on the other, so take the side where they add.

## 6. Section properties

<img src="" alt="Board 1 finished, with the section properties at the bottom left: A = 201.1 mm squared and pi d cubed = 12,868 mm cubed" style="max-width:100%;height:auto;">

A = πd²/4 = 201.1 mm² and πd³ = 12,868 mm³, which is all the round-section formulas need. Clear the board, carrying the loads and these two numbers over.

## 7. Part (c), the two shears at K

<img src="" alt="Board 2: tau V = 4V over 3A = 4(250) over 3(201.1) = 1.66 MPa, boxed; tau T = 16T over pi d cubed = 16(62,500) over 12,868 = 77.7 MPa, boxed; K is pure shear at 79.4 MPa so sigma 1 = tau max = 79.4 MPa there; a green note that the transverse shear adds 2.1 percent" style="max-width:100%;height:auto;">

τV = 4V/3A = 1.66 MPa against τT = 16T/πd³ = 77.7 MPa. The transverse shear adds two percent. Finish the comparison anyway: K is in pure shear at 79.4 MPa, so at K both σ1 and τmax are 79.4 MPa. Those are the two numbers H has to beat.

## 8. Part (d), the stresses at H

<img src="" alt="sigma = 32M over pi d cubed = 32(50,000) over 12,868 = 124.3 MPa, boxed, and tau = 16T over pi d cubed = 77.7 MPa, boxed" style="max-width:100%;height:auto;">

σ = 32M/πd³ = 124.3 MPa and τ = 77.7 MPa, the same torsional shear as at K. Point out that the two boxed 77.7 values are the same number: torsion does not care where on the circumference you stand.

## 9. The element at H

<img src="" alt="The stress element at H with x along the shank: sigma = 124.3 MPa on the x faces, tau = 77.7 MPa on all four faces, and sigma = 0 on the free surface" style="max-width:100%;height:auto;">

x along the shank. The outer surface is free, so the stress normal to it is zero and there is no shear on that face.

## 10. Mohr's circle at H

<img src="" alt="Mohr's circle with the x face at (124.3, 77.7) and the y face at (0, -77.7), center 62.2, sigma 1 = 161.7 and sigma 3 = -37.4 at the crossings, sigma 2 = 0 at the origin, tau max = R = 99.5 at the top, and the two smaller circles in gray" style="max-width:100%;height:auto;">

Plot the x face at (124.3, 77.7) and the y face at (0, −77.7), join them, and draw the circle. C = 62.2 MPa, R = √(62.2² + 77.7²) = 99.5 MPa. The in-plane principals straddle zero, so the in-plane circle is the outer one of the three and τmax = R.

## 11. Which point governs

<img src="" alt="The verdict boxed: H has sigma 1 = 161.7 and tau max = 99.5 MPa, K has 79.4 and 79.4 MPa, so H governs on both measures; under the circle, C = 62.2, R = 99.5, sigma 1 = 161.7, sigma 3 = -37.4, tau max = 99.5 MPa" style="max-width:100%;height:auto;">

Put the two candidates side by side. H: σ1 = 161.7 MPa, τmax = 99.5 MPa. K: 79.4 MPa on both. H governs on both measures. The answers: T = 62.5 N·m, M = 50 N·m, V = 250 N; H governs; σ = 124.3 MPa, τ = 77.7 MPa; σ1 = 161.7 MPa, τmax = 99.5 MPa.

## 12. Closing question

<img src="" alt="Board 2 finished, with the closing line: the ratio of transverse to torsional shear is d over 3a = 2.1 percent, so when would K ever win?" style="max-width:100%;height:auto;">

The ratio of the two shears at K is τV/τT = d/3a, with the force cancelled out, so here it is 16/750 = 2.1 percent whatever the operator pushes with. K only competes when the shank is thick compared with the handle, which is not a wrench anyone would sell. That is the general lesson: for a slender member the transverse shear loses to bending and torsion, and the comparison in part (c) is how you earn the right to drop it.
