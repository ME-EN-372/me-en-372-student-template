"""Recompute every number the two Week 12 bolted-joint pre-class presentations
state (L33, joint stiffness; L34, bolt fatigue and bolt patterns).

check_week12.py imports this module and calls run(check, second), with the
same two functions check_week02.py defines:

* check(label, page, text, written, computed, decimals): page is relative to
  the week folder, text is an exact piece of the line that carries the
  number, written is the number as printed, computed is the value
  recomputed here, and decimals is the number of digits printed after the
  point (negative for a number rounded to tens or hundreds; the tolerance is
  half the last digit).
* second(label, value, expected, tol): a check made a second way, from
  equilibrium, a numerical integral or a second formula, that does not
  depend on any page text.

Inputs a slide gives (a table value, an assumed load, a value from a cited
report) are entered here exactly as the slide states them. Both decks follow
one joint: an M12 x 1.75 bolt of property class 10.9, 55 mm long and threaded
for 30 mm, clamping two steel plates 20 mm thick, preloaded to 0.75 F_p and
loaded by P = 24 kN per bolt.
"""
import importlib.util
import math
import re
import sys
from pathlib import Path

WEEK = Path(__file__).resolve().parents[1]
L33 = "slides/l33-joint-stiffness-pre-class.html"
L34 = "slides/l34-bolt-fatigue-patterns-pre-class.html"

TAN30 = 0.5774                     # as the one-material equation prints it
KIP = 4.448222                     # kN per kip

# First pages and links of the sections the decks cite, from
# course/shigley-links.md on main.
_V = "https://byu.vitalsource.com/reader/books/9781260407679/epubcfi"
SECTIONS = {
    "6-13": (345, _V + "/6/260[data-uuid-545d436d62524d769e81901e8251b020]!/4"),
    "8-1": (434, _V + "/6/300[data-uuid-fb4e4edf4d0042dc9e38bad6c6583895]!/4"),
    "8-4": (448, _V + "/6/306[data-uuid-1e41c714a81b48f8b511f205c8c0b2ec]!/4"),
    "8-5": (451, _V + "/6/308[data-uuid-1e98eb2c914445f79c3cdf6b5b4e26bd]!/4"),
    "8-6": (455, _V + "/6/310[data-uuid-8af599f6292c4d7ba49573fc3b16d9a8]!/4"),
    "8-7": (459, _V + "/6/312[data-uuid-8814e3a81c994b3a96da36048072cbeb]!/4"),
    "8-9": (464, _V + "/6/316[data-uuid-86882a4bc4c840c5b08eda75c16cb19e]!/4"),
    "8-10": (467, _V + "/6/318[data-uuid-b1a25e2ca1ae44ddbcbd8f52dd7f5bbd]!/4/2"
             "[data-uuid-31e273ce91b345a8a2d907be05e04a44]/10"
             "[data-uuid-d785c4641a4b42048aedc80426bf72a6]/2"
             "[data-uuid-f1044231a6fc4e6b95ca545ae43686b8]"),
    "8-11": (468, _V + "/6/320[data-uuid-4a3d91db8c98488b8233697eb638e31c]!/4"),
    "8-12": (475, _V + "/6/322[data-uuid-1d9effdcd4394434b0f3ee194a205060]!/4"),
}


def simpson(fun, a, b, n=2000):
    """Composite Simpson's rule with n (even) intervals."""
    h = (b - a) / n
    total = fun(a) + fun(b)
    for k in range(1, n):
        total += (4 if k % 2 else 2) * fun(a + k * h)
    return total * h / 3


def k_bolt(Ad, At, E, lt, ld):
    """Shank and thread in series, N/mm (areas in mm^2, E in MPa)."""
    return Ad * At * E / (Ad * lt + At * ld)


def k_one_material(E, d, l, tan=TAN30):
    """Members of one material, two equal cones from washer faces 1.5d."""
    return tan * math.pi * E * d / (
        2 * math.log(5 * (tan * l + 0.5 * d) / (tan * l + 2.5 * d)))


def k_frustum(E, d, t, D, tan):
    return tan * math.pi * E * d / math.log(
        (2 * tan * t + D - d) * (D + d) / ((2 * tan * t + D + d) * (D - d)))


def k_frustum_numeric(E, d, t, D, tan):
    """The frustum's compliance integrated along its thickness."""
    area = lambda x: math.pi * ((D / 2 + x * tan) ** 2 - (d / 2) ** 2)
    return 1 / simpson(lambda x: 1 / (E * area(x)), 0, t)


def goodman_Sa(Se, Sut, si):
    return Se * (Sut - si) / (Sut + Se)


def goodman_bisect(Se, Sut, si):
    """Alternating strength where the 45 degree load line from (si, 0) meets
    the Goodman line, found by bisection rather than by the formula."""
    lo, hi = 0.0, Se
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid / Se + (si + mid) / Sut < 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def group_forces(bolts, load_at, V):
    """Forces of a rigid plate on its bolts (kN) for an in-plane load V
    (vector, kN) applied at load_at (mm): each bolt resists an equal share
    of V plus a share of the couple at right angles to its radius."""
    n = len(bolts)
    cx = sum(b[0] for b in bolts) / n
    cy = sum(b[1] for b in bolts) / n
    rel = [(x - cx, y - cy) for x, y in bolts]
    Mz = (load_at[0] - cx) * V[1] - (load_at[1] - cy) * V[0]
    sr2 = sum(x * x + y * y for x, y in rel)
    c = -Mz / sr2
    on_plate = [(-V[0] / n - c * y, -V[1] / n + c * x) for x, y in rel]
    return [(-fx, -fy) for fx, fy in on_plate], on_plate, rel, Mz


