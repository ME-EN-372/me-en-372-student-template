# Warm-up (before class; nothing is handed in)

Work these five questions before class, in your notes or in your head. Nothing
is handed in and nothing is graded. Your P-3 loads and P-4 ranking are the
prediction: commit them to [`scratch/predictions.md`](https://github.com/ME-EN-372/me-en-372-student-template/blob/main/scratch/predictions.md) in your course repository
before the first ruler is loaded, and never revise them afterwards.

**P-1.** Write the Euler formula for $P_{\mathrm{cr}}$. Label every symbol.

**P-2.** For a standard 12-inch steel ruler approximately 1.0 in wide and
0.030 in thick, compute *I* for buckling about the **thin axis** (the axis that
lets the ruler bend most easily, the one with the small *h*). Take
$E_{\mathrm{steel}} = 30 \times 10^6$ psi.

**P-3.** Using your *I* from P-2 and the **per-test unsupported length** *L*
from the Setup page (12.0, 10.0, 11.0, 11.0 in for pinned-pinned, fixed-fixed,
fixed-pinned, fixed-free respectively, the C-clamps consume 1 in of grip at
each end they hold), compute the theoretical $P_{\mathrm{cr}}$ for each of the
four end conditions. Convert to lb-force. (For the nominal ruler your four
numbers should span roughly **1.4 lbf for fixed-free up to about 27 lbf for
fixed-fixed**, and the spread between them is the point of the lab.)

**P-4.** Rank the four end conditions from **highest** $P_{\mathrm{cr}}$ to
**lowest**. Write your ranking explicitly:
e.g., "fixed-fixed > fixed-pinned > pinned-pinned > fixed-free."

**P-5.** Real-world example: A vertical "Lally column" supporting a basement
beam typically has a fixed plate at the bottom and is welded to a beam at the
top, but with some rotational freedom. Which of the four end conditions best
approximates this column? Justify in one sentence.

## Everyday buckling around you

Once you have seen your first buckling failure, you start spotting the geometry
everywhere. Each example below is a slender compression member that fails by
*instability*, bowing sideways, well below the load that would crush the
material. Watch for the **slenderness ratio** $L / r$ (longer + thinner =
buckles sooner) and the **mode shape** (which of today's four end conditions it
most resembles).

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:0.6em;margin:1em 0;">
<div style="border:1px solid #ccc;border-radius:8px;padding:0.7em;"><div style="font-size:2em;line-height:1;">🥤</div><strong>Coffee stirrer / soda straw</strong><br>Push it end-to-end and it bows sideways well before the plastic crushes, elastic, recoverable buckling (try it!).</div>
<div style="border:1px solid #ccc;border-radius:8px;padding:0.7em;"><div style="font-size:2em;line-height:1;">📄</div><strong>Sheet of printer paper</strong><br>Compress it edge-to-edge and it wrinkles instantly, because its out-of-plane $I = b h^3/12$ is almost zero.</div>
<div style="border:1px solid #ccc;border-radius:8px;padding:0.7em;"><div style="font-size:2em;line-height:1;">📏</div><strong>Tape-measure tongue</strong><br>The curved cross-section keeps it stiff when extended, until it suddenly buckles into a fold.</div>
<div style="border:1px solid #ccc;border-radius:8px;padding:0.7em;"><div style="font-size:2em;line-height:1;">🥫</div><strong>Empty aluminum can</strong><br>Holds a small axial load, then collapses suddenly, a thin-shell buckling cousin of the column case.</div>
<div style="border:1px solid #ccc;border-radius:8px;padding:0.7em;"><div style="font-size:2em;line-height:1;">🏗️</div><strong>Strut channel (Unistrut) / studs</strong><br>Thin-walled sections that show local wrinkling or whole-member bowing depending on unsupported length.</div>
<div style="border:1px solid #ccc;border-radius:8px;padding:0.7em;"><div style="font-size:2em;line-height:1;">🎣</div><strong>Fishing rod / ski pole</strong><br>Extreme slenderness ratios on purpose, large elastic, recoverable deflection without breaking.</div>
</div>

## When buckling matters: the Quebec Bridge (1907)

In 1907 the south anchor arm of the Quebec Bridge cantilever truss collapsed
during construction, killing 75 workers. The lower **compression chords**, 
long, slender, built-up steel members, were undersized for the dead load of
the growing structure. They buckled laterally, exactly as Euler's formula
predicts: $P_{\mathrm{cr}} = \pi^2 E I / (K L)^2$. The design span had been
extended without re-checking $P_{\mathrm{cr}}$ for the heavier load, and the
Royal Commission identified inadequate cross-sectional area and insufficient
lateral stiffness as proximate causes. Today's lab is a hands-on, room-scale
version of the same calculation those engineers got wrong.

*Reference:* Report of the Royal Commission on the Quebec Bridge Inquiry,
Ottawa (1908).

## Reading

- Shigley [§4-11](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/186[data-uuid-82afa334bf914210b67d04de80275e3d]!/4/2[data-uuid-59d1632a017243788708d74ed9bdf425]/6[data-uuid-1c8ca801d925432296cf851ff9f957a0]/1:687[rea%2Cson]) to [§4-13](https://byu.vitalsource.com/reader/books/9781260407679/epubcfi/6/190[data-uuid-70c06c8698c243e0bbad42b10911d5df]!/4) (Euler / Johnson columns, effective length, *K*).
- The end-condition table corresponds to **Shigley Table 4-3** in the 2024 Release, which is the copy the links above open. Older editions number the same table 4-2.
