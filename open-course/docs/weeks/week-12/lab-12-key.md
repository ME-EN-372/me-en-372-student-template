# Lab 12 key

For [Lab 12](lab-12.md). Model: two steel plates 100 by 60 by 12 mm, so the
grip is $l = 24$ mm; an M10 bolt drawn as a plain 10 mm rod with a cylindrical
head and nut 16 mm across and 8 mm thick; preload $F_i = 26.1$ kN; frictional
contact between the plates (coefficient 0.2); external load in six steps up
to 12 kN.

## Reference numbers

| Quantity | Hand | Ansys 2024 R1, August 2026 draft | CalculiX, independent check |
|---|---:|---:|---:|
| Contact force between the plates, load step 1 | 26.1 kN | 22.5 kN for a 22.5 kN preload | 26.2 kN |
| Shank stress at mid-grip, load step 1 | 332 MPa | not recorded | 332 MPa |
| Bolt stiffness $k_b$ | 677 kN/mm (plain rod), 555 kN/mm (threaded bolt) | not recorded | 506 kN/mm |
| Member stiffness $k_m$ | 2117 kN/mm | not recorded | 2035 kN/mm |
| $C$, load on the 11 to 16 mm annulus | 0.242 (plain rod), 0.208 (threaded bolt) | 0.205 | 0.194 |
| $C$, load on the 16 to 30 mm ring | | 0.058 | 0.047 |
| $C$, load on the whole outer face | | 0.011 | 0.030 |
| Bolt force at $P = 12$ kN, annulus | 29.0 kN (plain rod), 28.6 kN (threaded bolt) | 28.6 kN (from 0.205) | 28.4 kN |
| Outer diameter of the clamped zone, load step 1 | 29.9 mm (a 30 degree cone) | 43 to 46 mm (22.5 kN preload) | 37 mm |

The Ansys values are not class results: the Fall 2026 class modeled the
preload only, at the video's 10 kN, and handed in one screenshot. They come
from the runs made in Ansys 2024 R1 for the August 2026 draft of this lab: the
three values of $C$ in the draft's handout, and the contact force and
clamped-zone diameter of a preload-only run at 22.5 kN in its model write-up.
That write-up read a sweep that returned 0.011, with the bolt's force nearly
flat, as a pretension left on Load. With the load on the whole face a locked
pretension also leaves the bolt's force nearly flat, as the CalculiX sweep
shows, so the whole-face 0.011 may or may not be a locked run.

**Hand values.**

1. $F_p = A_t S_p = (58.0\ \text{mm}^2)(600\ \text{MPa}) = 34\,800\ \text{N}$, and
   $F_i = 0.75\,F_p = 26.1\ \text{kN}$. The handout gives $S_p = 600$ MPa.
   ISO 898-1 lists 580 MPa for class 8.8 up to M16, which gives
   $F_i = 25.2$ kN; a report that uses it and names the source is right too.
2. $A_d = \dfrac{\pi d^2}{4} = 78.54\ \text{mm}^2$, and
   $\sigma = \dfrac{F_i}{A_d} = \dfrac{26\,100}{78.54} = 332\ \text{MPa}$.
3. Plain rod: $k_b = \dfrac{A_d E}{l} = \dfrac{(78.54)(207\,000)}{24} = 677\ \text{kN/mm}$.
4. Threaded bolt: $k_b = \dfrac{A_d A_t E}{A_d l_t + A_t l_d} = \dfrac{(78.54)(58.0)(207\,000)}{(78.54)(15) + (58.0)(9)} = 555\ \text{kN/mm}$.
5. $k_m = E d A \exp(B d/l) = (207\,000)(10)(0.787\,15)\exp\!\left(\dfrac{(0.628\,73)(10)}{24}\right) = 2117\ \text{kN/mm}$.
6. $C = \dfrac{677}{677 + 2117} = 0.242$ for the plain rod, and
   $C = \dfrac{555}{555 + 2117} = 0.208$ for the threaded bolt.
7. $F_b = F_i + C P = 26.1 + (0.242)(12) = 29.0\ \text{kN}$ (plain rod), and
   $26.1 + (0.208)(12) = 28.6\ \text{kN}$ (threaded bolt).
8. $P_0 = \dfrac{F_i}{1 - C} = 34.5\ \text{kN}$ (plain rod) and
   $P_0 = 32.9\ \text{kN}$ (threaded bolt), or 33.0 kN with $C$ rounded to
   0.208 first. The plates stay closed over the whole 12 kN sweep.

The cone diameter is the head's 16 mm plus a 30 degree spread through one
12 mm plate on each side, $16 + 2(12)\tan 30° = 29.9$ mm.

The CalculiX run is [ccx_lab12_bolted_joint.py](../../labs/checks/ccx_lab12_bolted_joint.py),
and [check_lab12.py](../../labs/checks/check_lab12.py) recomputes every hand
value on this page and the handout. The CalculiX model is a quarter of the
joint in 7668 quadratic tetrahedra, 2 mm near the bolt, with the preload put
across a cut through the shank in load step 1 and held in load steps 2 to 7, as the Load
and the Lock do in Ansys. Its $k_m$ and $k_b$ are the preload over the plates'
shortening and over the bolt's stretch at load step 1; its contact force, from the
stresses on the interface, is within half a percent of the bolt force. Each
load case takes 11 to 16 minutes on one core.

