# Analysis & wrap-up

Answer these five analysis questions in your worksheet file,
[`scratch/ruler-buckling.md`](https://github.com/ME-EN-372/me-en-372-student-template/tree/main/scratch) in one partner's repository (the
[worksheet layout](worksheet/ruler-buckling-worksheet.html) shows a table and answer space
for each). Each pair commits the file before the end of class.

**A-1.** Compute the **observed** $P_{\mathrm{cr}}$ ratios using your
pinned-pinned average as the baseline (divide every other case by the
pinned-pinned value). Compare against the **true theoretical ratios** for
this lab's per-test lengths $l$. These are $C(12/l)^2$ rather than
$C$ alone, because the C-clamps take 1 in of column
length and change $l$ between tests:

| Case | Observed ratio ($P_{\mathrm{cr}} / P_{\mathrm{pp}}$) | Theoretical ratio $C(12/l)^2$ | % error |
|---|---:|---:|---:|
| Fixed-Fixed | | 5.76 | |
| Fixed-Pinned | | 2.38 | |
| Pinned-Pinned | 1.00 | 1.00 | 0 |
| Fixed-Free | | 0.30 | |

**A-2.** Where is your **largest** error? Why is the **fixed** case
especially hard to realize physically? List **two** practical reasons your
hand-built fixed boundary might behave more like a partially-rotating spring
than an ideal fixed end.

**A-3.** Compute the **slenderness ratio** $l / k$ for each
test, where $k = \sqrt{I / A}$ is the **radius of gyration**, *I*
is the second moment of area from your warm-up P-2, and $A = b h$ is the
cross-section area of the ruler. Compare it with the transition value
$(l/k)_1 = (2\pi^2 C E / S_y)^{1/2}$ for that test's $C$. Is the Euler formula
appropriate, or should the Johnson parabolic formula be used? Shigley
[§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4), p. 221 covers the transition.

**A-4.** What would happen to $P_{\mathrm{cr}}$ if you used an **18-inch**
ruler instead of a 12-inch ruler of the same cross-section? Predict the
ratio in one short sentence (no recalculation needed if you reason from the
formula).

**A-5.** **Conceptual connection.** A bicycle seatpost is held by a binder
clamp around its lower section and supports the rider at its top, which of
the four end conditions best models this column under the rider's weight?
Justify in one sentence.

## Debrief (instructor-led, last 5 min)

- Class poll: which end condition was hardest to realize cleanly, and why?
- Show of hands: how many pairs got within 25 % of the theoretical
  fixed-fixed value? Within 50 %?
- Connection to design: a single column might shift from "near-pinned" to
  "near-fixed" depending on the moment connection at its top. How does an
  engineer choose $C$ **conservatively** when the actual condition is
  uncertain? ([L36](https://me-en-372.github.io/me-en-372-student-template/weeks/week-14/l36-euler-columns.html) gives Shigley's
  recommended values.)
- Real failures: introduce the AISC commentary on the effective-length factor
  (AISC's $K = 1/\sqrt{C}$) and the historical
  **Quebec Bridge (1907)** buckling collapse as a case study.

## Deliverables

- **Per pair:** `scratch/ruler-buckling.md` committed, with the data tables and A-1 through A-5.
- **Per student:** the P-3 loads and P-4 ranking, committed to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) before the first test.
- **Due:** end of class.

## Practice & self-check

Check your understanding before the exam. Use this lab's steel-ruler parameters
($E = 30 \times 10^6$ psi, $b = 1.0$ in, $h = 0.030$ in, so
$I = b h^3/12 = 2.25 \times 10^{-6}$ in⁴ and $A = b h = 0.030$ in²) and assume a
conservative yield strength $S_y = 80\,000$ psi. *(Answers are hidden one line
below each question, try it first.)*

**SC-1. Classify (Euler vs. Johnson).** Compute the radius of gyration
$k = \sqrt{I/A}$ and the transition slenderness $(l/k)_1 = \sqrt{2 \pi^2 C E / S_y}$
for each test.
Are the four test conditions governed by the Euler equation or the Johnson
parabola?
> *Self-check:* $k \approx 0.00866$ in. The slenderness $l/k$ is 1386
> (pinned-pinned, 12 in) or 1155 to 1270 (10 and 11 in); the transition
> $(l/k)_1$ is 86 for $C = 1$, 172 for $C = 4$, 122 for $C = 2$ and 43 for
> $C = 1/4$. Since $l/k \gg (l/k)_1$ in every case, all four are firmly in the
> **Euler** regime.

**SC-2. Factor of safety.** Take the pinned-pinned column (Test 1) under a
working load $P = 1.0$ lbf. What is the factor of safety $n = P_{\mathrm{cr}}/P$?
> *Self-check:* Your measured $P_{\mathrm{cr}}$ should be ≈ 4.6 lbf, so
> $n \approx 4.6 / 1.0 = \mathbf{4.6}$. (Compare against your own Test 1 average.)

**SC-3. Sensitivity to the end condition.** A junior engineer assumes a column
is fixed-fixed ($C = 4$), but the connections are slightly loose and it really
behaves as fixed-pinned ($C = 2$). By what factor is the *true* critical load
reduced relative to the engineer's assumption?
> *Self-check:* Because $P_{\mathrm{cr}} \propto C$, the ratio is
> $2/4 = \mathbf{0.50}$. The true critical load is only half the assumed
> value, a dangerously unconservative error. This is exactly why $C$ is chosen
> conservatively when the real end condition is uncertain (see Debrief).

## Going further

- **Primary text:** Shigley's *Mechanical Engineering Design* (11th ed.), 
  **[§4-12](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/188[data-uuid-1239bccdd87b46279dca86c722820065]!/4)** (long columns with central loading / Euler), **[§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4)** (intermediate
  columns / Johnson), **[§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4)** (columns with eccentric loading / secant
  formula), and **Table 4-3** (end-condition constants $C$).
- **Broader verification:** *Roark's Formulas for Stress and Strain* (9th ed.), 
  critical-load tables for many end conditions and cross-sections beyond the
  standard four.
- **Free online calculator:**
  [MechaniCalc Column Buckling Calculator](https://mechanicalc.com/reference/column-buckling)
. Check your hand calculations against an independent tool.

## Cross-references

- Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-14](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/192[data-uuid-6ea507763ce94891a705dffc2421d40d]!/4), $K$-factor table corresponds to **Shigley Table 4-3**
  (10th / 11th ed.).
