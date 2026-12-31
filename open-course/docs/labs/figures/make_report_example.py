"""Write the one-page example of the lab report layout as a PDF.

The example follows the six parts on docs/labs/lab-writeup-rubric.md, worked
on a part that is not one of the labs (a plain steel bar in tension), so it
shows the layout without answering any lab. The hand value and the percent
difference are computed here; the model's readings are illustrative and the
page says so.

The output keeps the file name lab02-report-example-format.pdf, which the
Lab 2 handout links. Run from anywhere (needs weasyprint):

    python make_report_example.py
"""
import math
from pathlib import Path

from weasyprint import HTML

HERE = Path(__file__).resolve().parent
OUT = HERE / "lab02-report-example-format.pdf"

# The illustration: a 12 mm steel bar, 200 mm long, pulled with 8 kN.
F = 8000.0          # N
d = 12.0            # mm
A = math.pi * d**2 / 4
sigma_hand = F / A  # MPa
# Illustrative model readings (not computed): mid-length on two meshes.
sigma_2mm, sigma_1mm = 70.9, 70.8
diff = 100 * abs(sigma_2mm - sigma_hand) / abs(sigma_hand)
mesh_change = 100 * abs(sigma_1mm - sigma_2mm) / abs(sigma_2mm)

HTML_TEXT = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
@page {{ size: Letter; margin: 0.8in 0.9in; }}
body {{ font-family: "DejaVu Serif", serif; font-size: 10.5pt; line-height: 1.35; color: #111; }}
h1 {{ font-size: 15pt; margin: 0 0 2pt 0; }}
h2 {{ font-size: 11.5pt; margin: 12pt 0 3pt 0; }}
p {{ margin: 3pt 0; }}
.note {{ color: #555; font-size: 9.5pt; }}
.eq {{ margin: 4pt 0 4pt 24pt; }}
table {{ border-collapse: collapse; margin: 4pt 0; font-size: 10pt; }}
th, td {{ border: 0.6pt solid #444; padding: 3pt 6pt; text-align: left; }}
.nw {{ white-space: nowrap; }}
.cap {{ font-size: 9.5pt; margin-top: 2pt; }}
.box {{ border: 0.8pt dashed #666; height: 1.25in; display: flex; color: #555;
        font-size: 9.5pt; padding: 8pt; }}
</style></head><body>
<h1>Lab report: an example of the layout</h1>
<p class="note">An illustration of the format on the lab reports page, worked on a part
that is not one of the labs: a steel bar, 12 mm in diameter and 200 mm long, pulled
with 8 kN. The hand value is computed; the model's readings are made up for the
illustration. Your report follows the same six parts with your own lab's numbers.
At most three pages.</p>
<p>Written by: Partner A and Partner B</p>

<h2>1. Hand calculations</h2>
<p>H-1. The axial stress in the bar, away from its ends:</p>
<p class="eq"><i>&sigma;</i> = <i>F</i>/<i>A</i> = 4<i>F</i>/(&pi;<i>d</i>&sup2;)
 = 4(8000 N)/(&pi;(12 mm)&sup2;) = {sigma_hand:.1f} MPa</p>
<p>where <i>F</i> is the axial force, <i>A</i> the cross-sectional area and <i>d</i>
the bar's diameter.</p>

<h2>2. Table 1</h2>
<p class="cap">Table 1. Axial stress in the bar at 8 kN, by hand and from the model.</p>
<table>
<tr><th>Quantity</th><th>Hand</th><th>Model</th><th>Where the model was read</th><th>Percent difference</th></tr>
<tr><td class="nw">Axial stress</td><td class="nw">{sigma_hand:.1f} MPa</td><td class="nw">{sigma_2mm:.1f} MPa</td>
<td>mid-length, 100 mm from each end</td><td>{diff:.1f} percent, model above</td></tr>
</table>
<p>Percent difference = 100 |model &minus; hand| / |hand|, with the hand value as the reference.</p>

<h2>3. The decision</h2>
<p>We read the stress at mid-length. A probe line along the surface showed it flat over
the middle of the bar and rising near the fixed end, where the support stops the bar from
narrowing as it stretches, so a reading there would describe the support rather than the
bar. Solved again with 1 mm elements instead of 2 mm, the mid-length reading moved from
{sigma_2mm:.1f} to {sigma_1mm:.1f} MPa ({mesh_change:.1f} percent), so the 2 mm mesh is fine
enough for the number in Table 1.</p>

<h2>4. Figure 1</h2>
<div class="box">Figure 1 goes here: the result plot, cropped to the part, the legend
readable, and the quantity and its value marked where it was read.</div>
<p class="cap">Figure 1. Axial stress in the bar on the 2 mm mesh; the probe at mid-length
reads {sigma_2mm:.1f} MPa.</p>
<p>Under the figure, the explanation the handout asks for: here, why the stress is the same
across the section away from the ends, and why it is not near the fixed end.</p>

<h2>5. Conclusion</h2>
<p>The model agrees with the hand formula to {diff:.1f} percent at mid-length, so it solves
the same idealized problem correctly. It says nothing yet about the real bar's material, its
threads, or how the load reaches it in service.</p>

<h2>6. AI use</h2>
<p>None. (Or, for example: "Asked an AI assistant to check the unit conversion in H-1;
checked its answer by hand.")</p>
</body></html>
"""

if __name__ == "__main__":
    HTML(string=HTML_TEXT).write_pdf(OUT)
    print(f"sigma = {sigma_hand:.2f} MPa, difference {diff:.2f} percent, "
          f"mesh change {mesh_change:.2f} percent; wrote {OUT.name}")