def page_text(page):
    return (WEEK / page).read_text(encoding="utf-8")


# ------------------------------------------------------------- the joint
E, d, At, l, L = 207_000.0, 12.0, 84.3, 40.0, 55.0      # MPa, mm
Sp, Sut, Se = 830.0, 1040.0, 162.0                      # MPa, class 10.9
LT = 2 * d + 6
ld, lt = L - LT, l - (L - LT)
Ad = math.pi * d ** 2 / 4
kb = k_bolt(Ad, At, E, lt, ld)                          # N/mm
km = k_one_material(E, d, l)                            # N/mm
C = kb / (kb + km)
Fp = At * Sp / 1000                                     # kN
Fi = 0.75 * Fp
P = 24.0                                                # kN
Fb = C * P + Fi
Fm = (1 - C) * P - Fi
P0 = Fi / (1 - C)
n0 = Fi / (P * (1 - C))
nL = (Fp - Fi) / (C * P)
sig_i = Fi * 1000 / At
sig_a = C * P * 1000 / (2 * At)
sig_m = sig_i + sig_a
Sa = goodman_Sa(Se, Sut, sig_i)
nf = Sa / sig_a


def l33(check, second):
    # Slide 2: the head bolt (assumed values).
    p_cyl, bore, bolts = 8.0, 86.0, 4
    lift = p_cyl * math.pi * bore ** 2 / 4 / 1000                    # kN
    per_bolt = lift / bolts
    check("L33 head: lift on the head (kN)", L33,
          "86 mm bore pushes the head up with 46.5 kN", 46.5, lift, 1)
    check("L33 head: load per bolt (kN)", L33,
          "shared by about four bolts: 11.6 kN each", 11.6, per_bolt, 1)
    check("L33 head: title, about 12 kN per bolt", L33,
          "Each firing pulls about 12 kN on a head bolt", 12, per_bolt, 0)

    # Slide 4: bolt stiffness.
    check("L33 A_d (mm^2)", L33, r"\(A_d = \pi d^2/4 = 113.1\) mm²", 113.1, Ad, 1)
    check("L33 L_T = 2d + 6 (mm)", L33, r"threaded for \(L_T = 2d + 6 = 30\) mm",
          30, LT, 0)
    check("L33 l_d (mm)", L33, r"So \(l_d = L - L_T = 25\) mm", 25, ld, 0)
    check("L33 l_t (mm)", L33, r"and \(l_t = l - l_d = 15\) mm", 15, lt, 0)
    check("L33 bolt figure: shank length in the grip (alt text)", L33,
          "25 millimeters of unthreaded shank and 15 millimeters of thread", 25, ld, 0)
    check("L33 bolt figure: thread length in the grip (alt text)", L33,
          "25 millimeters of unthreaded shank and 15 millimeters of thread", 15, lt, 0)
    check("L33 bolt figure: grip (alt text)", L33,
          "The M12 bolt clamping a 40 millimeter grip", 40, ld + lt, 0)
    check("L33 k_b (N/mm)", L33,
          r"\(= 518\,800\ \text{N/mm}\)", 518800, kb, -2)
    check("L33 k_b in the title (kN/mm)", L33,
          r"in series: \(k_b = 518.8\) kN/mm", 518.8, kb / 1000, 1)
    k_b_sub = 113.1 * 84.3 * 207000 / (113.1 * 15 + 84.3 * 25)
    second("L33 k_b from the substitution as printed (N/mm)", k_b_sub, kb, 30)
    shank = ld / (Ad * E) * 1e6                    # micrometres per kN
    thread = lt / (At * E) * 1e6
    check("L33 shank flexibility (um/kN)", L33, r"\(l_d/(A_dE) = 1.07\) µm per kN",
          1.07, shank, 2)
    check("L33 thread flexibility (um/kN)", L33, "against 0.86 for the thread",
          0.86, thread, 2)
    second("L33 the shank is the more flexible part", float(shank > thread), 1.0)
    # Second way: add the two flexibilities in series.
    second("L33 k_b as the reciprocal of the summed flexibilities (N/mm)",
           1 / (ld / (Ad * E) + lt / (At * E)), kb, 1e-6)

    # Slide 5: member stiffness.
    check("L33 tan 30 degrees", L33, r"(\(\tan 30° = 0.5774\))", 0.5774,
          math.tan(math.radians(30)), 4)
    check("L33 k_m (kN/mm)", L33, r"\(k_m = 2235\ \text{kN/mm} = 4.3\,k_b\)",
          2235, km / 1000, 0)
    check("L33 k_m / k_b", L33, r"\(k_m = 2235\ \text{kN/mm} = 4.3\,k_b\)",
          4.3, km / kb, 1)
    tan = math.tan(math.radians(30))
    two = k_frustum(E, d, l / 2, 1.5 * d, tan) / 2
    second("L33 k_m: two equal frusta = one-material equation, exact tan 30 (N/mm)",
           two, k_one_material(E, d, l, tan), 1e-6)
    num = k_frustum_numeric(E, d, l / 2, 1.5 * d, tan) / 2
    second("L33 k_m: cone compliance integrated numerically (N/mm)", num, two, 1e-3)
    second("L33 k_m with tan 30 = 0.5774 against exact tan 30 (relative)",
           km / k_one_material(E, d, l, tan), 1.0, 1e-3)

    # Slide 6: load sharing.
    check("L33 C", L33, r"\(C = 518.8/(518.8 + 2235) = 0.188\)", 0.188, C, 3)
    check("L33 joint figure: preload (alt text)", L33,
          "the two lines cross at the preload, F_i equals 52.5 kilonewtons", 52.5, Fi, 1)
    # Second way: the parallel-spring split, from equal deflection.
    delta = P / (kb + km) * 1000                               # mm, P in kN
    second("L33 bolt share from equal deflection (kN)", kb * delta / 1000, C * P, 1e-9)
    second("L33 member share from equal deflection (kN)", km * delta / 1000,
           (1 - C) * P, 1e-9)

    # Slide 8: the 24 kN pull.
    check("L33 F_p (kN)", L33, r"Proof load \(F_p = A_tS_p = 69.97\) kN", 69.97, Fp, 2)
    check("L33 F_i (kN)", L33, r"\(F_i = 0.75F_p = 52.48\) kN", 52.48, Fi, 2)
    check("L33 C on the worked slide", L33, r"\(C = 0.188\); external load per bolt",
          0.188, C, 3)
    check("L33 C to four places", L33, r"\(= 0.1884(24) + 52.48 = 57.00\ \text{kN}\)",
          0.1884, C, 4)
    check("L33 F_b (kN)", L33, r"\(= 0.1884(24) + 52.48 = 57.00\ \text{kN}\)",
          57.00, Fb, 2)
    check("L33 (1 - C)P (kN)", L33, r"\(= 19.48 - 52.48 = -33.00\ \text{kN}\)",
          19.48, (1 - C) * P, 2)
    check("L33 F_m (kN)", L33, r"\(= 19.48 - 52.48 = -33.00\ \text{kN}\)",
          -33.00, Fm, 2)
    check("L33 clamp left (kN)", L33, "Still negative: 33.0 kN of clamp", 33.0, -Fm, 1)
    check("L33 joint figure: bolt force (alt text)", L33,
          "The bolt force is 57.0 kilonewtons, and the members still carry 33.0",
          57.0, Fb, 1)
    check("L33 joint figure: member force (alt text)", L33,
          "The bolt force is 57.0 kilonewtons, and the members still carry 33.0",
          33.0, -Fm, 1)
    check("L33 bolt's gain CP (kN)", L33, "the bolt gains 4.52 kN of the 24 kN",
          4.52, C * P, 2)
    check("L33 members give up (1 - C)P (kN)", L33,
          "and the members give up the other 19.48 kN", 19.48, (1 - C) * P, 2)
    second("L33 less than a fifth reaches the bolt", float(C < 0.2), 1.0)
    second("L33 bolt and members together carry P (kN)", (Fb - Fi) + (Fm + Fi), P, 1e-9)

    # Slide 9: separation and proof.
    check("L33 bolt-force figure: slope (alt text)", L33,
          "a shallow line of slope C equals 0.188", 0.188, C, 3)
    check("L33 bolt-force figure: F_b at 24 kN (alt text)", L33,
          'alt="57.0 kilonewtons at P equals 24"', 57.0, Fb, 1)
    check("L33 bolt-force figure: P_0 (alt text)", L33,
          "The faces part at P_0 equals 64.7 kilonewtons", 64.7, P0, 1)
    check("L33 bolt-force figure: proof load (alt text)", L33,
          "The proof load, 69.97 kilonewtons, is reached only after separation",
          69.97, Fp, 2)
    check("L33 F_p in the question (kN)", L33, r"its proof load, \(F_p = 69.97\) kN",
          69.97, Fp, 2)
    check("L33 P_0 (kN)", L33, r"{1 - 0.1884} = 64.7\ \text{kN}", 64.7, P0, 1)
    check("L33 n_0", L33, r"\dfrac{52.48}{19.48} = 2.69", 2.69, n0, 2)
    check("L33 n_L", L33, r"\dfrac{69.97 - 52.48}{4.52} = 3.87", 3.87, nL, 2)
    check("L33 separation load in the answer (kN)", L33, "Separation, at 64.7 kN",
          64.7, P0, 1)
    check("L33 proof reached at F_p / P times the load", L33,
          "2.92 times the 24 kN", 2.92, Fp / P, 2)
    second("L33 separation comes first: P_0 below F_p", float(P0 < Fp), 1.0)
    second("L33 n_0 < n_L, so n_L never applies", float(n0 < nL), 1.0)
    second("L33 n_0 is P_0 over P", n0, P0 / P, 1e-12)

    # Slide 10: aluminum plates (the slider and its answer).
    E_al = 71_000.0
    km_al = k_one_material(E_al, d, l)
    C_al = kb / (kb + km_al)
    second("L33 aluminum about a third as stiff as steel",
           float(abs(E_al / E - 1 / 3) < 0.02), 1.0)
    check("L33 k_m with aluminum (kN/mm)", L33, "it falls to 767 kN/mm",
          767, km_al / 1000, 0)
    check("L33 C with aluminum", L33, r"\(C\) rises to 0.404", 0.404, C_al, 3)
    check("L33 CP with aluminum (kN)", L33, "the bolt picks up 9.69 kN of the 24 kN",
          9.69, C_al * P, 2)
    check("L33 CP with steel, in the aluminum answer (kN)", L33,
          "more than twice the 4.52 kN with steel plates", 4.52, C * P, 2)
    second("L33 aluminum more than doubles the bolt's share", float(C_al * P > 2 * C * P), 1.0)
    second("L33 k_m is proportional to E", km_al / km, E_al / E, 1e-12)
    check("L33 slider k_b (kN/mm)", L33, "var kb = 518.8, Fp = 69.97, P = 24, d = 12, l = 40;",
          518.8, kb / 1000, 1)
    check("L33 slider F_p (kN)", L33, "var kb = 518.8, Fp = 69.97, P = 24, d = 12, l = 40;",
          69.97, Fp, 2)
    check("L33 slider note k_b (kN/mm)", L33, r"Same bolt and grip: \(k_b = 518.8\) kN/mm",
          518.8, kb / 1000, 1)
    check("L33 slider note F_p (kN)", L33, r"\(F_p = 69.97\) kN, \(P = 24\) kN; \(k_m\) from",
          69.97, Fp, 2)
    # Second way: what the slider's script shows at its starting values
    # (E in GPa gives k_m in kN/mm) and at the aluminum modulus.
    def slider(e_gpa, f=0.75):
        kmj = 0.5774 * math.pi * e_gpa * 12 / (2 * math.log(
            5 * (0.5774 * 40 + 0.5 * 12) / (0.5774 * 40 + 2.5 * 12)))
        Cj = 518.8 / (518.8 + kmj)
        Fij = f * 69.97
        return kmj, Cj, Fij + Cj * 24, Fij / (1 - Cj)
    kmj, Cj, Fbj, P0j = slider(207)
    second("L33 slider at 207 GPa shows k_m = 2235", round(kmj), 2235, 0)
    second("L33 slider at 207 GPa shows C = 0.188", round(Cj, 3), 0.188, 1e-12)
    second("L33 slider at 207 GPa shows F_b = 57.0", round(Fbj, 1), 57.0, 1e-12)
    second("L33 slider at 207 GPa shows P_0 = 64.7", round(P0j, 1), 64.7, 1e-12)
    kmj, Cj, Fbj, P0j = slider(71)
    second("L33 slider at 71 GPa shows k_m = 767", round(kmj), 767, 0)
    second("L33 slider at 71 GPa shows C = 0.404", round(Cj, 3), 0.404, 1e-12)

    # Slide 11: a joint that lost its preload.
    Fi_low = 5.0
    P0_low = Fi_low / (1 - C)
    check("L33 lost preload: full-preload line (alt text)", L33,
          "with the full preload, 52.5 kilonewtons: it rises only to 57.0", 52.5, Fi, 1)
    check("L33 lost preload: F_b at 24 kN (alt text)", L33,
          "it rises only to 57.0 kilonewtons at 24", 57.0, Fb, 1)
    check("L33 lost preload: P_0 (alt text)", L33,
          "the faces part at 6.2 kilonewtons", 6.2, P0_low, 1)
    check("L33 lost preload: P_0 (kN)", L33, r"\(P_0 = 5/(1 - 0.1884) = 6.2\) kN",
          6.2, P0_low, 1)
    check("L33 lost preload: share of the swing (percent)", L33,
          "79 percent of the load swing instead of 18.8 percent", 79,
          100 * (P - Fi_low) / P, 0)
    check("L33 full preload: share of the swing (percent)", L33,
          "79 percent of the load swing instead of 18.8 percent", 18.8, 100 * C, 1)
    second("L33 lost preload: the joint is open at the top of the swing",
           float(P0_low < P), 1.0)

    # Slide 12: the head bolt, answered.
    check("L33 head: CP (kN)", L33, r"\(CP = 0.188(11.6) = 2.2\ \text{kN}\)",
          2.2, C * per_bolt, 1)
    check("L33 head: (1 - C)P (kN)", L33, r"\((1 - C)P = 0.812(11.6) = 9.4\ \text{kN}\)",
          9.4, (1 - C) * per_bolt, 1)
    check("L33 head: 1 - C", L33, r"\((1 - C)P = 0.812(11.6) = 9.4\ \text{kN}\)",
          0.812, 1 - 0.188, 3)
    check("L33 head: title, bolt gain (kN)", L33, "it gains about 2.2 kN per firing",
          2.2, C * per_bolt, 1)
    check("L33 head: title, clamp lost (kN)", L33, "the gasket loses 9.4 kN of clamp",
          9.4, (1 - C) * per_bolt, 1)

    # Slide 16: NBS BSS 143, Section 10.2, gives each value in kip and kN.
    for row, kip, kn in (
            ("Dead load alone, as built", 18.9, 84),
            ("Estimated mean ultimate capacity", 18.2, 81),
            ("Dead load plus the upper-bound live load at the collapse", 21.4, 95),
            ("Design load under the building code: dead plus code live load", 40.7, 181)):
        check(f"L33 Hyatt 8UE: {row} (kN from {kip} kip)", L33,
              f'{row}</td><td class="num">{kn}</td>', kn, kip * KIP, 0)
    second("L33 Hyatt 8UE: dead plus 2.5 kip live is 21.4 kip", 18.9 + 2.5, 21.4, 1e-9)
    second("L33 Hyatt 8UE: capacity below the dead load", float(18.2 < 18.9), 1.0)


