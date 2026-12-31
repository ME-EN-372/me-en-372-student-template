[weld coupons]:Parts.yaml#WeldCoupons
[worksheet]:Parts.yaml#Worksheet
[coupon card]:Parts.yaml#CouponCards

# Defect identification: name it, then price it (7 min)

The station set includes deliberately defective beads. Your job: **match
each defective [weld coupons]{Qty: 4, Cat: part} coupon to its defect name
and its load penalty** on the [worksheet]{Qty: 1, Cat: tool}.

## The defect lineup

| Defect | What it looks like | Where the strength goes |
|---|---|---|
| **Undercut** | A groove melted into the *base plate* along the weld toe | Notches the plate: stress concentration + reduced plate section at the exact line where weld stress peaks; penalizes the *joint*, even if the throat is full size |
| **Porosity** | Scattered round holes in the bead surface (worse hidden inside) | Reduces effective throat area, pores are area that carries nothing; scattered light porosity ≈ small penalty, clustered/linear porosity can be disqualifying |
| **Lack of fusion** | Bead sits *on* the plate like a caulk line; toe line looks rolled-over, cold, too smooth | The killer: the weld never bonded, so the effective throat can be a fraction of 0.707 *h*, a full-size-looking bead computing near zero |
| **Insufficient leg** | Bead visibly smaller than the specified size; fails the gauge blade | Direct linear penalty: *F*' ∝ *h*, so an 1/8 actual vs. 1/4 specified carries 50 % |

1. Examine each flagged coupon and assign **one primary defect name** from
   the lineup. Note the evidence (e.g., "toe groove catches a fingernail →
   undercut").
2. **Price the penalty, where it can be priced.** Only one of the four can be
   quantified from what you can measure at this station.
   - **Insufficient leg: yes.** The ratio *h*<sub>actual</sub> /
     *h*<sub>spec</sub>, straight off the gauge, against the specified leg
     printed on the [coupon card]{Qty: '1 per coupon', Cat: part}.
   - **Porosity: no.** Surface pore density is not lost throat area. What you
     can see is the surface, what carries load is the section, and the two
     are only loosely related. Record what you see, and write that pricing it
     needs a macro-etch section or a radiograph.
   - **Lack of fusion: no.** The fused length is precisely what a visual
     inspection cannot see, which is what makes this the dangerous one.
     Record the evidence and say the same thing.
   - **Undercut: no**, and for a different reason. It attacks the **plate**,
     so pricing it needs the base-metal section and the stress there. Flag
     "plate governs, check the base metal at the toe" and move on (Shigley
     treats the parent metal adjacent to the weld with its own allowable,
     Table 9-4 context).

   Writing "cannot be determined by visual inspection, needs a sectioned
   coupon" three times out of four is the correct answer here. It is the
   point of the exercise, not a failure to finish it.
3. Sort your defective coupons into three bins and record:

| Bin (course exercise, not a code criterion) | Criterion used today | Coupon nos. |
|---|---|---|
| **Meets the specified leg** | Full specified leg, no visible defect | |
| **Marginal, an engineer has to judge** | 15 % or less computed leg penalty, cosmetic defects only | |
| **Send it back** | Any lack of fusion, clustered porosity, or more than 15 % leg penalty | |

**These bins are a classroom rule, not an acceptance standard.** Real visual
acceptance under AWS D1.1 turns on the defect type, its size, its length, how
the member is loaded, and which weld category applies, and it does not reduce
to a single computed percentage. Do not write "passes inspection" on a
coupon: write which bin it landed in and by which rule.

> **What this shows:** the Ch. 9 equation assumes a *sound* weld, the
> defects are ways reality violates its assumptions. Undercut attacks the
> **plate**, porosity and lack of fusion attack the **effective throat
> area**, and insufficient leg attacks ***h*** directly. That is why
> inspectors gauge and probe rather than admire: three of the four defects
> are invisible to a glance at bead width.
