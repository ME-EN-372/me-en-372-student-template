"""Checks for the Week 8 interactive pieces (slides/week08-pieces.js).

check_week08.py calls run() with its own check() and second() helpers, so
these rows land in its report. Covered:

1. The placing piece's fixed numbers against the L22 page's Example 1, the
   slide that states them, and the feedback text in week08-pieces.js.
2. Every problem number, 0 to 9999, of the seeded "your own leaf" piece:
   sensible (always in tension, elastic on the first cycle), n_f found a
   second way (where the load line meets the Goodman line), n_y against
   sigma_max, exactly one right answer, its two-decimal rounding accepted,
   and every wrong answer a hint names more than 3 percent from the right
   one and reaching its own hint through deck.js's classify rule.
3. Node's numbers against Python's, for every problem and every point the
   placing piece can take.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import week08_pieces_ref as ref

WEEK = Path(__file__).resolve().parents[1]
DECK = "slides/l22-goodman-pre-class.html"
PIECES = "slides/week08-pieces.js"
PAGE = "l22-goodman.md"


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def same(x, y):
    if x == "inf":
        x = ref.INF
    if y == "inf":
        y = ref.INF
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)):
        return len(x) == len(y) and all(same(u, v) for u, v in zip(x, y))
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        return x == y or rel(x, y) < 1e-12
    return x == y


def run(check, second):
    L = ref.LEAF
    Se, Sut, Sy = L["Se"], L["Sut"], L["Sy"]
    sm, sa = (L["smax"] + L["smin"]) / 2, (L["smax"] - L["smin"]) / 2
    m = ref.margins(sm, sa)
    b = ref.bump_choices()

    # ------------------------------------------ 1. the placing piece's fixed numbers
    check("Place piece: S_e as the page states it (MPa)", PAGE, "give $S_e = 330$ MPa", 330, Se, 0)
    check("Place piece: S_ut as the page states it (MPa)", PAGE, "$S_{ut} = 1400$ MPa and $S_y = 1250$ MPa", 1400, Sut, 0)
    check("Place piece: S_y as the page states it (MPa)", PAGE, "$S_{ut} = 1400$ MPa and $S_y = 1250$ MPa", 1250, Sy, 0)
    check("Place piece: sigma_max as the page states it", PAGE, r"$\sigma_{\max} = 420 + 120 = 540\ \text{MPa}$", 540, L["smax"], 0)
    check("Place piece: sigma_min as the page states it", PAGE, r"$\sigma_{\min} = 420 - 120 = 300\ \text{MPa}$", 300, L["smin"], 0)
    check("Place slide: sigma_max (MPa)", DECK, r"\(\sigma_{\max} = 540\)", 540, L["smax"], 0)
    check("Place slide: sigma_min (MPa)", DECK, r"and \(\sigma_{\min} = 300\ \text{MPa}\)", 300, L["smin"], 0)
    check("Place slide: S_e (MPa)", DECK, r"Spring steel: \(S_e = 330\)", 330, Se, 0)
    check("Place slide: S_ut (MPa)", DECK, r"Spring steel: \(S_e = 330\), \(S_{ut} = 1400\)", 1400, Sut, 0)
    check("Place slide: S_y (MPa)", DECK, r"\(S_{ut} = 1400\), \(S_y = 1250\ \text{MPa}\).</p></div>", 1250, Sy, 0)
    check("Own-leaf slide: S_e (MPa)", DECK, r"The same spring steel, \(S_e = 330\)", 330, Se, 0)
    check("Own-leaf slide: S_ut and S_y (MPa)", DECK, r"\(S_{ut} = 1400\), \(S_y = 1250\ \text{MPa}\). Your problem", 1400, Sut, 0)
    check("Place answer: sigma_m (MPa)", DECK, r"At \(\sigma_m = 420\) and", 420, sm, 0)
    check("Place answer: sigma_a (MPa)", DECK, r"\(\sigma_a = 120\ \text{MPa}\), inside the line", 120, sa, 0)
    check("Place answer: amplitude at the parked mean (MPa)", DECK, r"= 231\ \text{MPa}\), 1.93 times the bumps", 231, m["allow"], 0)
    check("Place answer: bumps can grow (times)", DECK, r"= 231\ \text{MPa}\), 1.93 times the bumps", 1.93, m["grow"], 2)
    check("Place answer: overload n_f", DECK, r"along the line through the origin, to \(n_f = 1.51\)", 1.51, m["nf"], 2)
    check("Page Example 1: n_f", PAGE, "so $n_f = 1.51$.", 1.51, m["nf"], 2)
    check("Page Example 1: amplitude at the parked mean (MPa)", PAGE, r"\right) = 231\ \text{MPa}$", 231, m["allow"], 0)
    check("Page Example 1: bumps can grow (times)", PAGE, "$231/120 = 1.93$ times", 1.93, m["grow"], 2)
    check("Page Example 1: n_y", PAGE, r"{120 + 420} = 2.31$", 2.31, m["ny"], 2)
    check("Place feedback: sigma_m (MPa)", PIECES, "Right: σ_m = 420 MPa and σ_a = 120 MPa", 420, sm, 0)
    check("Place feedback: sigma_a (MPa)", PIECES, "Right: σ_m = 420 MPa and σ_a = 120 MPa", 120, sa, 0)
    check("Bump feedback: amplitude at the parked mean (MPa)", PIECES, "330(1 − 420/1400) = 231 MPa, 1.93 times", 231, b["right"], 0)
    check("Bump feedback: bumps can grow (times)", PIECES, "330(1 − 420/1400) = 231 MPa, 1.93 times", 1.93, b["right"] / sa, 2)
    check("Bump feedback: the parked bend's cost (percent)", PIECES, "the parked bend costs 30 percent of the amplitude",
          30, 100 * (1 - b["right"] / Se), 0)
    check("Bump feedback: load-line amplitude (MPa)", PIECES, "181 MPa is on the load line through the origin", 181, b["load"], 0)
    check("Bump feedback: overload n_f", PIECES, "grows the mean too (n_f = 1.51)", 1.51, m["nf"], 2)
    second("Place piece: the fixed-mean point lies on the Goodman line", b["right"] / Se + sm / Sut, 1.0, 1e-12)
    second("Place piece: the load-line point lies on the Goodman line", b["load"] / Se + m["nf"] * sm / Sut, 1.0, 1e-12)
    second("Place piece: the load line passes through the leaf's point", b["load"] / (m["nf"] * sm), sa / sm, 1e-12)
    second("Place piece: the leaf is elastic on the first cycle (n_y > 1)", float(m["ny"] > 1), 1.0)
    targets = ref.place_targets()
    tol_m, tol_a = ref.PLACE_TOL["sm"], ref.PLACE_TOL["sa"]
    overlap = sum(1 for i, t1 in enumerate(targets) for t2 in targets[i + 1:]
                  if abs(t1[1] - t2[1]) <= 2 * tol_m and abs(t1[2] - t2[2]) <= 2 * tol_a)
    second("Place piece: target windows that overlap (each slip has its own hint)", overlap, 0)
    grid = [(x, y) for x in range(0, 1501, 10) for y in range(0, 451, 10)]
    right = [(x, y) for x, y in grid if ref.place_verdict(x, y) == "right"]
    second("Place piece: every point judged right lies within the window around (420, 120)",
           float(all(abs(x - sm) <= tol_m and abs(y - sa) <= tol_a for x, y in right) and (420, 120) in right), 1.0)
    second("Place piece: each named slip is reachable on the 10 MPa grid",
           float(all(ref.place_verdict(t[1], t[2]) == t[0] for t in targets)), 1.0)

    # ------------------------------------------ 2. every problem of the seeded piece
    bad, most = 0, 0
    for p in range(10000):
        o = ref.own(p)
        most = max(most, o["tries"])
        s_m, s_a, nf, ny = o["sm"], o["sa"], o["nf"], o["ny"]
        x_star = Se / (s_a / s_m + Se / Sut)              # where the load line meets the Goodman line
        mk_nf, mk_ny = o["mistakesNf"], o["mistakesNy"]
        ok = (200 <= s_m <= 800 and 40 <= s_a <= 260 and o["smin"] >= 20 and o["smax"] < Sy
              and o["smax"] + o["smin"] == 2 * s_m and o["smax"] - o["smin"] == 2 * s_a
              and abs(nf * s_a / Se + nf * s_m / Sut - 1) < 1e-12
              and abs(nf - x_star / s_m) < 1e-12 * nf
              and abs(ny * o["smax"] - Sy) < 1e-9
              and 0.6 <= nf <= 3.5 and abs(nf - 1) >= 0.05
              and ref.classify(nf, nf, mk_nf) == "ok" and ref.classify(ny, ny, mk_ny) == "ok"
              and ref.classify(round(nf, 2), nf, mk_nf) == "ok" and ref.classify(round(ny, 2), ny, mk_ny) == "ok"
              and all(rel(v, nf) > 0.03 for v in mk_nf.values()) and all(rel(v, ny) > 0.03 for v in mk_ny.values())
              and all(ref.classify(v, nf, mk_nf) == k for k, v in mk_nf.items())
              and all(ref.classify(v, ny, mk_ny) == k for k, v in mk_ny.items()))
        bad += not ok
    second("Own-leaf piece: problems 0 to 9999 failing a check", bad, 0)
    second("Own-leaf piece: most redraws any problem needed is under 200", float(most < 200), 1.0)

    # ------------------------------------------ 3. JavaScript against Python
    node = shutil.which("node")
    if node is None:
        second("Week 8 pieces: node not found, so JavaScript was not compared", 1, 0)
        return
    js = json.loads(subprocess.run([node, str(WEEK / "checks" / "dump_pieces.js")], capture_output=True,
                                   text=True, check=True).stdout)
    diff_own = sum(not same(js["own"][p], ref.own(p)) for p in range(10000))
    diff_place = sum(not (js["place"][f"{x},{y}"]["verdict"] == ref.place_verdict(x, y)
                          and same(js["place"][f"{x},{y}"]["margins"], ref.margins(x, y))) for x, y in grid)
    second("Own-leaf piece: problems where JavaScript and Python differ", diff_own, 0)
    second("Place piece: grid points where JavaScript and Python differ", diff_place, 0)
    second("Place piece: bump choices where JavaScript and Python differ", float(not same(js["bump"], b)), 0)
