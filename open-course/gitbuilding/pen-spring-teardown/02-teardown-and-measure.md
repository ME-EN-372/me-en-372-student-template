[click pen]:Parts.yaml#ClickPen
[calipers]:Parts.yaml#Calipers
[mm-grid card]:Parts.yaml#MmGridCard
[worksheet]:Parts.yaml#Worksheet
[parts tray]:Parts.yaml#PartsTray

# Teardown & measure d, D, N<sub>a</sub> (10 min)

## Extract the spring

1. Point the [click pen]{Qty: '1 per student', Cat: part} tip **down into the
   [parts tray]{Qty: '1 per pair', Cat: tool}**, cup your free hand loosely
   around the joint, and unscrew the barrel (most pens split just behind the
   tip cone; a few unscrew at the clicker end).
2. Let the parts slide out into the tray: ink cartridge, **spring**,
   and (depending on the pen) a clicker cam and plunger. **Lay them out in
   order, left to right, exactly as they came out**, this is your
   reassembly map for Step 5.
3. Slide the spring off the ink cartridge.

## Measure the spring

You need three numbers, and two of them need the calipers. Use the shared
[calipers]{Qty: '1 per 3 students', Cat: tool} when they reach you. While
waiting, count coils and read the free length on the
[mm-grid card]{Qty: '1 per student', Cat: tool}, which is a coil-counting aid
and nothing finer than that.

4. **Wire diameter *d*, calipers only.** Close the jaws gently on a single
   wire, do not squeeze; thin wire flattens. Measure at three spots and
   record the median. Typical pen springs: *d* ≈ 0.3-0.5 mm. At that size
   one 0.01 mm caliper step moves the calculated *k* by about 10 %, so this
   is the measurement worth taking slowly.
5. **Mean coil diameter *D*, calipers only.** Measure the **outside**
   diameter *D*<sub>o</sub> across the coils, then compute
   *D* = *D*<sub>o</sub> − *d* (the mean diameter runs through the wire
   centerline). Never read *D* straight off the grid card. Typical:
   *D* ≈ 3-5 mm.
6. **Total and active coils.** Count the **total** coils *N*<sub>t</sub>
   (tip of wire to tip of wire, count crossings on one side of the spring
   and expect a half-coil or so of ambiguity). Pen springs usually have
   plain or squared ends; the end coils that sit flat against the seat do
   not deflect. Record your best estimate of the **active** coils:
   *N*<sub>a</sub> ≈ *N*<sub>t</sub> − 2 for squared ends (Shigley
   Table 10-1), or *N*<sub>a</sub> ≈ *N*<sub>t</sub> for plain ends.
7. Also record the **free length** *L*<sub>0</sub> (uncompressed length), 
   you will need it in Step 4 to make sure your test load doesn't bottom
   the spring out.

| Quantity | Symbol | Trial 1 | Trial 2 | Trial 3 | Value used |
|---|---|---|---|---|---|
| Wire diameter (mm) | *d* | | | | |
| Outside coil diameter (mm) | *D*<sub>o</sub> | | | | |
| Mean coil diameter (mm) | *D* = *D*<sub>o</sub> − *d* | | | | |
| Total coils | *N*<sub>t</sub> | | | | |
| Active coils | *N*<sub>a</sub> | | | | |
| Free length (mm) | *L*<sub>0</sub> | | | | |

> **What this shows:** these are exactly the geometric inputs of Shigley
> Ch. 10. Compute your **spring index** *C* = *D* / *d* while you're at it.
> Shigley recommends 4 ≤ *C* ≤ 12 for manufacturable springs. Whether your
> pen spring lands in that band is a question, not a promise: the *D* and *d*
> ranges above allow anything from *C* = 6 to *C* = 16.7, so calculate yours
> and say where it sits.
>
> The distinction between *N*<sub>t</sub> and *N*<sub>a</sub> (Shigley
> Table 10-1) is not pedantry either, and the size of the error is something
> you can write down exactly rather than guess at. Because *k* goes as
> 1/*N*, using total coils where active coils belong gives
> *k*(*N*<sub>t</sub>) / *k*(*N*<sub>a</sub>) = *N*<sub>a</sub> / *N*<sub>t</sub>.
> For squared ends, *N*<sub>t</sub> = *N*<sub>a</sub> + 2, so a 12-active-coil
> spring is underpredicted by 1 − 12/14 = 14 %, and a 6-active-coil spring by
> 25 %. Short springs suffer more, which is why it matters here.
>
> If you cannot tell whether your ends are plain, squared, or squared and
> ground, ask the instructor rather than guessing. On a 4 mm coil the
> difference is hard to see and it goes straight into your answer.
