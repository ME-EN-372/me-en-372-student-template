/* Week 4 interactive piece for the L9 presentation.

   The top half is pure arithmetic with no page access: the seeded shaft.
   checks/check_week04_pieces.py runs it under Node (checks/dump_pieces.js)
   for every problem number, 0 to 9999, and compares each value with
   week04_pieces_ref.py. The bottom half draws the piece and wires it to
   ../../../assets/deck/deck.js, which saves its state in the browser.

   Units: N, mm, N mm and MPa; the torque is given in N m. A pump impeller
   overhangs its bearing; at the bearing V = F_r and M = F_r times the
   overhang, with the torque T and the axial force F_a (positive in tension).
   The stresses are the L9 deck's: at the top and bottom fibers
   sigma_x = F_a/A +/- 32M/(pi d^3) and tau_xy = 16T/(pi d^3); at the side, on
   the neutral axis, sigma_x = F_a/A and tau_xy = 16T/(pi d^3) + 4V/(3A)
   (Shigley Sections 3-9 to 3-12, Table 3-1). With sigma_y = 0,
   tau_max = R = sqrt((sigma_x/2)^2 + tau_xy^2) (Section 3-7), and the point
   with the largest tau_max governs. */
(function (global) {
"use strict";

/* ================================================================ arithmetic */
var PI = Math.PI;

function mulberry32(a) {
  a = a >>> 0;
  return function () {
    a = (a + 0x6D2B79F5) >>> 0;
    var t = a;
    t = Math.imul(t ^ (t >>> 15), 1 | t) >>> 0;
    t = ((t + (Math.imul(t ^ (t >>> 7), 61 | t) >>> 0)) >>> 0) ^ t;
    return (t ^ (t >>> 14)) >>> 0;
  };
}
var SALT = { shaft: 0x4C9A1 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
// True when x and y differ by at least pct percent of the larger.
function apart(x, y, pct) { return 100 * Math.abs(x - y) >= pct * Math.max(Math.abs(x), Math.abs(y)); }

var DIAMETERS = [12, 15, 16, 18, 20, 22, 25, 28, 30, 32, 35, 40];          // mm
var OVERHANG10 = [6, 6, 7, 8, 9, 10, 12, 15, 20, 25, 30, 40];              // overhang over d, in tenths
var NICE_F = [100, 120, 150, 180, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 900, 1000, 1200, 1500,
              1800, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 6000, 7000, 8000, 9000, 10000, 12000, 15000,
              18000, 20000, 25000, 30000];                                   // N
var NICE_T = [2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100, 120, 150,
              180, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 900, 1000];  // N m
var BEND = [15, 150];        // bending stress 32M/(pi d^3), MPa
var TORSION10 = [4, 50];     // torsional shear over bending stress, tenths
var AXIAL100 = [8, 70];      // axial stress over bending stress, hundredths
var AXIAL_MIN = 3;           // smallest axial stress, MPa
var GOVERNS = [20, 150];     // the governing tau_max, MPa
var MARGIN = 105;            // the governing tau_max is at least 5 percent above the others
var SEP = 3;                 // percent between the right answer and every named mistake
var TRIES = 200;
var POINTS = ["top", "bottom", "side"];
var ENTRIES = ["sx", "txy", "tmax"];

/* Mohr's circle for sigma_x, sigma_y = 0 and tau_xy, ranked with the free surface's zero. */
function element(sx, tau) {
  var C = sx / 2;
  var R = Math.sqrt(C * C + tau * tau);
  return { sx: sx, txy: tau, C: C, R: R, s1: C + R, s3: C - R, tmax: R };
}
/* The four stress terms at the bearing section, MPa. T in N m. */
function stresses(d, s, F, T, Fa) {
  var A = PI * d * d / 4;
  return { A: A, M: F * s, ax: Fa / A, bend: 32 * (F * s) / (PI * d * d * d),
           tor: 16 * T * 1000 / (PI * d * d * d), tv: 4 * F / (3 * A) };
}
/* The element at the top, the bottom and the side; down: F_r pushes down, so the top is in bending tension. */
function points(q, down) {
  var kt = down ? 1 : -1;
  return { top: element(q.ax + kt * q.bend, q.tor),
           bottom: element(q.ax - kt * q.bend, q.tor),
           side: element(q.ax, q.tor + q.tv) };
}
/* Each entry's mistakes at one point, in the order they are tried: [kind, value, core].
   k = +1 or -1, the sign of the bending stress at an outer fiber; 0 on the neutral axis. */
function candidates(q, E, k) {
  var a = q.ax, b = q.bend, t = q.tor, v = q.tv, out = {};
  if (k !== 0) {
    out.sx = [["noAxial", k * b, true], ["axialFlip", -a + k * b, true], ["otherSide", a - k * b, true],
              ["bendR", a + 8 * k * b, true], ["bendC", a + 2 * k * b, false],
              ["bendHalf", a + k * b / 2, false], ["areaR", 4 * a + k * b, false],
              ["areaD", a / 4 + k * b, false], ["bendUnits", a + k * b / 1000, false],
              ["pa", (a + k * b) * 1000000, false]];
    out.txy = [["addV", t + v, true], ["torR", 8 * t, true], ["torC", 2 * t, false], ["pa", t * 1000000, false]];
  } else {
    out.sx = [["noAxial", 0, true], ["areaR", 4 * a, false], ["areaD", a / 4, false],
              ["bendTen", a + b, false], ["bendCom", a - b, false], ["pa", a * 1000000, false]];
    out.txy = [["noV", t, true], ["torR", 8 * t + v, true], ["onlyV", v, false], ["subV", Math.abs(t - v), false],
               ["torC", 2 * t + v, false], ["rectV", t + 9 * v / 8, false], ["avgV", t + 3 * v / 4, false],
               ["vAreaR", t + 4 * v, false], ["vAreaD", t + v / 4, false], ["pa", (t + v) * 1000000, false]];
  }
  var C = E.C, R = E.R;
  out.tmax = [["tauOnly", Math.abs(E.txy), false], ["s1", C + R, false], ["s3", R - C, false],
              ["noHalf", Math.sqrt(E.sx * E.sx + E.txy * E.txy), false],
              ["halfS1", (C + R) / 2, false], ["halfS3", (R - C) / 2, false], ["pa", R * 1000000, false]];
  return out;
}
/* Keep the mistakes clear of the right answer, of the sign and factor-of-1000 slips Deck.classify
   catches itself, and of each other. null when a core mistake is not clear. */
function nameMistakes(right, cands) {
  var taken = [right, -right, right * 1000, right / 1000], kept = {};
  for (var i = 0; i < cands.length; i++) {
    var c = cands[i], ok = true;
    for (var j = 0; j < taken.length; j++) if (!apart(c[1], taken[j], SEP)) { ok = false; break; }
    if (ok) { kept[c[0]] = c[1]; taken.push(c[1]); }
    else if (c[2]) return null;
  }
  return kept;
}
/* Piece: your own impeller shaft. Redrawn until the governing point's
   tau_max is 20 to 150 MPa and 5 percent clear of the other two, and every
   wrong answer a core hint names is 3 percent clear of the right one, of the
   other named ones, and of the sign and factor-of-1000 slips. */
function shaft(p) {
  var r = stream(p, "shaft");
  for (var tries = 1; tries < TRIES; tries++) {
    var d = pick(r, DIAMETERS);
    var k10 = pick(r, OVERHANG10);
    var s = Math.max(10, 5 * Math.floor((k10 * d + 49) / 50));
    var lo = BEND[0] * PI * d * d * d / (32 * s);
    var hi = BEND[1] * PI * d * d * d / (32 * s);
    var fs = NICE_F.filter(function (f) { return lo <= f && f <= hi; });
    if (!fs.length) continue;
    var F = pick(r, fs);
    lo = TORSION10[0] * 2 * F * s / 10000;
    hi = TORSION10[1] * 2 * F * s / 10000;
    var ts = NICE_T.filter(function (x) { return lo <= x && x <= hi; });
    if (!ts.length) continue;
    var T = pick(r, ts);
    lo = AXIAL100[0] * 8 * F * s / (100 * d);
    hi = AXIAL100[1] * 8 * F * s / (100 * d);
    var fas = NICE_F.filter(function (f) { return lo <= f && f <= hi; });
    if (!fas.length) continue;
    var Fa = pick(r, fas) * pick(r, [1, -1]);
    var down = pick(r, [true, false]);
    var q = stresses(d, s, F, T, Fa);
    if (Math.abs(q.ax) < AXIAL_MIN) continue;
    var P = points(q, down);
    var ranked = POINTS.slice().sort(function (x, y) { return P[y].tmax - P[x].tmax; });
    var top = P[ranked[0]].tmax, second = P[ranked[1]].tmax;
    if (!(100 * top >= MARGIN * second && GOVERNS[0] <= top && top <= GOVERNS[1])) continue;
    var kt = down ? 1 : -1;
    var signs = { top: kt, bottom: -kt, side: 0 };
    var mistakes = {}, ok = true;
    for (var i = 0; i < POINTS.length && ok; i++) {
      var k = POINTS[i], c = candidates(q, P[k], signs[k]);
      mistakes[k] = {};
      for (var j = 0; j < ENTRIES.length; j++) {
        var e = ENTRIES[j];
        var right = e === "txy" ? Math.abs(P[k][e]) : P[k][e];
        var named = nameMistakes(right, c[e]);
        if (named === null) { ok = false; break; }
        mistakes[k][e] = named;
      }
    }
    if (!ok) continue;
    var tension = down ? "top" : "bottom", compression = down ? "bottom" : "top";
    return { problem: p, tries: tries, d: d, s: s, F: F, T: T, Fa: Fa, down: down,
             A: q.A, M: q.M, ax: q.ax, bend: q.bend, tor: q.tor, tv: q.tv,
             points: P, winner: ranked[0], runner: ranked[1], margin: top / second,
             tension: tension, stacked: Fa > 0 ? tension : compression, mistakes: mistakes };
  }
  throw new Error("shaft: no problem for " + p);
}

var W4 = { mulberry32: mulberry32, stream: stream, apart: apart, element: element, stresses: stresses,
           points: points, candidates: candidates, nameMistakes: nameMistakes, shaft: shaft,
           POINTS: POINTS, ENTRIES: ENTRIES };
if (typeof module !== "undefined" && module.exports) module.exports = W4;
global.W4 = W4;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
var INK = "#14203f", AXIS = "#9aa3b5", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6",
    MUTED = "#687187", STEEL = "#e3e7ef", GEAR = "#d9e6f2", HOUSING = "#efe3c8";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
// Text in an SVG; "F_r" sets the r as a subscript.
function svgText(parent, x, y, s, attrs) {
  var a = { x: x, y: y, "font-size": 18, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent), parts = String(s).split(/([A-Za-zστ])_(max|xy|[A-Za-z0-9])/);
  for (var i = 0; i < parts.length; i += 3) {
    if (parts[i]) t.appendChild(document.createTextNode(parts[i]));
    if (i + 2 < parts.length) {
      t.appendChild(document.createTextNode(parts[i + 1]));
      svgEl("tspan", { "baseline-shift": "sub", "font-size": "75%" }, t).textContent = parts[i + 2];
    }
  }
  return t;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function fmt(v, d) { var s = (Math.abs(v) < 0.5 * Math.pow(10, -d) ? 0 : v).toFixed(d); return s.replace("-", "−"); }
// Stresses as the deck writes them: one decimal, two below 10 MPa.
function st(v) { return fmt(v, Math.abs(v) < 9.995 ? 2 : 1); }
// A whole number with narrow no-break spaces between groups of three digits, as 40 500.
function grouped(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f"); }
function force(n) { return n < 1000 ? n + " N" : (n >= 10000 ? String(n / 1000) : (n / 1000).toFixed(1)) + " kN"; }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
function choiceGroup(name, options, picked, onPick) {
  var box = el("div", { "class": "choices", role: "radiogroup" });
  options.forEach(function (o) {
    var lab = el("label");
    var inp = el("input", { type: "radio", name: name, value: o[0] });
    if (picked === o[0]) { inp.checked = true; lab.classList.add("picked"); }
    inp.addEventListener("change", function () {
      box.querySelectorAll("label").forEach(function (x) { x.classList.remove("picked"); });
      lab.classList.add("picked");
      onPick(o[0]);
    });
    lab.appendChild(inp);
    lab.appendChild(document.createTextNode(o[1]));
    box.appendChild(lab);
  });
  return box;
}
// Feedback is built only from this file's own text and numbers, never from
// what a student typed, so it may carry subscript markup.
function rich(text) { return String(text).replace(/([στF])_(max|xy|x|y|a|r|V|1|2|3|A|B)(?![A-Za-z0-9])/g, "$1<sub>$2</sub>"); }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function arrow(g, x1, y1, x2, y2, color, width) {
  var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
  if (L < 1) return;
  var ux = dx / L, uy = dy / L, hl = Math.min(13, 0.6 * L), hw = 7;
  var bx = x2 - ux * hl, by = y2 - uy * hl;
  svgEl("line", { x1: x1.toFixed(1), y1: y1.toFixed(1), x2: bx.toFixed(1), y2: by.toFixed(1), stroke: color, "stroke-width": width || 4 }, g);
  svgEl("path", { d: "M" + x2.toFixed(1) + " " + y2.toFixed(1) + " L" + (bx - uy * hw).toFixed(1) + " " + (by + ux * hw).toFixed(1) +
    " L" + (bx + uy * hw).toFixed(1) + " " + (by - ux * hw).toFixed(1) + " Z", fill: color }, g);
}

/* ================================================================ which point governs */

var NAME = { top: "top", bottom: "bottom", side: "side" };
var WHERE = { top: "at the top", bottom: "at the bottom", side: "at the side" };
var SKETCH = 286;   // height of the side view, in the SVG's units

/* The shaft from the side, to scale along it: the bearing, the overhang and
   the impeller with F_r, F_a and T; beside it the section at the bearing
   with the three points, or below it on a narrow screen. */
function drawShaft(svg, Q, narrow) {
  clear(svg);
  svg.setAttribute("viewBox", narrow ? "0 0 440 " + (SKETCH + 164) : "0 0 640 " + SKETCH);
  var Y = 143, k = Math.min(64 / Q.d, 180 / Q.s), rs = Q.d * k / 2, BX = 130, IX = BX + Q.s * k, IH = 62;
  // The shaft, from the motor side to just past the impeller.
  svgEl("rect", { x: 24, y: (Y - rs).toFixed(1), width: (IX + 12 - 24).toFixed(1), height: (2 * rs).toFixed(1), fill: STEEL, stroke: INK, "stroke-width": 1.8 }, svg);
  svgText(svg, 24, Y - rs - 12, "to the motor", { "font-size": 15, fill: MUTED });
  // The bearing, its center plane dashed: the section the piece asks about.
  [-1, 1].forEach(function (sgn) {
    var y0 = sgn < 0 ? Y - rs - 22 : Y + rs;
    svgEl("rect", { x: BX - 12, y: y0.toFixed(1), width: 24, height: 22, fill: HOUSING, stroke: INK, "stroke-width": 1.6 }, svg);
    svgEl("circle", { cx: BX, cy: (y0 + 11).toFixed(1), r: 6, fill: "#fff", stroke: INK, "stroke-width": 1.3 }, svg);
  });
  svgEl("line", { x1: BX, y1: (Y - rs - 34).toFixed(1), x2: BX, y2: (Y + rs + 34).toFixed(1), stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "6 4" }, svg);
  // The impeller.
  svgEl("rect", { x: (IX - 7).toFixed(1), y: Y - IH, width: 14, height: 2 * IH, fill: GEAR, stroke: INK, "stroke-width": 1.6 }, svg);
  svgText(svg, IX + 12, Y - IH + 14, "impeller", { "font-size": 15, fill: MUTED });
  // The radial force, the overhang on the other side of the shaft, and the axial force.
  var fy = Q.down ? Y - IH - 2 : Y + IH + 2, from = Q.down ? 10 : SKETCH - 10;
  arrow(svg, IX, from, IX, fy, RED, 4.5);
  svgText(svg, IX + 12, Q.down ? 26 : SKETCH - 14, "F_r = " + force(Q.F), { fill: RED, "font-weight": 700 });
  var dy = Q.down ? Y + IH + 26 : Y - IH - 26;
  svgEl("line", { x1: BX, y1: dy, x2: IX.toFixed(1), y2: dy, stroke: INK, "stroke-width": 1.5 }, svg);
  [BX, IX].forEach(function (x) { svgEl("line", { x1: x.toFixed(1), y1: dy - 7, x2: x.toFixed(1), y2: dy + 7, stroke: INK, "stroke-width": 1.5 }, svg); });
  svgText(svg, (BX + IX) / 2, Q.down ? dy + 24 : dy - 11, Q.s + " mm", { "text-anchor": "middle" });
  var tip = IX + 12;
  if (Q.Fa > 0) arrow(svg, tip, Y, tip + 56, Y, BLUE, 4);
  else arrow(svg, tip + 58, Y, tip + 2, Y, BLUE, 4);
  svgText(svg, tip + 4, Y - 12, "F_a = " + force(Math.abs(Q.Fa)), { fill: BLUE, "font-weight": 700 });
  // The torque, a curved arrow around the shaft on the motor side.
  var tx = 78, ty0 = Y - rs - 10, ty1 = Y + rs + 10;
  svgEl("path", { d: "M" + tx + " " + ty0.toFixed(1) + " A 13 " + ((ty1 - ty0) / 2).toFixed(1) + " 0 0 1 " + tx + " " + ty1.toFixed(1),
                  fill: "none", stroke: VIOLET, "stroke-width": 3 }, svg);
  svgEl("path", { d: "M" + tx + " " + ty1.toFixed(1) + " l9 -9 l2 12 Z", fill: VIOLET }, svg);
  svgText(svg, 24, Y + rs + 40, "T = " + Q.T + " N·m", { fill: VIOLET, "font-weight": 700 });
  svgText(svg, 24, Y + rs + 64, "d = " + Q.d + " mm", {});
  drawSection(svg, narrow);
}
/* The round section at the bearing, seen along the shaft, with the neutral
   axis dashed and the three points. */
function drawSection(svg, narrow) {
  var cx = narrow ? 220 : 548, cy = narrow ? SKETCH + 80 : 143, R = narrow ? 50 : 56;
  if (narrow) svgText(svg, cx + R + 22, cy - R + 6, "at the bearing", { "font-size": 16, fill: MUTED });
  else svgText(svg, cx, 50, "at the bearing", { "text-anchor": "middle", "font-size": 16, fill: MUTED });
  svgEl("circle", { cx: cx, cy: cy, r: R, fill: STEEL, stroke: INK, "stroke-width": 2 }, svg);
  svgEl("line", { x1: cx - R - 14, y1: cy, x2: cx + R + 14, y2: cy, stroke: MUTED, "stroke-width": 1.6, "stroke-dasharray": "6 5" }, svg);
  svgText(svg, cx + 6, cy - 7, "neutral axis", { "text-anchor": "middle", "font-size": 13, fill: MUTED });
  var at = { top: [cx, cy - R], bottom: [cx, cy + R], side: [cx - R, cy] };
  POINTS.forEach(function (k) {
    svgEl("circle", { cx: at[k][0], cy: at[k][1], r: 6.5, fill: VIOLET }, svg);
    var attrs = { fill: VIOLET, "font-weight": 700, "font-size": 17 };
    if (k === "top") { attrs["text-anchor"] = "middle"; svgText(svg, at[k][0], at[k][1] - 12, NAME[k], attrs); }
    else if (k === "bottom") { attrs["text-anchor"] = "middle"; svgText(svg, at[k][0], at[k][1] + 26, NAME[k], attrs); }
    else { attrs["text-anchor"] = "end"; svgText(svg, at[k][0] - 12, at[k][1] - 9, NAME[k], attrs); }
  });
}
/* The three points' in-plane Mohr's circles, side by side to one scale, with
   the free-surface zero as a dot. The governing circle is red. */
function drawCircles(svg, Q, narrow) {
  clear(svg);
  // panel pitch, half-width of a panel's axis, room for a circle across and up, circle center height
  var L = narrow ? { W: 440, H: 212, pitch: 146, half: 68, across: 64, up: 66, cy: 80 }
                 : { W: 640, H: 214, pitch: 213, half: 100, across: 92, up: 74, cy: 92 };
  svg.setAttribute("viewBox", "0 0 " + L.W + " " + L.H);
  var sc = Infinity;
  POINTS.forEach(function (k) {
    var E = Q.points[k];
    sc = Math.min(sc, L.across / (Math.abs(E.C) + E.R), L.up / E.R);
  });
  var cy = L.cy;
  POINTS.forEach(function (k, i) {
    var E = Q.points[k], px = L.pitch / 2 + L.pitch * i, win = Q.winner === k, col = win ? RED : VIOLET;
    svgEl("line", { x1: px - L.half, y1: cy, x2: px + L.half, y2: cy, stroke: AXIS, "stroke-width": 1.5 }, svg);
    svgEl("line", { x1: px, y1: cy - L.up - 10, x2: px, y2: cy + L.up + 10, stroke: AXIS, "stroke-width": 1.5 }, svg);
    svgEl("circle", { cx: (px + sc * E.C).toFixed(1), cy: cy, r: (sc * E.R).toFixed(1), fill: col, "fill-opacity": 0.08, stroke: col, "stroke-width": win ? 3.5 : 2.2 }, svg);
    svgEl("line", { x1: (px + sc * E.C).toFixed(1), y1: cy, x2: (px + sc * E.C).toFixed(1), y2: (cy - sc * E.R).toFixed(1), stroke: col, "stroke-width": 1.5, "stroke-dasharray": "4 3" }, svg);
    svgEl("circle", { cx: px, cy: cy, r: 5, fill: INK }, svg);
    var label = { "text-anchor": "middle", fill: col, "font-weight": win ? 700 : 400, "font-size": 17 };
    if (narrow) {
      svgText(svg, px, cy + 104, NAME[k], label);
      svgText(svg, px, cy + 126, "τ_max = " + st(E.tmax), label);
    } else svgText(svg, px, cy + 112, NAME[k] + ": τ_max = " + st(E.tmax), label);
  });
}
// The bending stress at an outer fiber, in words.
function bendWord(Q, k) { return k === Q.tension ? "tension" : "compression"; }

Deck.piece("week04-l9-point", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st0 = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img" });
  var note = el("p", { "class": "small" }, "The side is the point on the neutral axis where the transverse shear adds to the torsional shear. Drawn to scale along the shaft.");
  var detail = el("p", { "class": "read" });
  var sol = el("div", { "class": "read", style: "font-size:14px;line-height:1.35" }); sol.hidden = true;
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another shaft");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge].forEach(function (n) { foot.appendChild(n); });
  [head, svg, note, detail, sol, foot].forEach(function (n) { fig.appendChild(n); });
  var pickBox = choiceGroup(api.id + "-pick", [["top", "the top"], ["bottom", "the bottom"], ["side", "the side, on the neutral axis"]], st0.pick, function (v) {
    if (st0.pick !== v) { st0.pick = v; st0.entries = {}; api.save(); }
    refresh();
  });
  pickBox.setAttribute("aria-label", "Which point has the largest shear stress?");
  var steps = el("div", { style: "display:flex;flex-direction:column;gap:6px" });
  var LABEL = { sx: "σ_x =", txy: "τ_xy =", tmax: "τ_max =" };
  var rows = {};
  ENTRIES.forEach(function (e) {
    var box = el("div");
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": api.id + "-" + e, style: "min-width:4.2em" });
    lab.innerHTML = rich(LABEL[e]);
    var inp = el("input", { id: api.id + "-" + e, type: "text", inputmode: "decimal", autocomplete: "off", style: "width:6em" });
    var unit = el("span", { "class": "read" }, "MPa");
    var btn = el("button", { type: "button", "class": "primary" }, "Check");
    [lab, inp, unit, btn].forEach(function (n) { row.appendChild(n); });
    var fb = el("p", { "class": "fb", "aria-live": "polite" });
    box.appendChild(row); box.appendChild(fb);
    steps.appendChild(box);
    rows[e] = { box: box, inp: inp, btn: btn, fb: fb };
    btn.addEventListener("click", function () { check(e); });
    inp.addEventListener("keydown", function (ev) { if (ev.key === "Enter") { ev.preventDefault(); btn.click(); } });
  });
  var status = el("p", { "class": "fb", "aria-live": "polite" });
  [pickBox, steps, status, count].forEach(function (n) { ctl.appendChild(n); });
  var Q, wasNarrow = null;
  // A phone in page view gets the narrow drawings. The figure's width can
  // change after the piece starts (the page settling on a phone's width, a
  // turn of the phone), so watch it and redraw, a frame later, when the
  // choice changes.
  function narrow() { return !!(api.pages() && fig.clientWidth && fig.clientWidth < 520); }
  function rewatch() { requestAnimationFrame(function () { if (Q && narrow() !== wasNarrow) refresh(); }); }
  if (typeof ResizeObserver !== "undefined") new ResizeObserver(rewatch).observe(fig);
  else addEventListener("resize", rewatch);

  function axialWord() { return Q.Fa > 0 ? "tension" : "compression"; }
  function hints(k, e) {
    var dir = Q.down ? "downward" : "upward", other = k === "top" ? "bottom" : "top";
    var H = {};
    if (e === "sx" && k !== "side") {
      H.noAxial = "That leaves out F_a/A. The axial force stresses every point of the section: σ_x = F_a/A ± 32M/(πd³).";
      H.axialFlip = "The axial force puts the shaft in " + axialWord() + ", so F_a/A is " + (Q.Fa > 0 ? "positive" : "negative") + ": tension is positive.";
      H.otherSide = "That is σ_x at the " + other + ". The " + dir + " force on the overhang puts the " + NAME[k] + " in bending " + bendWord(Q, k) + ".";
      H.bendR = "That puts the radius where the diameter goes: 32M/(πd³) takes d = " + Q.d + " mm.";
      H.bendC = "Twice the bending stress: in Mc/I, c = d/2 and I = πd⁴/64.";
      H.bendHalf = "Half the bending stress: Mc/I takes I = πd⁴/64; πd⁴/32 is J, for torsion.";
      H.areaR = "Four times the axial stress: A = πd²/4, or πr² with r = d/2.";
      H.areaD = "A quarter of the axial stress: A = πd²/4, not πd².";
      H.bendUnits = "The bending term is 1000 times too small: M in N·mm, with d in mm, gives MPa.";
      H.pa = "That is in pascals. Give σ_x in MPa.";
    } else if (e === "sx") {
      H.noAxial = "The bending stress is zero on the neutral axis, but F_a/A acts there as everywhere on the section.";
      H.areaR = "Four times the axial stress: A = πd²/4, or πr² with r = d/2.";
      H.areaD = "A quarter of the axial stress: A = πd²/4, not πd².";
      H.bendTen = H.bendCom = "That adds a bending stress, which is zero on the neutral axis: there σ_x = F_a/A.";
      H.pa = "That is in pascals. Give σ_x in MPa.";
    } else if (e === "txy" && k !== "side") {
      H.addV = "The transverse shear is zero at the top and bottom, where Q = 0, so τ_xy = 16T/(πd³) alone.";
      H.torR = "That puts the radius where the diameter goes: 16T/(πd³) takes d = " + Q.d + " mm.";
      H.torC = "Twice the torsional shear: in Tr/J, r = d/2 and J = πd⁴/32.";
      H.pa = "That is in pascals. Give τ_xy in MPa.";
    } else if (e === "txy") {
      H.noV = "That is the torsional shear alone. At the side the transverse shear, 4V/(3A) with V = F_r, adds to it.";
      H.torR = "That puts the radius where the diameter goes: 16T/(πd³) takes d = " + Q.d + " mm.";
      H.onlyV = "That is the transverse shear alone. The torsional shear, 16T/(πd³), acts all around the surface, at the side too.";
      H.subV = "That subtracts the transverse shear. At this side the two shears point the same way and add.";
      H.torC = "Twice the torsional shear: in Tr/J, r = d/2 and J = πd⁴/32.";
      H.rectV = "3V/(2A) is the largest transverse shear in a rectangle. In a solid round section it is 4V/(3A).";
      H.avgV = "V/A is the average shear. On the neutral axis of a solid round section it is 4V/(3A).";
      H.vAreaR = "Four times the transverse shear: A = πd²/4, or πr² with r = d/2.";
      H.vAreaD = "A quarter of the transverse shear: A = πd²/4, not πd².";
      H.pa = "That is in pascals. Give τ_xy in MPa.";
    } else {
      H.tauOnly = "That is τ_xy. The largest shear is the radius of Mohr's circle, R = √((σ_x/2)² + τ_xy²).";
      H.s1 = "That is σ_1, the largest principal stress. The largest shear is τ_max = (σ_1 − σ_3)/2, the radius R.";
      H.s3 = "That is σ_3 in size. The largest shear is τ_max = (σ_1 − σ_3)/2, the radius R.";
      H.noHalf = "That uses σ_x where σ_x/2 goes: R = √((σ_x/2)² + τ_xy²).";
      H.halfS1 = "That is σ_1/2, as if the zero were σ_3. The circle straddles zero, so the zero is σ_2 and τ_max = R.";
      H.halfS3 = "That is |σ_3|/2, as if the zero were σ_1. The circle straddles zero, so the zero is σ_2 and τ_max = R.";
      H.pa = "That is in pascals. Give τ_max in MPa.";
    }
    return H;
  }
  function opts(k, e) {
    var units = "Off by a factor of 1000: with forces in N, lengths in mm and T and M in N·mm, the stresses come out in MPa.";
    if (e === "sx") {
      var E = Q.points[k];
      return { units: units,
        sign: k === "side" ? "The size is right and the sign is not: the axial force puts the shaft in " + axialWord() + ", so σ_x = F_a/A is " + (Q.Fa > 0 ? "positive" : "negative") + "."
                           : "The size is right and the sign is not: tension is positive, and σ_x " + WHERE[k] + " is " + (E.sx > 0 ? "tension" : "compression") + ".",
        generic: k === "side" ? "On the neutral axis σ_x = F_a/A, with F_a in N and A = πd²/4 in mm²."
                              : "σ_x = F_a/A ± 32M/(πd³), with + where the bending is tension. M = F_r times the overhang, in N·mm; A = πd²/4 in mm²." };
    }
    if (e === "txy") {
      return { units: units,
        generic: k === "side" ? "At the side, τ_xy = 16T/(πd³) + 4V/(3A), with T in N·mm, V = F_r in N and A = πd²/4 in mm²."
                              : "At the " + NAME[k] + ", τ_xy = 16T/(πd³), with T in N·mm and d in mm." };
    }
    return { units: units, sign: "τ_max is a size: give it as a positive number.",
      generic: "C = σ_x/2 and R = √((σ_x/2)² + τ_xy²). With σ_y = 0 the zero is σ_2, so τ_max = (σ_1 − σ_3)/2 = R." };
  }
  function closeText(k) {
    return k === "side" ? "Close. On the neutral axis σ_x = F_a/A still counts: R = √((σ_x/2)² + τ_xy²). Carry more digits through the steps."
                        : "Close. R = √((σ_x/2)² + τ_xy²) with the σ_x and τ_xy above; carry more digits through the steps.";
  }
  function rightText(k, e, v) {
    var E = Q.points[k];
    if (e === "sx") return "Right: σ_x = " + st(E.sx) + " MPa " + WHERE[k] + ".";
    if (e === "txy") return "Right: τ_xy = " + st(Math.abs(E.txy)) + " MPa" + (v < 0 ? " in size; its sign follows the torque's direction and leaves τ_max unchanged." : ".");
    return "Right: τ_max = " + st(E.tmax) + " MPa " + WHERE[k] + ".";
  }
  function check(e) {
    var k = st0.pick;
    if (!k) return;
    var raw = Deck.parseNumber(rows[e].inp.value), E = Q.points[k];
    var v = e === "txy" && isFinite(raw) ? Math.abs(raw) : raw;
    var right = e === "txy" ? Math.abs(E.txy) : E[e];
    var H = hints(k, e), mk = Q.mistakes[k][e];
    var list = Object.keys(mk).map(function (kind) { return { value: mk[kind], hint: H[kind], kind: kind }; });
    var r = Deck.classify(v, right, list, opts(k, e));
    var text = r.ok ? rightText(k, e, raw) : r.kind === "close" && e === "tmax" ? closeText(k) : r.hint;
    st0.entries[e] = { text: rows[e].inp.value, ok: r.ok, fb: text };
    if (!r.ok) ENTRIES.slice(ENTRIES.indexOf(e) + 1).forEach(function (n) { delete st0.entries[n]; });
    if (r.ok && e === "tmax" && !st0.verdict) {
      st0.verdict = true;
      if (!st0.shown) {
        st0.solved = (st0.solved || 0) + 1;
        if (st0.pick === Q.winner) st0.calls = (st0.calls || 0) + 1;
        api.done();
      }
    }
    api.save();
    refresh();
    var nxt = ENTRIES[ENTRIES.indexOf(e) + 1];
    if (r.ok && nxt && !rows[nxt].inp.value) rows[nxt].inp.focus();
  }
  function reason() {
    var w = Q.winner, ratio = fmt(Q.s / Q.d, 2);
    if (w === "side") {
      return "The overhang is short, " + ratio + " times the diameter, so the transverse shear is large: at the side τ_xy = " + st(Q.tor) + " + " +
        st(Q.tv) + " = " + st(Q.points.side.txy) + " MPa. At the " + NAME[Q.stacked] + ", σ_x = " + st(Q.points[Q.stacked].sx) +
        " MPa counts only by half in R = √((σ_x/2)² + τ_xy²).";
    }
    var ow = w === "top" ? "bottom" : "top";
    return "At the " + NAME[w] + " the axial " + axialWord() + " adds to the bending " + bendWord(Q, w) + "; at the " + ow +
      " it offsets the bending " + bendWord(Q, ow) + ". At the side the transverse shear adds only " + st(Q.tv) + " MPa to the torsion: the overhang, " +
      ratio + " times the diameter, makes the bending large next to it.";
  }
  function statusText() {
    var w = NAME[Q.winner];
    if (!st0.pick) return "The " + w + " governs.";
    return st0.pick === Q.winner ? "Right call: the " + w + " governs." : "The " + w + " governs, not the " + NAME[st0.pick] + ".";
  }
  function detailText() {
    var P = Q.points;
    return "τ_max is " + st(P.top.tmax) + " MPa at the top, " + st(P.bottom.tmax) + " at the bottom and " + st(P.side.tmax) + " at the side. " + reason();
  }
  function countText() {
    var n = st0.solved || 0;
    return "Solved so far: " + n + "." + (n ? " Right picks: " + (st0.calls || 0) + " of " + n + "." : "");
  }
  function refresh() {
    var decided = !!st0.pick, over = !!(st0.verdict || st0.shown);
    showSol.disabled = !decided || !!st0.shown;
    pickBox.querySelectorAll("input").forEach(function (i) { i.disabled = over; i.checked = i.value === st0.pick; i.parentNode.classList.toggle("picked", i.checked); });
    var open = decided;
    ENTRIES.forEach(function (e) {
      var en = st0.entries[e];
      lock(rows[e].box, !open);
      rows[e].inp.value = en ? en.text : "";
      setFb(rows[e].fb, en ? en.ok : null, en ? en.fb : "");
      open = open && !!(en && en.ok);
    });
    if (over) setFb(status, st0.pick ? st0.pick === Q.winner : null, statusText());
    else if (decided) setFb(status, null, "Now σ_x " + WHERE[st0.pick] + ": each Check opens the next box.");
    else setFb(status, null, "Pick a point to unlock the stresses.");
    wasNarrow = narrow();
    if (over) drawCircles(svg, Q, wasNarrow); else drawShaft(svg, Q, wasNarrow);
    var P = Q.points;
    svg.setAttribute("aria-label", over
      ? "Mohr's circles at the top, the bottom and the side, to one scale: largest shear stress " + st(P.top.tmax) + ", " + st(P.bottom.tmax) + " and " +
        st(P.side.tmax) + " MPa. The " + NAME[Q.winner] + "'s circle, in red, is the largest."
      : "Your shaft, to scale along it: the impeller " + Q.s + " mm beyond the bearing on a " + Q.d + " mm shaft, F_r " + (Q.down ? "down" : "up") +
        ", F_a " + (Q.Fa > 0 ? "pulling the shaft in tension" : "pushing the shaft in compression") +
        ", and the torque from the motor; beside it the section at the bearing with the top, the bottom and the side on the neutral axis.");
    note.hidden = over;
    detail.hidden = !over || !!st0.shown;
    detail.innerHTML = over ? rich(detailText()) : "";
    sol.hidden = !st0.shown;
    sol.innerHTML = st0.shown ? solution() : "";
    count.textContent = countText();
  }
  function setup() {
    var p = api.problem();
    Q = shaft(p);
    if (st0.problem !== p) { st0.problem = p; st0.pick = null; st0.entries = {}; st0.verdict = false; st0.shown = false; api.save(); }
    st0.entries = st0.entries || {};
    head.innerHTML = rich("Problem " + p + ": a solid steel shaft, d = " + Q.d + " mm, carries a pump impeller " + Q.s + " mm beyond its bearing. " +
      "The water pushes the impeller " + (Q.down ? "down" : "up") + " with F_r = " + force(Q.F) + " and " +
      (Q.Fa > 0 ? "pulls it away from the motor" : "pushes it toward the motor") + " with F_a = " + force(Math.abs(Q.Fa)) +
      ", so the shaft is in " + axialWord() + " at the bearing. The motor drives it with T = " + Q.T + " N·m.");
    refresh();
  }
  function solution() {
    var P = Q.points, w = Q.winner;
    var line = function (k, sx, tau) {
      var E = P[k];
      return NAME[k].charAt(0).toUpperCase() + NAME[k].slice(1) + ": σ_x = " + sx + ", τ_xy = " + tau + ", τ_max = √(" + st(Math.abs(E.C)) + "² + " +
        st(Math.abs(E.txy)) + "²) = " + st(E.tmax) + " MPa.";
    };
    var a = st(Q.ax), b = st(Q.bend);
    var sxOf = function (k) { return a + (k === Q.tension ? " + " : " − ") + b + " = " + st(P[k].sx); };
    var lines = [
      "1. V = F_r = " + grouped(Q.F) + " N, M = " + grouped(Q.F) + "(" + Q.s + ") = " + grouped(Q.M) + " N·mm, T = " +
        grouped(Q.T * 1000) + " N·mm, F_a = " + (Q.Fa > 0 ? "+" : "−") + grouped(Math.abs(Q.Fa)) + " N.",
      "2. A = πd²/4 = " + fmt(Q.A, 1) + " mm²; F_a/A = " + a + ", 32M/(πd³) = " + b + ", 16T/(πd³) = " + st(Q.tor) + ", 4V/(3A) = " + st(Q.tv) + " MPa.",
      "3. F_r pushes " + (Q.down ? "down" : "up") + ": the " + Q.tension + " is in bending tension, the " + (Q.tension === "top" ? "bottom" : "top") + " in compression.",
      "4. " + line("top", sxOf("top"), st(Q.tor)),
      "5. " + line("bottom", sxOf("bottom"), st(Q.tor)),
      "6. " + line("side", a, st(Q.tor) + " + " + st(Q.tv) + " = " + st(P.side.txy)),
      "7. Each circle straddles zero, so τ_max = R. The " + NAME[w] + " governs: σ_1 = " + st(P[w].s1) + ", σ_3 = " + st(P[w].s3) + " MPa."
    ];
    return lines.map(rich).join("<br>");
  }
  showSol.addEventListener("click", function () {
    st0.shown = true; api.save();
    refresh();
    again.focus();
  });
  again.addEventListener("click", function () {
    api.nextProblem(); api.save(); setup();
    var first = pickBox.querySelector("input"); if (first) first.focus();
  });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