CalculiX reads $C$ 5 percent below Ansys on the annulus. A finer mesh, 1.5 mm
near the bolt (15 404 elements), gives $C = 0.1938$ there against 0.1942, so
the gap is not the CalculiX mesh; the likely cause is the Ansys run's contact
and bonding settings, which were not recorded. CalculiX is lower by about 0.01
on the ring, but higher by about 0.02 on the whole face. On those two faces
the bolt's force changes by less than 1 kN over the sweep, so small
differences in how the programs carry the load near the head are a large
fraction of $C$; both put $C$ under a third of its annulus value.

## Why the model reads close to the threaded bolt's 0.208

The model has no threads, so the like-for-like hand value is the plain rod's
0.242, and both programs read lower than it. The CalculiX stiffnesses show
why: the members' $k_m$ is 4 percent below Shigley's fit, but the bolt's $k_b$
is 25 percent below $A_d E/l$, because the head and the nut deform too, and
the bolt behaves like a plain rod about 32 mm long instead of 24 mm. The two
stiffnesses give $C = 0.199$, close to the slope of the sweep. The agreement
with 0.208 is therefore two differences cancelling: the missing threads make
the model's bolt stiffer than a real one, and the head and nut make it softer.
Full marks for that row compare with 0.242 and name the head and nut, or the
members' stiffness, as the cause of the lower reading; agreement with 0.208
alone explains nothing.

## The decision: acceptable answers

**The face that matches the hand model** is the 11 to 16 mm annulus. Shigley's
derivation of $C$ in §8-7 treats the bolt and the members as two springs
between the planes of the head and the nut, with the external load applied at
those planes; the annulus under the head and nut is where the model puts it.

**The second face.** Loading the 16 to 30 mm ring or the whole outer face
drops $C$ sharply (0.058 and 0.011 in Ansys, 0.047 and 0.030 in CalculiX).
The load no longer pulls on the head and the nut: it enters the plates beside
them and reaches the interface through the plates, where it mostly relieves
the contact pressure. The clamping force falls by nearly all of $P$, the head
and the nut barely move apart, and the bolt barely stretches. On the whole
face the bolt's force is not even a straight line in $P$: in CalculiX it dips
by 65 N up to $P = 4$ kN, as the bent plates press together near the hole,
then rises as the clamped zone shrinks. A report that fits a line through such
points and notes that they curve is right.

**What it means for a real joint.** Full marks need a stated direction and a
reason. Acceptable: the hand $C$ overstates the bolt's share when the load
enters away from the bolt, so it is safe for the bolt's own load and fatigue;
but the plates lose clamping force faster and separate below the hand $P_0$,
and a load off the bolt's axis can add prying, which raises the bolt's force.
Calling the hand value safe or unsafe without saying for what (the bolt's load
or the joint's separation) earns part of the row.

## Figure 1 and the explanation

Full marks need both contact-pressure plots with the clamped zone's outer
diameter marked, and an explanation that says: the bolt's force rises by $C P$
and the plates' clamping force falls by $(1 - C)P$, which shows as lower
contact pressure at load step 7 (on the annulus, about 16.4 kN of the 26.1 kN is
left); and once the clamping force reaches zero, at $P_0$, the plates separate
and the bolt carries every further newton. At load step 1 the
clamped zone is wider than the 30 degree cone's 29.9 mm in both programs
(37 mm where the CalculiX pressure ends, 43 to 46 mm in the draft's Ansys
run at 22.5 kN); its edge depends on the pressure taken as zero and on the mesh, so a
report that states its threshold earns the mark at any diameter from 30 to
46 mm. By load step 7 the zone keeps its size with the load on the annulus, and
shrinks to under 30 mm across with the load on the ring or the whole face.

## Common errors

- **The plate pair left Bonded:** the whole interface carries pressure, with
  no open rim, and the plates look stiffer.
- **The pretension left on Load in load steps 2 to 7:** the bolt's force stays at
  26.1 kN and $C$ reads 0.
- **The Working Load read in load step 1:** it read 0 N in the draft's preload-only
  run, in the load step that defines the pretension; the contact force is the check there.
- **The pretension's Adjustment read as a force:** it is the shortening, in
  mm.
- **A fixed support on an outer face:** it carries part of the external load
  and changes $C$.
- **$E$ in GPa in $k_m$ only:** $k_m$ comes out a thousand times too small and
  $C$ close to 1.
- **The video's 10 kN preload left in:** the shank stress reads
  $10\,000/78.54 = 127\ \text{MPa}$ instead of 332 MPa.
- **Concluding that the model proves the bolt is safe:** it checks the load
  sharing of an idealized joint, not the preload a wrench really gives or the
  threads, where a real bolt fails.