def l34(check, second):
    # Slide 3: embedment.
    defl = Fi / (kb / 1000) + Fi / (km / 1000)                   # mm
    keq = kb * km / (kb + km) / 1000                             # kN/mm
    dFi = keq * 0.010
    check("L34 k_b in the question (kN/mm)", L34,
          r"Lecture 33 presentation: \(k_b = 518.8\) kN/mm", 518.8, kb / 1000, 1)
    check("L34 k_m in the question (kN/mm)", L34, r"\(k_m = 2235\) kN/mm, preload", 2235,
          km / 1000, 0)
    check("L34 F_i in the question (kN)", L34, r"preload \(F_i = 52.48\) kN. Its contact",
          52.48, Fi, 2)
    check("L34 deflection that holds the preload (mm)", L34,
          r"\dfrac{52.48}{2235} = 0.125\ \text{mm}", 0.125, defl, 3)
    check("L34 series stiffness (kN/mm)", L34, r"\,\delta = 421(0.010) = 4.2\ \text{kN}",
          421, keq, 0)
    check("L34 preload lost (kN)", L34, r"\,\delta = 421(0.010) = 4.2\ \text{kN}",
          4.2, dFi, 1)
    check("L34 preload lost in the answer (kN)", L34, "4.2 kN of 52.5 kN, 8 percent",
          4.2, dFi, 1)
    check("L34 preload in the answer (kN)", L34, "4.2 kN of 52.5 kN, 8 percent",
          52.5, Fi, 1)
    check("L34 preload lost (percent)", L34, "4.2 kN of 52.5 kN, 8 percent",
          8, 100 * dFi / Fi, 0)
    second("L34 settling share = settling over the preload's deflection",
           dFi / Fi, 0.010 / defl, 1e-12)
    second("L34 10 um is a hundredth of a millimeter (mm)", 10e-3, 0.010, 1e-15)

    # Slide 4: the cycling load.
    check("L34 cycle figure: bolt force range, low (alt text)", L34,
          "The bolt force swings only from 52.5 to 57.0 kilonewtons", 52.5, Fi, 1)
    check("L34 cycle figure: bolt force range, high (alt text)", L34,
          "The bolt force swings only from 52.5 to 57.0 kilonewtons", 57.0, Fb, 1)
    check("L34 cycle figure: CP (alt text)", L34, "the bolt force is CP, 4.52 kilonewtons",
          4.52, C * P, 2)
    check("L34 C on the cycling slide", L34, r"joint constant \(C = 0.188\), preload",
          0.188, C, 3)
    check("L34 F_i on the cycling slide (kN)", L34, r"preload \(F_i = 52.48\) kN, and an",
          52.48, Fi, 2)

    # Slides 6 and 7: Goodman with the preload.
    check("L34 sigma_i (MPa)", L34, r"\(\sigma_i = F_i/A_t = 52\,480/84.3 = 622.5\) MPa",
          622.5, sig_i, 1)
    check("L34 sigma_i is 0.75 S_p (MPa)", L34, r"= 622.5\) MPa, which is \(0.75S_p\)",
          622.5, 0.75 * Sp, 1)
    check("L34 sigma_i figure (alt text)", L34,
          "puts the bolt at 622.5 megapascals midrange", 622.5, sig_i, 1)
    check("L34 load line figure (alt text)", L34,
          "the load line from the preload stress, 622.5 megapascals", 622.5, sig_i, 1)
    check("L34 sigma_i in the question (MPa)", L34, r"\(\sigma_i = 622.5\) MPa, \(S_e = 162\)",
          622.5, sig_i, 1)
    check("L34 sigma_a (MPa)", L34, r"{2(84.3)} = 26.8\ \text{MPa}", 26.8, sig_a, 1)
    check("L34 sigma_m (MPa)", L34, r"\(\sigma_m = 622.5 + 26.8 = 649.3\ \text{MPa}\)",
          649.3, sig_m, 1)
    check("L34 S_a (MPa)", L34, r"{1040 + 162} = 56.3\ \text{MPa}", 56.3, Sa, 1)
    check("L34 n_f", L34, r"\(n_f = \dfrac{56.3}{26.8} = 2.10\)", 2.10, nf, 2)
    check("L34 stress point figure (alt text)", L34,
          "at an alternating stress of 26.8 megapascals", 26.8, sig_a, 1)
    check("L34 S_a figure (alt text)", L34,
          "S_a equals 56.3 megapascals, so n_f equals 2.10", 56.3, Sa, 1)
    check("L34 n_f figure (alt text)", L34,
          "S_a equals 56.3 megapascals, so n_f equals 2.10", 2.10, nf, 2)
    check("L34 n_f in the answer", L34, r"Yes, with \(n_f = 2.10\)", 2.10, nf, 2)
    second("L34 S_a by bisection on the Goodman line (MPa)",
           goodman_bisect(Se, Sut, sig_i), Sa, 1e-9)
    second("L34 n_f equals the textbook's form along the load line",
           Se * (Sut - sig_i) / (Sut * sig_a + Se * (sig_m - sig_i)), nf, 1e-12)
    second("L34 load line climbs at 45 degrees", (sig_m - sig_i) / sig_a, 1.0, 1e-12)
    # Without preload: the bolt carries all of P, from the origin.
    s0 = P * 1000 / (2 * At)
    nf0 = 1 / (s0 / Se + s0 / Sut)
    check("L34 no preload: sigma_a = sigma_m (MPa)", L34,
          r"\(\sigma_a = \sigma_m = 142.3\) MPa", 142.3, s0, 1)
    check("L34 no preload: times the amplitude", L34, "142.3\\) MPa, 5.3 times the amplitude",
          5.3, s0 / sig_a, 1)
    check("L34 no preload: n_f", L34, r"from the origin \(n_f = 0.98\), below 1",
          0.98, nf0, 2)
    second("L34 no preload: ratio of amplitudes is 1/C", s0 / sig_a, 1 / C, 1e-12)
    second("L34 no preload: n_f by bisection on a load line from the origin",
           goodman_bisect(Se, Sut, 0.0) / s0, nf0, 1e-9)

    # Slide 8: the failure shares (from the text) add to the whole.
    second("L34 failure shares add to 100 percent", 15 + 20 + 65, 100, 0)

    # Slide 9: a soft gasket (C assumed).
    Cg = 0.67
    sig_ag = Cg * P * 1000 / (2 * At)
    nfg = Sa / sig_ag
    check("L34 gasket figure: steel C (alt text)", L34,
          "Steel on steel: C equals 0.188, alternating stress 26.8", 0.188, C, 3)
    check("L34 gasket figure: steel sigma_a (alt text)", L34,
          "alternating stress 26.8 megapascals, fatigue factor 2.10", 26.8, sig_a, 1)
    check("L34 gasket figure: steel n_f (alt text)", L34,
          "alternating stress 26.8 megapascals, fatigue factor 2.10", 2.10, nf, 2)
    check("L34 gasket figure: gasket sigma_a (alt text)", L34,
          "alternating stress 95.4 megapascals, fatigue factor 0.59", 95.4, sig_ag, 1)
    check("L34 gasket figure: gasket n_f (alt text)", L34,
          "alternating stress 95.4 megapascals, fatigue factor 0.59", 0.59, nfg, 2)
    check("L34 gasket: S_a unchanged (MPa)", L34, r"so \(S_a = 56.3\) MPa still", 56.3, Sa, 1)
    check("L34 gasket: sigma_a (MPa)", L34, r"but \(\sigma_a = 95.4\) MPa and \(n_f = 0.59\)",
          95.4, sig_ag, 1)
    check("L34 gasket: n_f", L34, r"but \(\sigma_a = 95.4\) MPa and \(n_f = 0.59\)",
          0.59, nfg, 2)
    check("L34 gasket: P_0 (kN)", L34, r"(\(P_0 = 159\) kN)", 159, Fi / (1 - Cg), 0)
    km_g = kb * (1 - Cg) / Cg
    second("L34 gasket: k_m about half of k_b", float(0.4 < km_g / kb < 0.6), 1.0)
    second("L34 gasket: the joint stays closed", float(Fi / (1 - Cg) > P), 1.0)

    # Slide 10: the slider and its answer.
    check("L34 slider C to four places", L34, 'step="0.0001" value="0.1884"', 0.1884, C, 4)
    check("L34 slider C shown", L34, '<output id="l34-C-out">0.188</output>', 0.188, C, 3)
    check("L34 slider F_p (kN)", L34, "var At = 84.3, Fp = 69.97, P = 24, Se = 162, Sut = 1040;",
          69.97, Fp, 2)
    check("L34 slider note F_p (kN)", L34, r"The M12 joint: \(A_t = 84.3\) mm², \(F_p = 69.97\) kN",
          69.97, Fp, 2)
    si90 = 0.90 * Sp
    nf90 = goodman_Sa(Se, Sut, si90) / sig_a
    check("L34 n_f at 0.75 F_p, in the answer", L34, "Down, from 2.10 to 1.47", 2.10, nf, 2)
    check("L34 n_f at 0.90 F_p", L34, "Down, from 2.10 to 1.47", 1.47, nf90, 2)
    f_sep = P * (1 - C) / Fp
    check("L34 preload below which 24 kN opens the joint (fraction of F_p)", L34,
          r"Below about \(0.28F_p\) the faces part", 0.28, f_sep, 2)

    def slider(Cv, f):
        Fij = f * 69.97
        si = Fij * 1000 / 84.3
        sa = Cv * 24 * 1000 / (2 * 84.3)
        return si, sa, goodman_Sa(162, 1040, si) / sa, Fij / (1 - Cv)
    si_, sa_, nf_, P0_ = slider(0.1884, 0.75)
    second("L34 slider at the start shows sigma_i = 622.5", round(si_, 1), 622.5, 1e-9)
    second("L34 slider at the start shows sigma_a = 26.8", round(sa_, 1), 26.8, 1e-9)
    second("L34 slider at the start shows n_f = 2.10", round(nf_, 2), 2.10, 1e-9)
    second("L34 slider at the start shows P_0 = 64.7", round(P0_, 1), 64.7, 1e-9)
    second("L34 slider at 0.90 shows n_f = 1.47", round(slider(0.1884, 0.90)[2], 2), 1.47, 1e-9)
    second("L34 slider at 0.25: faces apart", float(slider(0.1884, 0.25)[3] < 24), 1.0)
    second("L34 slider at 0.30: faces together", float(slider(0.1884, 0.30)[3] > 24), 1.0)

    # Slide 11: the brake rotor. Six bolts on a circle and a pad force off
    # the bolt circle's centre: whatever the caliper's angle, the bolt
    # nearest it carries the largest force.
    rb, rpad, Fpad = 22.0, 70.0, 1.0
    bolts = [(rb * math.cos(math.radians(60 * j)), rb * math.sin(math.radians(60 * j)))
             for j in range(6)]
    for th in (0.0, 10.0, 20.0, 29.0):
        t = math.radians(th)
        at = (rpad * math.cos(t), rpad * math.sin(t))
        V = (-Fpad * math.sin(t), Fpad * math.cos(t))          # tangential
        on_bolts, _, _, _ = group_forces(bolts, at, V)
        mags = [math.hypot(*f) for f in on_bolts]
        worst = max(range(6), key=lambda j: mags[j])
        nearest = min(range(6), key=lambda j: abs(((60 * j - th) + 180) % 360 - 180))
        second(f"L34 rotor: caliper at {th:.0f} deg, worst bolt is the nearest",
               worst, nearest, 0)

    # Slides 12 and 13: the bracket.
    V_, e_, s_ = 6.0, 250.0, 75.0
    Fp1 = V_ / 3
    M = V_ * e_ / 1000                                           # kN m
    Fs = M * (s_ / 1000) / (2 * (s_ / 1000) ** 2)
    Fr = math.hypot(Fp1, Fs)
    check("L34 primary shear (kN)", L34, r"\(F' = \dfrac{V}{N} = \dfrac{6}{3} = 2\ \text{kN}\)",
          2, Fp1, 0)
    check("L34 couple (kN m)", L34, r"\(M = Ve = 6(0.25) = 1.5\) kN·m", 1.5, M, 1)
    check("L34 secondary shear (kN)", L34, r"{2(0.075)^2} = 10\ \text{kN}", 10, Fs, 0)
    check("L34 resultant (kN)", L34, r"\(\sqrt{10^2 + 2^2} = 10.2\) kN each", 10.2, Fr, 1)
    check("L34 resultant over the direct share", L34, "10.2\\) kN each, five times the direct share",
          5, Fr / Fp1, 0)
    check("L34 shank area (mm^2)", L34, r"of area \(A_d = 113.1\) mm²", 113.1, Ad, 1)
    check("L34 shear stress (MPa)", L34, r"\(\tau = 10\,200/113.1 = 90\) MPa", 90,
          Fr * 1000 / Ad, 0)
    check("L34 bracket figure: primary (alt text)", L34,
          "Primary shear: 2 kilonewtons down on each bolt", 2, Fp1, 0)
    check("L34 bracket figure: secondary (alt text)", L34,
          "Secondary shear: 10 kilonewtons, to the right on the top bolt", 10, Fs, 0)
    check("L34 bracket figure: resultants (alt text)", L34,
          "Resultants: 10.2 kilonewtons on the top and bottom bolts", 10.2, Fr, 1)
    check("L34 bracket figure, spacing slide: resultants (alt text)", L34,
          "75 millimeters apart: 10.2 kilonewtons on the top and bottom bolts", 10.2, Fr, 1)
    # Second way: vector sums and equilibrium of the bracket.
    bolts3 = [(0.0, s_), (0.0, 0.0), (0.0, -s_)]
    on_bolts, on_plate, rel, Mz = group_forces(bolts3, (e_, 0.0), (0.0, -V_))
    second("L34 bracket: top bolt force by vector sum (kN)", math.hypot(*on_bolts[0]), Fr, 1e-9)
    second("L34 bracket: bottom bolt force by vector sum (kN)", math.hypot(*on_bolts[2]), Fr, 1e-9)
    second("L34 bracket: middle bolt carries the primary shear only (kN)",
           math.hypot(*on_bolts[1]), Fp1, 1e-9)
    second("L34 bracket: secondary on the top bolt points right", float(on_bolts[0][0] > 0), 1.0)
    second("L34 bracket: secondary on the bottom bolt points left", float(on_bolts[2][0] < 0), 1.0)
    second("L34 bracket: primary points down", float(on_bolts[1][1] < 0), 1.0)
    second("L34 bracket: bolts balance the load, x (kN)", sum(f[0] for f in on_plate), 0.0, 1e-9)
    second("L34 bracket: bolts balance the load, y (kN)", sum(f[1] for f in on_plate), V_, 1e-9)
    second("L34 bracket: bolts balance the couple (kN mm)",
           sum(x * f[1] - y * f[0] for (x, y), f in zip(rel, on_plate)), -Mz, 1e-9)
    # The doubled spacing.
    s2 = 150.0
    Fs2 = M * (s2 / 1000) / (2 * (s2 / 1000) ** 2)
    Fr2 = math.hypot(Fp1, Fs2)
    check("L34 spread: secondary shear (kN)", L34, r"{2(0.150)^2} = 5\ \text{kN}", 5, Fs2, 0)
    check("L34 spread: resultant (kN)", L34, r"\(\sqrt{5^2 + 2^2} = 5.4\ \text{kN}\)", 5.4, Fr2, 1)
    check("L34 spread figure: secondary (alt text)", L34,
          "secondary shear 5 kilonewtons, and 5.4 kilonewtons", 5, Fs2, 0)
    check("L34 spread figure: resultant (alt text)", L34,
          "secondary shear 5 kilonewtons, and 5.4 kilonewtons", 5.4, Fr2, 1)
    second("L34 spread: sum of r^2 grows four times", (2 * s2 ** 2) / (2 * s_ ** 2), 4.0, 1e-12)
    second("L34 spread: worst bolt nearly halved", float(0.45 < Fr2 / Fr < 0.6), 1.0)
    on2, _, _, _ = group_forces([(0.0, s2), (0.0, 0.0), (0.0, -s2)], (e_, 0.0), (0.0, -V_))
    second("L34 spread: top bolt force by vector sum (kN)", math.hypot(*on2[0]), Fr2, 1e-9)

    # Slides 14 and 15: values quoted from the Rogers Commission report.
    second("L34 Challenger: 0.6 s is 600 ms", 0.6 * 1000, 600, 1e-9)


