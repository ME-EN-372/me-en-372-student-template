"""Recompute every number stated in Week 13 and compare it with the pages.

Each check names the page, the exact text that carries the number (the script
finds and prints its line), the value as written, and the value recomputed
here from the stated inputs. Where it is cheap, a result is also checked a
second way: equilibrium of the whole shaft, the moment found from the other
side of the cut, a second formula, or a ratio found two ways. Exits non-zero
on any mismatch or any text not found.

Run from anywhere:  python check_week13.py
"""
import math
import sys
from pathlib import Path

WEEK = Path(__file__).resolve().parents[1]
rows, failures = [], 0


def find_line(page, text):
    for n, line in enumerate((WEEK / page).read_text().splitlines(), 1):
        if text in line:
            return n
    return None


def check(label, page, text, written, computed, decimals):
    """written: the number as printed; computed: recomputed here; decimals:
    the digits printed after the point, so the tolerance is half the last
    digit."""
    global failures
    line = find_line(page, text)
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    ok = line is not None and abs(written - computed) <= tol
    failures += not ok
    rows.append((label, f"{page}:{line if line else '??'}", written,
                 round(computed, decimals + 2), "ok" if ok else "MISMATCH"))


def second(label, value, expected, tol=1e-9):
    """A second-way check that does not depend on any page text."""
    global failures
    ok = abs(value - expected) <= tol
    failures += not ok
    rows.append((label, "(second way)", round(value, 6), round(expected, 6),
                 "ok" if ok else "MISMATCH"))


L35 = "l35-teardown-showcase.md"
DECK = "slides/l35-showcase-pre-class.html"

# ---------------------------------------------- L35 Example 1, Lewis stress
m, NP, NG, F, T = 1.25, 15, 60, 10.0, 4.0e3      # mm, teeth, mm, N mm
YP, YG, n, Sy = 0.290, 0.422, 60.0, 530.0        # -, -, rev/min, MPa
d = m * NP
Wt = 2 * T / d
V = math.pi * (d / 1000) * n / 60
Kv = (6.1 + V) / 6.1
sP = Kv * Wt / (F * m * YP)
sG = Kv * Wt / (F * m * YG)
check("Ex1 pitch diameter (mm)", L35, r"= (1.25\ \text{mm})(15) = 18.75$ mm", 18.75, d, 2)
check("Ex1 W^t (N)", L35, r"/(18.75\ \text{mm}) = 426.7$ N", 426.7, Wt, 1)
check("Ex1 pitch-line velocity (m/s)", L35, r"(60\ \text{rev/min})/60 = 0.0589$ m/s", 0.0589, V, 4)
check("Ex1 K_v", L35, r"$K_v = (6.1 + 0.0589)/6.1 = 1.010$", 1.010, Kv, 3)
check("Ex1 pinion Lewis stress (MPa)", L35, r"(1.25\ \text{mm})(0.290)] = 119$ MPa", 119, sP, 0)
check("Ex1 factor of safety", L35, r"$n = S_y/\sigma = 530/119 = 4.5$", 4.5, Sy / sP, 1)
check("Ex1 gear Lewis stress (MPa)", L35, r"[(10)(1.25)(0.422)] = 81.7$ MPa", 81.7, sG, 1)
check("Ex1 pinion teeth mesh 4 times as often", L35, "each one meshes four times as often", 4, NG / NP, 0)
check("Ex1 sanity: under a quarter of S_y", L35, "119 MPa is under a quarter of the yield", 0.2, sP / Sy, 1)
second("Ex1 gear/pinion stress ratio is Y_P/Y_G", sG / sP, YP / YG)
second("Ex1 W^t from the gear side: same tangential load", 2 * (T * NG / NP) / (m * NG), Wt)
second("Ex1 sanity: sP/Sy below 0.25", float(sP / Sy < 0.25), 1.0)

# ------------------------------------- L35 check yourself 1, jammed cutters
Wj = 2.5 * Wt
sj = Wj / (F * m * YP)                           # K_v = 1 at zero speed
check("Q1 jam load (N)", L35, r"$W^t = 2.5(426.7) = 1067$ N", 1067, Wj, 0)
check("Q1 jam stress (MPa)", L35, r"$\sigma = 1067/[(10)(1.25)(0.290)] = 294$ MPa", 294, sj, 0)
check("Q1 jam factor of safety", L35, r"$n = 530/294 = 1.80$", 1.80, Sy / sj, 2)
second("Q1 jam stress by scaling Example 1", 2.5 * sP / Kv, sj)

