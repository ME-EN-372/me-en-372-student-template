---
marp: true
paginate: true
size: 16:9
style: |
  section { font-size: 26px; }
  section h1 { font-size: 42px; }
  section h2 { font-size: 34px; }
  img { background: white; }
  .small { font-size: 20px; color: #555; }
---



# L3: Internal Loads & Shear-Moment Diagrams

## ME EN 372 · Machine Design · Wed Sep 9

**This lecture:** what's happening *inside* a loaded member, and the two diagrams
that tell you where it will break.

**Reminders:** HW 1 due **Fri 5:00 pm** · A0 due **Fri 5:00 pm** ·
add/drop deadline **Thu Sep 10**


---

## Cold open: where does a shelf bracket crack?

![h:420](figures/l3-shelf-bracket-vm.png)

**Vote:** at the wall, mid-span, or at the tip?


---

## The big idea: cut the member, expose the internal loads

Every support/load analysis so far gave you **external** forces.
Design needs what's happening at every **cross-section inside**.

1. Draw the free-body diagram, solve the **reactions** (you know this, HW 1).
2. **Cut** the member at position *x*; keep either piece.
3. The cut face must carry whatever equilibrium demands:
   - **N**, axial (normal) force
   - **V**, shear force
   - **M**, bending moment

The pair of plots **V(x)** and **M(x)** is the *map of demand* along the
member.


---

## Sign convention (pick one, never waver)

![h:330](figures/l3-sign-convention.png)

- **+V**: down on the right face of the left piece, rotates the element **clockwise**
- **+M**: **sagging**, compression on top, tension on bottom ("smile")


---

## Method 1: equilibrium of the cut piece

At any cut position *x*:

$$V(x) = \sum F_y \;(\text{of everything on the kept piece})$$

$$M(x) = \sum M_{\text{cut}} \;(\text{of everything on the kept piece})$$

**Recipe:** reactions first → cut in each region between load changes →
write V(x), M(x) per region → plot.

Keep whichever piece has **fewer loads**, the answer is the same.


---

## Worked: the shelf bracket

Cantilever, length **L = 250 mm**, tip load **P = 200 N**. Cut at *x* from
the wall, keep the **tip piece**:

- ΣF: V(x) = **+200 N**, constant
- ΣM at the cut: M(x) = **−P(L−x)** → **−50 N·m at the wall**, 0 at the tip

So: the moment magnitude is largest **at the wall**, that's where brackets
crack. The negative sign says **hogging**: tension on **top**.

**Check your intuition:** the top screw of a wall bracket is the one that
pulls out.


---

## Method 2: the differential relations (the graphical shortcut)

$$\frac{dV}{dx} = -w(x) \qquad \frac{dM}{dx} = V(x)$$

| Feature in the loading | Effect on V | Effect on M |
|---|---|---|
| Point force P | **jump** by P | kink (slope change) |
| Distributed w | slope = −w | curvature (parabola) |
| Applied couple | no change | **jump** |
| V crosses zero | crosses zero | **local extreme** |

**Both diagrams must close to zero at a free end.** If they don't, a
reaction is wrong.


---

## Demo: foam beam with grid lines

**Predict (write it down, 2 min):** for a beam bent into a smile,
which grid squares stretch, top or bottom? What happens to squares near
the supports vs. mid-span?

Then: bend, twist, overhang, and **reconcile** what you see with your
prediction.

- Tension side vs. compression side ↔ the **sign of M**
- Somewhere in between, a layer that does neither (we'll name it Monday)
- Grid squares near supports **skew**, that's shear distortion


---

## Board example: overhanging beam

![h:430](figures/l3-board-example-vm.png)


---

## The checks that catch every common error

1. **Closure:** V and M return to zero at a free end.
2. **Extremes of M** occur only where **V = 0** or at supports/couples.
3. **Jumps** in V match point forces; jumps in M match applied couples.
4. Distributed load ⇒ V has slope, **M has curvature** (no straight-line M
   under a UDL).
5. Both pieces of any cut give the **same** V and M (sign convention!).


---

## Wrap-up

- **HW 1 due Friday 5:00 pm**, Problem 5 is a shear, moment problem in the
  full structured template; use today's checks. Self-grading guide releases
  after the deadline.
- **A0 due Friday 5:00 pm**, GitHub username submitted, org invite
  accepted, first `@claude` ping posted.
- **Friday (L4): AI-in-engineering discussion**. Skim the course AI-use
  policy beforehand; come with one place AI helped you and one place it
  misled you.
- **Project:** Deseret Industries visit window is open (through Sep 19), schedule your
  team's trip; product-selection criteria sheet in hand.
- **Monday (L5):** bending stress, the moment diagram becomes σ.

