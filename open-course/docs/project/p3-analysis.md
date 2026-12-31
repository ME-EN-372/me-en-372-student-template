# P3: Analysis plan, hand calculations and preliminary model

**Required, one submission per team.** Which component qualifies and the limits
on the model are in the [brief](index.md#how-the-deliverables-connect); the
points are in the [rubric](rubric.md#p3-analysis-plan-29-points). The scope your
team posted at [Lab 9](../weeks/week-09/lab-9.md) and the model built at
[Lab 10](../weeks/week-10/lab-10.md) are the starting points. Hand in two files:

- one PDF of the filled-in template,
  [`project/p3-analysis.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/project/p3-analysis.md)
  in your team repository;
- the preliminary model as one archive (in Ansys Workbench, File, then
  Archive, which writes a `.wbpz` file).

The PDF has these parts, in the structured problem-solving format used in the
homework (given, find, sketch, assumptions, equations, solution with units,
sanity check):

1. **Load cases.** Normal operation, worst credible service (usually stall, jam
   or end of travel) and overload (from a source you can point to, such as a
   standard's test load or full body weight), each with its magnitude,
   direction, point of application and source; and the governing case, with
   the reason.
2. **Idealization.** The geometry and supports, sketched with dimensions, and
   every simplification ("the fillet is a sharp corner in the hand
   calculation", "the housing is rigid").
3. **Failure-mode hypothesis.** Static yielding or fracture, and at least one
   more mode the component can reach, each checked with its criterion or ruled
   out with a reason specific to this component. "The load is applied once at
   assembly and never cycles" is a reason; "fatigue does not apply" is not.
4. **Hand calculations** at the critical section: reactions and internal loads;
   section properties; nominal stresses; the stress concentration factor with
   its source; the combined stress and its criterion; each factor of safety
   beside a target design factor with its source; and a sources table giving
   every input's value, units, tier and citation, or its range if assumed.
5. **Checks, sanity and sensitivity.** The factor of safety for each mode, a
   reason the numbers are plausible, and the factor of safety at each end of
   the stated ranges of the two inputs with the largest effect.
6. **Preliminary model.** A table of the geometry as modeled, the material and
   its source, the loads, the supports and why they match the real part, and
   the element type and count; the quantity of interest with its first-pass
   value and a screenshot; and the agreement tolerance with its reason, written
   before you compare the two numbers. The model does not have to be converged
   or agree with the hand calculation yet; diagnosing the difference is P4's
   job.

The quantity of interest is the one P4 converges and compares, so it must be
something a mesh can converge: a stress over a named region at least one wall
thickness from any sharp inside corner, point load or fixed edge; a displacement
at a named point; or a reaction at a support.