# ------------------------------------------ L35 Example 2, pinion shaft notches
phi = math.radians(20)
W = Wt / math.cos(phi)
Lb, xp, xs, xg = 40.0, 11.0, 6.0, 17.0           # mm
RA = W * (Lb - xp) / Lb
RB = W * xp / Lb
Ms = RA * xs
Mg = RB * (Lb - xg)
s0s = 32 * Ms / (math.pi * 10.0 ** 3)
s0g = 32 * Mg / (math.pi * 9.6 ** 3)
pk_s, pk_g = 1.7 * s0s, 5.0 * s0g
check("Ex2 resultant tooth force (N)", L35, r"$W = W^t/\cos 20° = 454.0$ N", 454.0, W, 1)
check("Ex2 given W^t (N)", L35, r"$W^t = 426.7$ N it has a radial part", 426.7, Wt, 1)
check("Ex2 R_A (N)", L35, r"$R_A = W(40 - 11)/40 = 329.19$ N", 329.19, RA, 2)
check("Ex2 R_B (N)", L35, r"$R_B = W(11)/40 = 124.86$ N", 124.86, RB, 2)
check("Ex2 M at shoulder (N mm)", L35, r"$M = R_A(6\ \text{mm}) = 1975$ N mm", 1975, Ms, 0)
check("Ex2 M at shoulder (N m)", L35, r"= 1975$ N mm $= 1.98$ N m", 1.98, Ms / 1000, 2)
check("Ex2 M at groove (N mm)", L35, r"$M = R_B(40 - 17)\ \text{mm} = 2872$ N mm", 2872, Mg, 0)
check("Ex2 M at groove (N m)", L35, r"= 2872$ N mm $= 2.87$ N m", 2.87, Mg / 1000, 2)
check("Ex2 sigma_0 shoulder (MPa)", L35, r"[\pi(10\ \text{mm})^3] = 20.12$ MPa", 20.12, s0s, 2)
check("Ex2 sigma_0 groove (MPa)", L35, r"[\pi(9.6\ \text{mm})^3] = 33.06$ MPa", 33.06, s0g, 2)
check("Ex2 peak at shoulder (MPa)", L35, r"$(1.7)(20.12) = 34.2$ MPa", 34.2, pk_s, 1)
check("Ex2 peak at groove (MPa)", L35, r"$(5.0)(33.06) = 165$ MPa", 165, pk_g, 0)
check("Ex2 ratio of peaks", L35, "with 4.8 times the peak stress", 4.8, pk_g / pk_s, 1)
second("Ex2 reactions sum to W (N)", RA + RB, W)
second("Ex2 M at shoulder from the right-hand piece", RB * (Lb - xs) - W * (xp - xs), Ms, 1e-9)
second("Ex2 M at groove from the left-hand piece", RA * xg - W * (xg - xp), Mg, 1e-9)
second("Ex2 W from its components", math.hypot(Wt, Wt * math.tan(phi)), W)
check("Ex2 figure: W in the alt text (N)", L35, "the tooth force W = 454.0 N down", 454.0, W, 1)
check("Ex2 figure: M at the shoulder (N mm)", L35, "1975 N mm at the shoulder", 1975, Ms, 0)
check("Ex2 figure: peak M under the pinion (N mm)", L35, "3621 N mm under the pinion", 3621, RA * xp, 0)
check("Ex2 figure: M at the groove (N mm)", L35, "2872 N mm at the groove", 2872, Mg, 0)
second("Ex2 figure: peak M from the right-hand piece", RB * (Lb - xp), RA * xp, 1e-9)
second("Ex2 sigma_0 from Mc/I at the groove",
       Mg * 4.8 / (math.pi * 9.6 ** 4 / 64), s0g)

# ------------------------------------- L35 check yourself 2, torque at the shoulder
tau0 = 16 * T / (math.pi * 10.0 ** 3)
tpk = 1.5 * tau0
vm = math.sqrt(pk_s ** 2 + 3 * tpk ** 2)
check("Q2 tau_0 at shoulder (MPa)", L35, r"[\pi(10\ \text{mm})^3] = 20.4$ MPa", 20.4, tau0, 1)
check("Q2 torsion peak (MPa)", L35, r"the peak is $(1.5)(20.4) = 30.6$ MPa", 30.6, tpk, 1)
check("Q2 von Mises at shoulder (MPa)", L35, r"$\sqrt{34.2^2 + 3(30.6)^2} = 63$ MPa", 63, vm, 0)
check("Q2 von Mises from the rounded values (MPa)", L35, r"$\sqrt{34.2^2 + 3(30.6)^2} = 63$ MPa",
      63, math.sqrt(34.2 ** 2 + 3 * 30.6 ** 2), 0)
check("Q2 groove peak repeated (MPa)", L35, "165 MPa. The groove stays critical.", 165, pk_g, 0)
second("Q2 tau_0 from Tr/J", T * 5.0 / (math.pi * 10.0 ** 4 / 32), tau0)