def citations(check, second):
    """Every 'Section x-y, p. n' link in both decks names the section's first
    page and the link that course/shigley-links.md gives it."""
    pat = re.compile(r'<a href="([^"]+)">(?:Shigley )?Section (\d+-\d+), p\. (\d+)</a>')
    for page in (L33, L34):
        found = pat.findall(page_text(page))
        second(f"{page}: cites at least one section", float(len(found) > 0), 1.0)
        for url, sec, pg in found:
            first, link = SECTIONS[sec]
            second(f"{page}: Section {sec} page", int(pg), first, 0)
            second(f"{page}: Section {sec} link", float(url == link), 1.0)


def figures(second):
    """The figure script computes the numbers it draws from the same inputs."""
    path = WEEK / "figures" / "make_deck_figures_w12.py"
    was = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("make_deck_figures_w12", path)
        fig = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fig)
    finally:
        sys.dont_write_bytecode = was
    second("Deck figures: k_b (kN/mm)", fig.kb, kb / 1000, 1e-9)
    second("Deck figures: k_m (kN/mm)", fig.km, km / 1000, 1e-9)
    second("Deck figures: C", fig.C, C, 1e-12)
    second("Deck figures: F_i (kN)", fig.Fi, Fi, 1e-12)
    second("Deck figures: F_b (kN)", fig.Fb, Fb, 1e-12)
    second("Deck figures: |F_m| (kN)", fig.Fm_abs, -Fm, 1e-12)
    second("Deck figures: P_0 (kN)", fig.P0, P0, 1e-12)
    second("Deck figures: proof load (kN)", fig.Fp, Fp, 1e-12)
    second("Deck figures: sigma_i (MPa)", fig.sig_i, sig_i, 1e-9)
    second("Deck figures: sigma_a (MPa)", fig.sig_a, sig_a, 1e-9)
    second("Deck figures: S_a (MPa)", fig.Sa, Sa, 1e-9)
    second("Deck figures: n_f", fig.nf, nf, 1e-12)
    second("Deck figures: gasket n_f", fig.nf_g, Sa / (0.67 * P * 1000 / (2 * At)), 1e-12)
    second("Deck figures: lost-preload P_0 (kN)", fig.P0_low, 5.0 / (1 - C), 1e-12)
    for s_mm, Fs_expect, Fr_expect in ((75.0, 10.0, math.hypot(2, 10)),
                                       (150.0, 5.0, math.hypot(2, 5))):
        Fp1, Fs, Fr = fig.bracket_forces(s_mm)
        second(f"Deck figures: bracket primary at {s_mm:.0f} mm (kN)", Fp1, 2.0, 1e-12)
        second(f"Deck figures: bracket secondary at {s_mm:.0f} mm (kN)", Fs, Fs_expect, 1e-12)
        second(f"Deck figures: bracket resultant at {s_mm:.0f} mm (kN)", Fr, Fr_expect, 1e-12)


def run(check, second):
    l33(check, second)
    l34(check, second)
    citations(check, second)
    figures(second)
