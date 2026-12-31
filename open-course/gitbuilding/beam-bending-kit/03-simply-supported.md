[hooked weights]:Parts.yaml#HookedWeights
[basswood beam]:Parts.yaml#BasswoodBeam
[dial indicator]:Parts.yaml#DialIndicator

# Test 1: simply supported beam with a point load (15 min)

Load Configuration A in steps, reading both [dial indicator]{Qty: 2, Cat: tool}s
at each step, then move the load and read again.

1. **Shape check first.** Swap in the [basswood beam]{Qty: 1, Cat: part} for
   thirty seconds, hang the full load at $x = a$, and look at the curve from
   bench level. Does it match your sketch? Where does the sag look largest,
   under the load or between the load and midspan? Note it, then put the
   aluminum bar back. Stop loading the basswood if it creaks or takes a set:
   it splits along the grain.
2. Add the [hooked weights]{Qty: 1, Cat: part} in 100 g steps to 500 g. After
   each step, let the needles settle and write both readings in the table.
3. Each 100 g step should add about the same deflection. If one step suddenly
   adds more, something shifted: unload, reseat, and restart the table.
4. At full load, press gently on the bar directly over the left support. The
   readings barely change, because a force through a support goes straight
   into that reaction and makes no shear or moment anywhere in the span.
5. **Move the load to midspan**, $a = 12$ in, and take the 500 g reading
   again. Leave both indicators where they are. The two columns are fixed
   stations on the bar, not positions relative to the load: in the first six
   rows indicator 1 sat under the load, and in this row the load sits over
   indicator 2.

**Deflection versus load, Configuration A.** Both columns are fixed stations,
measured from the left support:

| Load (g) | Load (lbf) | Load station $a$ (in) | δ at $x = 8$ in (in) | δ at $x = 12$ in (in) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8 | 0.000 | 0.000 |
| 100 | 0.220 | 8 | | |
| 200 | 0.441 | 8 | | |
| 300 | 0.661 | 8 | | |
| 400 | 0.882 | 8 | | |
| 500 | 1.102 | 8 | | |
| 500 | 1.102 | 12 | | |

Expect about 0.004 in per 100 g at both stations on the aluminum bar at
$L = 24$ in, reaching about 0.019 in at $x = 8$ in and 0.021 in at $x = 12$ in
at the full 500 g with the load at 8 in. The midspan station reads more than
the station under the load, which is the point of step 5 on the prediction
page. With the load moved to midspan, expect about 0.021 in at $x = 8$ in and
0.024 in at $x = 12$ in.

6. **Feel the reactions.** With 500 g hanging at $a = 8$ in, lift each end of
   the bar off its block with a fingertip, one at a time and barely, with the
   floor under the stack clear. The end nearer the load pushes harder, which is
   your predicted $R_1 > R_2$.

> **What this shows:** the straight line of δ against $P$ is superposition.
> The bar is linear-elastic, so deflection scales with load,
> $\delta \propto \frac{P L^3}{E I}$ (Shigley [§4-3](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/170[data-uuid-198ceb5bd3284d31a87875efe20c860a]!/4) (p. 182) to [§4-6](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/176[data-uuid-71741d22d65c44608277f6c0eedb6c07]!/4) (p. 189)). The lopsided
> reactions are $\sum M = 0$ at work: the nearer support carries the larger
> share, $R_1 = \frac{P (L - a)}{L}$. The moment peaks under the load, and so
> do the curvature and the bending stress $\sigma = \frac{M c}{I}$ (Shigley [§3-10](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/140[data-uuid-6f1f6542829446df8547c99613eede96]!/4) (p. 114)).
