# Homework 3: stress concentration and combined loading

Four problems, 100 points, about one hour. Each problem asks an engineering
question; choosing the method is part of the work. It practices a stress
concentration at a hole (Lecture 7), the critical point of parts that carry
bending, torsion, axial and shear loads at once (Lectures 8 and 9), and a
three-dimensional stress state inside a part (Lecture 10). Take every part as
linear elastic, below its yield strength.

**What every problem must show (required).** A sketch, with a free-body diagram
wherever there is a body to cut free; the stress element at each point you
check; the governing equations written in symbols before numbers go in; the
answer boxed, with units; a one-line sanity check; and a last line saying what
you asked an AI tool and what you used from its answer, or "None." ([AI-use
policy](../../course/ai-use-policy.md)). **Problem 3 must be worked in the full
structured format:** Given, Find, Sketch, Assumptions, Equations, Solve, Sanity
check.

Every equation you need is in Shigley Chapter 3 and Lectures 7 to 10; the
[notation page](../../course/notation.md) lists the symbols and sign
conventions. The [homework grading
rubric](../../assessments/rubrics/homework-grading-rubric.md) says how a key's
checklist is scored; corrections to graded work are each instructor's policy,
as the [syllabus](../../course/syllabus.md#policies-each-instructor-sets) says.

## Problem 1: One hand or two on a lug wrench (25 points, about 15 minutes)

A four-way lug wrench is made of solid steel bar 18 mm in diameter. The stem
runs from the socket on the lug nut to the point where it crosses the two side
arms, $s = 200$ mm from where the stem leaves the socket. Each side arm reaches
$a = 200$ mm from the stem's axis to the middle of the grip at its end.
Breaking the lug nut loose takes a torque of 140 N m.

![Model of a four-way lug wrench on a wheel hub: the stem runs horizontally from the socket on the lug nut, crosses the two side arms 200 mm from the socket, and ends in a fourth socket; a downward force F acts at the end of one side arm, 200 mm from the stem's axis](figures/hw3-p1-lug-wrench.png)

*The lug wrench on the nut, with the stem horizontal and the side arms level.
Computer-aided design (CAD) model and render: [make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw3-p1-lug-wrench.step)).*

There are two ways to turn it. With one hand, push straight down at the end of
one side arm. With two hands, push down at the end of one side arm and pull up
at the end of the other with an equal force. Either way the socket supplies
whatever force and moment hold the wrench in equilibrium. Neglect the wrench's
weight.

Which way should the wrench's instructions recommend, and by what factor
does it lower the largest normal stress and the largest shear stress in the
stem?

## Problem 2: Where will the oil hole crack? (25 points, about 15 minutes)

A hollow steel gearbox shaft, 40 mm outside and 32 mm inside diameter,
transmits a torque of 300 N m. Between its helical gear and the thrust bearing
it also carries an axial tension of 4.0 kN. In that length a radial oil hole
3 mm in diameter is drilled through the wall to feed oil from the bore to a
bushing. The bending moment at the hole is small enough to neglect. Take $x$
along the shaft and $y$ around its circumference at the hole; the torque's
direction makes $\tau_{xy}$ positive there, as defined on the
[notation page](../../course/notation.md).

![Model of a hollow shaft with a small radial hole through the top of its wall; arrows show the 4.0 kN axial pull at each end and the 300 N m torque, opposite at the two ends](figures/hw3-p2-oil-hole.png)

*The hollow shaft with its oil hole. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw3-p2-oil-hole.step)).*

The hole is small next to the shaft, so treat the wall around it as a wide flat
plate, loaded far from the hole by the stresses at the shaft's outside surface.
For a small circular hole in a wide plate whose far-field in-plane principal
stresses are $\sigma_A \ge \sigma_B$, the tangential stress at the edge of the
hole peaks at $3\sigma_A - \sigma_B$. The peak acts at the two ends of the
hole's diameter that is perpendicular to $\sigma_A$, and it points along
$\sigma_A$ (the flat-plate solution for a circular hole; with
$\sigma_B = 0$ it is the $K_t = 3$ of Lecture 7).

Where around the hole will a crack start, as an angle from the shaft's axis,
and how many times the plain shaft's largest principal stress does the edge of
the hole carry there?

## Problem 3: A street sign in the wind (35 points, about 22 minutes)

A street-name sign hangs from a side arm on a round steel post. The post is a
tube with a 60 mm outside diameter and a 4 mm wall, welded to a base plate. In
the design windstorm the wind on the sign gives a resultant force
$F = 450$ N, horizontal and normal to the sign's face. It acts at the sign's
center, $h = 2.5$ m above the base plate and $e = 1.2$ m from the post's axis,
measured along the arm. Treat the design wind as a steady load. Neglect the
weights of the post, arm and sign, and the wind on the post and arm.

![Model of a street sign: a tubular post rises from a square base plate; near its top a side arm reaches out and carries a hanging sign; the wind force of 450 N acts on the sign's center, 2.5 m above the base and 1.2 m from the post's axis](figures/hw3-p3-sign-post.png)

*The sign, the arm and the post. CAD model and render:
[make_cad_figures.py](figures/make_cad_figures.py)
([STEP file](figures/hw3-p3-sign-post.step)).*

Where in the post is the material most highly stressed, and what are the three
principal stresses and the largest shear stress there? Use the nominal
stresses in the tube; the weld is checked separately. Work this problem in the
full structured format.

## Problem 4: Inside a crank web (15 points, about 8 minutes)

At a point inside the web of a forged steel crankshaft, 3 mm below the
surface of the crankpin fillet, the stress components in the part's $x$, $y$
and $z$ axes are, in MPa:

$$
\boldsymbol{\sigma} =
\begin{bmatrix}
120 & 50 & 30 \\
50 & -40 & 30 \\
30 & 30 & 40
\end{bmatrix}
$$

The rows and columns are in the order $x$, $y$, $z$, so
$\sigma_x = 120$, $\sigma_y = -40$, $\sigma_z = 40$, $\tau_{xy} = 50$,
$\tau_{yz} = 30$ and $\tau_{zx} = 30$ MPa. The design rule for this forging
limits the largest shear stress anywhere in the web to 100 MPa.

Does this point meet the rule?

## Optional practice in Shigley

Worked examples with answers, for practice before you start (optional):
[Example 3-6, p. 111][X3-6] (three-dimensional stress and the three Mohr's
circles) and [Example 3-16, p. 137][X3-16] (a stress-concentration factor in
use).

<!-- shigley-links -->
[X3-6]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/134[data-uuid-c35abcc8ef6c49edb9dac688bb7e2923]!/4/2[data-uuid-f51b1d89299d4996b33b8f400952372a]/38[data-uuid-0712393032c2ff64c139817de2a458c2]/2[data-uuid-2393032c2ff64c139817de2a458c2071]/1:9[e%203%2C%E2%80%936]
[X3-16]: https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/146[data-uuid-b5c1e944be304919909a5347c649aabc]!/4/2[data-uuid-d79de405ff5c40a9ada9511c4a95eb21]/34[data-uuid-f06a15aa872c49218b4957c7a9be20cf]/2[data-uuid-f989d49c6fb14f17ba43aacea15e822e]/1:10[%203%E2%80%93%2C16]
