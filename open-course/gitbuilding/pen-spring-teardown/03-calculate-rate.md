[worksheet]:Parts.yaml#Worksheet
[calculator]:Parts.yaml#Calculator

# Calculate k from Shigley Eq. 10-9 (7 min)

Now turn geometry into stiffness. You will need a
[calculator]{Qty: '1 per student', Cat: tool} for the fourth and third
powers. Work in consistent SI units on your
[worksheet]{Qty: '1 per student', Cat: tool}: *d* and *D* in **mm**, *G* in
**N/mm²** (MPa), and *k* comes out directly in **N/mm**.

1. Write down the assumed shear modulus (from the worksheet):
   *G* = 79 GPa = **79 000 N/mm²** (11.5 × 10⁶ psi). Treat that as an
   **assumed classroom value for hard-drawn steel spring wire**. The pen
   manufacturer does not publish the alloy, and *G* varies by a few percent
   across steel wire grades, so it is one of the reasons your calculated *k*
   will not match your measured *k* exactly.
2. Compute the spring rate:

   > *k* = *G* *d*<sup>4</sup> / (8 *D*<sup>3</sup> *N*<sub>a</sub>)

   **Worked example** (a typical pen spring. Use *your* numbers, not
   these): *d* = 0.40 mm, *D* = 4.0 mm, *N*<sub>a</sub> = 12:
   *k* = 79 000 × (0.40)⁴ / (8 × (4.0)³ × 12)
   = 79 000 × 0.0256 / 6144 ≈ **0.33 N/mm**.
3. Compare to your signed prediction from Step 1. Compute
   (predicted − calculated) / calculated × 100 % and write it down. No
   erasing the prediction, the gap is the data.
4. **Sensitivity check (do this, it's the punchline of the chapter).**
   Recompute *k* pretending you had measured *d* 10 % larger
   (i.e., 1.1 *d*). Because *k* ∝ *d*<sup>4</sup>, the result should be
   (1.1)⁴ ≈ 1.46 × your original *k*, a **46 % change from a 10 %
   measurement error**. Do the same for *D* 10 % larger:
   *k* ∝ 1 / *D*<sup>3</sup> gives (1.1)<sup>−3</sup> ≈ 0.75, a 25 % drop.

| Quantity | Value |
|---|---|
| *G* (N/mm²) | 79 000 |
| *k* calculated (N/mm) | |
| *k* predicted, from Step 1 (N/mm) | |
| Prediction error (%) | |
| *k* if *d* were 10 % larger (N/mm) | |
| *k* if *D* were 10 % larger (N/mm) | |

> **What this shows:** a helical compression spring is really a **torsion bar
> wound into a helix**. Eq. 10-9 is the wire-torsion result, and the
> *d*<sup>4</sup> in it is the polar second moment
> *J* = π *d*<sup>4</sup>/32 from the torsion formula. It leaves out the
> direct-shear and helix-angle contributions, which are small: direct shear
> adds a deflection of 1/(2*C*²) relative to the torsional part, so about
> 3 % at *C* = 4 and 0.3 % at *C* = 12. Small next to your measurement error,
> but not zero, and worth knowing the equation is an approximation rather
> than an identity.
>
> The sensitivity check is why your caliper technique in Step 2 matters more
> than any other single thing you did today. It is also a reason to be
> careful about what the comparison in Step 4 can prove: a single 0.01 mm
> caliper step at *d* = 0.40 mm moves calculated *k* by about 10 % all on its
> own, so an activity built on hand-held calipers cannot resolve a tight
> manufacturing tolerance even if the spring maker holds one.