# ---------------------------------------------- L35 check yourself 3, bearing lives
life = (RB / RA) ** 3
check("Q3 R_A repeated (N)", L35, r"carries $R_A = 329.19$ N against", 329.19, RA, 2)
check("Q3 R_B repeated (N)", L35, r"against $R_B = 124.86$ N", 124.86, RB, 2)
check("Q3 life ratio", L35, r"(124.86/329.19)^3 = 0.0546$", 0.0546, life, 4)
check("Q3 about one eighteenth", L35, "life is about one eighteenth of B's", 18, 1 / life, 0)
second("Q3 life ratio from the moment arms (x_p/(L - x_p))^3", (xp / (Lb - xp)) ** 3, life)

# ---------------------------------------------- L35 presentation
s_nom = 60.0
check("Deck well-rounded shoulder peak (MPa)", DECK, "K_t = 1.7; a sharp shoulder fillet", 102, 1.7 * s_nom, 0)
check("Deck sharp shoulder peak (MPa)", DECK, "peaks of 102 and 162 MPa", 162, 2.7 * s_nom, 0)
check("Deck sled-runner keyseat peak (MPa)", DECK, "sled-runner K_t = 1.7, 102 MPa", 102, 1.7 * s_nom, 0)
check("Deck end-mill keyseat peak (MPa)", DECK, "K_t = 2.14, 128 MPa", 128, 2.14 * s_nom, 0)
check("Deck ring groove peak (MPa)", DECK, "K_t = 5.0, a peak of 300 MPa", 300, 5.0 * s_nom, 0)
check("Deck answer: groove (MPa)", DECK, r"The groove: \(5.0 \times 60 = 300\) MPa", 300, 5.0 * s_nom, 0)
check("Deck answer: keyseat (MPa)", DECK, r"against \(2.14 \times 60 = 128\) MPa", 128, 2.14 * s_nom, 0)
check("Deck answer: sharp shoulder (MPa)", DECK, r"at \(2.7 \times 60 = 162\) MPa", 162, 2.7 * s_nom, 0)
check("Deck title: groove almost twice a sharp shoulder", DECK,
      "almost twice as much as a sharp shoulder", 2, 5.0 / 2.7, 0)
check("Deck shredder W (N)", DECK, r"\(W = 454.0\) N", 454.0, W, 1)
check("Deck shredder R_A (N)", DECK, r"\(R_A = 329.19\) N", 329.19, RA, 2)
check("Deck shredder R_B (N)", DECK, r"\(R_B = 124.86\) N", 124.86, RB, 2)
check("Deck shredder M at shoulder (N mm)", DECK, r"\(M = 1975\) N mm at the shoulder", 1975, Ms, 0)
check("Deck shredder M at groove (N mm)", DECK, r"\(2872\) N mm at the groove", 2872, Mg, 0)
check("Deck shredder sigma_0 shoulder (MPa)", DECK, r"\(20.12\) MPa at the shoulder", 20.12, s0s, 2)
check("Deck shredder sigma_0 groove (MPa)", DECK, r"\(33.06\) MPa at the groove", 33.06, s0g, 2)
check("Deck shredder peak shoulder (MPa)", DECK, r"\(1.7 \times 20.12 = 34.2\) MPa", 34.2, pk_s, 1)
check("Deck shredder peak groove (MPa)", DECK, r"\(5.0 \times 33.06 = 165\) MPa", 165, pk_g, 0)
check("Deck shredder ratio", DECK, "The groove wins by a factor of 4.8", 4.8, pk_g / pk_s, 1)
check("Deck bolt failures add to 100 percent", DECK,
      "about 15 percent under the head, 20 percent at the end", 100, 15 + 20 + 65, 0)
check("Deck bearing: 25 percent more load", DECK, r"(1/1.25)^3 = 0.51\)", 0.51, (1 / 1.25) ** 3, 2)
check("Deck bearing: doubling leaves one eighth", DECK, "Doubling the load leaves one eighth",
      0.125, (1 / 2) ** 3, 3)
check("Deck summary: about half the life", DECK, "25 percent more load leaves about half the life",
      0.5, (1 / 1.25) ** 3, 1)
second("Deck bearing ratio from logs: 3 log(1/1.25)", math.exp(3 * math.log(1 / 1.25)),
       (1 / 1.25) ** 3)

# ------------------------------------------ interactive pieces (slides/week13-pieces.js)
import check_week13_pieces
check_week13_pieces.run(check, second, lambda label: rows.append((label, "(node not found)", "-", "-", "skipped")))

# ---------------------------------------------------------------- report
w = max(len(r[0]) for r in rows)
print(f"{'check':<{w}}  {'where':<44} {'written':>10} {'computed':>12}  result")
for r in rows:
    print(f"{r[0]:<{w}}  {r[1]:<44} {r[2]!s:>10} {r[3]!s:>12}  {r[4]}")
print(f"\n{len(rows)} checks, {failures} mismatches")
sys.exit(1 if failures else 0)
