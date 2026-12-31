/* Week 14 interactive pieces for the L36, L37 and L38 presentations.

   The top half is pure arithmetic with no page access: the column formulas,
   the states of the two slider pieces and the seeded prop-rod generator.
   checks/check_week14_pieces.py runs it under Node (checks/dump_pieces.js)
   for every state and every problem number, 0 to 9999, and compares each
   value with week14_pieces_ref.py. The bottom half draws the pieces and wires
   them to ../../../assets/deck/deck.js, which saves their state in the
   browser.

   Units inside the functions: N, mm and MPa; loads are shown in kN or N.
   Steel, E = 207 GPa. The column formulas of Shigley Sections 4-12 and 4-13:
   Euler, P_cr/A = C pi^2 E/(l/k)^2, above the transition
   (l/k)_1 = (2 pi^2 C E/S_y)^(1/2); Johnson,
   P_cr/A = S_y - (S_y (l/k)/(2 pi))^2/(C E), below it. */
(function (global) {
"use strict";

/* ================================================================ arithmetic */
var E = 207000, PI = Math.PI;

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
var SALT = { prop: 0x9E0B38 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }

function transition(C, Sy) { return Math.sqrt(2 * PI * PI * C * E / Sy); }
function eulerStress(lk, C) { return C * PI * PI * E / (lk * lk); }
function johnsonStress(Sy, lk, C) { var s = Sy * lk / (2 * PI); return Sy - s * s / (C * E); }
// The governing column stress P_cr/A at slenderness lk: Euler at or above the transition, Johnson below it.
function column(Sy, lk, C) {
  var lk1 = transition(C, Sy), euler = lk >= lk1;
  return { lk: lk, lk1: lk1, euler: euler, stress: euler ? eulerStress(lk, C) : johnsonStress(Sy, lk, C) };
}

/* Piece: the L36 scaffold tube, 48.3 mm by 3.2 mm, pinned between braces.
   Sy: yield strength (MPa); l: distance between braces (mm). P in kN. */
var TUBE_D = 48.3, TUBE_T = 3.2, BASE_SY = 235;
function tubeSection() {
  var Di = TUBE_D - 2 * TUBE_T, D2 = TUBE_D * TUBE_D, Di2 = Di * Di;
  var A = PI * (D2 - Di2) / 4, I = PI * (D2 * D2 - Di2 * Di2) / 64;
  return { A: A, I: I, k: Math.sqrt(I / A) };
}
function scaffold(Sy, l) {
  var s = tubeSection(), lk = l / s.k;
  var c = column(Sy, lk, 1), base = column(BASE_SY, lk, 1);
  return { Sy: Sy, l: l, A: s.A, I: s.I, k: s.k, lk: lk, lk1: c.lk1, euler: c.euler, stress: c.stress,
           P: c.stress * s.A / 1000, Pbase: base.stress * s.A / 1000, lk1base: base.lk1, eulerBase: base.euler,
           Peuler: eulerStress(lk, 1) * s.A / 1000, squash: Sy * s.A / 1000 };
}

/* Piece: the L37 rods, 10 mm cold-drawn 1018 (S_y = 370 MPa), pinned. The
   short rod is l long (mm) and the long rod 10 l. P in kN. */
var ROD_D = 10, ROD_SY = 370;
function rods(l) {
  var A = PI * ROD_D * ROD_D / 4, k = ROD_D / 4;
  var s = column(ROD_SY, l / k, 1), g = column(ROD_SY, 10 * l / k, 1);
  return {
    l: l, A: A, k: k, squash: ROD_SY * A / 1000, ratio: s.stress / g.stress,
    short: { l: l, lk: s.lk, lk1: s.lk1, euler: s.euler, stress: s.stress, P: s.stress * A / 1000, Peuler: eulerStress(s.lk, 1) * A / 1000 },
    long: { l: 10 * l, lk: g.lk, lk1: g.lk1, euler: g.euler, stress: g.stress, P: g.stress * A / 1000, Peuler: eulerStress(g.lk, 1) * A / 1000 }
  };
}

/* Piece: your own prop rod (L38). A solid round steel rod, l mm between its
   ends, carries P N; size it for a buckling factor of safety of 3 with the
   design end-condition constant the week states (Shigley Table 4-3, p. 219):
   C = 1 pinned, 1.2 for a clamped end with a pinned or clamped other end,
   1/4 clamped and free. S_y = 370 MPa (cold-drawn 1018) sets the transition. */
var ND = 3, PROP_SY = 370;
var ENDS = {
  "pinned": { C: 1, wrong: [1.2] },
  "fixed-pinned": { C: 1.2, wrong: [2, 1] },
  "fixed-fixed": { C: 1.2, wrong: [4, 1] },
  "fixed-free": { C: 0.25, wrong: [1, 1.2] }
};
var END_KEYS = ["pinned", "fixed-pinned", "fixed-fixed", "fixed-free"];
function root4(x) { return Math.sqrt(Math.sqrt(x)); }
// Euler solved for a solid round: d = (64 n P l^2/(pi^3 C E))^(1/4), with E in MPa.
function propDiameter(P, l, C, n, Emod) { return root4(64 * n * P * l * l / (PI * PI * PI * C * Emod)); }
// True when every pair differs by at least pct percent of the larger.
function separated(values, pct) {
  for (var i = 0; i < values.length; i++) for (var j = i + 1; j < values.length; j++) {
    if (100 * Math.abs(values[i] - values[j]) < pct * Math.max(Math.abs(values[i]), Math.abs(values[j]))) return false;
  }
  return true;
}
function prop(p) {
  var r = stream(p, "prop");
  for (var tries = 1; tries < 50; tries++) {
    var l = pick(r, range(400, 1200, 50));
    var P = pick(r, range(50, 400, 25));
    var ends = pick(r, END_KEYS);
    var C = ENDS[ends].C;
    var d = propDiameter(P, l, C, ND, E);
    var lk = 4 * l / d, lk1 = transition(C, PROP_SY);
    var stress = P / (PI * d * d / 4);
    var mistakes = { radius: d / 2, noFactor: propDiameter(P, l, C, 1, E), GPa: propDiameter(P, l, C, ND, E / 1000) };
    ENDS[ends].wrong.forEach(function (Cw) { mistakes["C" + Cw] = propDiameter(P, l, Cw, ND, E); });
    var all = [d].concat(Object.keys(mistakes).map(function (k) { return mistakes[k]; }));
    if (lk > 1.2 * lk1 && ND * stress < PROP_SY && d >= 3 && d <= 20 && separated(all, 2.5)) {
      return { problem: p, tries: tries, l: l, P: P, ends: ends, C: C, nd: ND, Pcr: ND * P, d: d, lk: lk, lk1: lk1,
               stress: stress, mistakes: mistakes };
    }
  }
  throw new Error("prop: no problem for " + p);
}

var W14 = { mulberry32: mulberry32, stream: stream, transition: transition, eulerStress: eulerStress,
            johnsonStress: johnsonStress, column: column, tubeSection: tubeSection, scaffold: scaffold,
            rods: rods, prop: prop, propDiameter: propDiameter, ENDS: ENDS };
if (typeof module !== "undefined" && module.exports) module.exports = W14;
global.W14 = W14;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
// Text in an SVG; "S_y" sets the y as a subscript.
function svgText(parent, x, y, s, attrs) {
  var a = { x: x, y: y, "font-size": 16, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent), parts = String(s).split(/([A-Za-z])_([a-z0-9]+)/);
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
// Three significant figures, for loads that span several decades.
function sig3(v) { var d = v >= 100 ? 0 : v >= 10 ? 1 : v >= 1 ? 2 : 3; return fmt(v, d); }
function load(kN) { return kN >= 1 ? sig3(kN) + " kN" : sig3(kN * 1000) + " N"; }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
var INK = "#14203f", GRID = "#d8dde8", AXIS = "#9aa3b5", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6", MUTED = "#687187";
function pathOf(pts) { return pts.map(function (q, i) { return (i ? "L" : "M") + q[0].toFixed(1) + " " + q[1].toFixed(1); }).join(" "); }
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
function rich(text) { return String(text).replace(/\b([PSn])_(cr|y|d)\b/g, "$1<sub>$2</sub>").replace(/\(l\/k\)_1/g, "(l/k)<sub>1</sub>"); }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
// Until the student commits, the slide keeps its photo or figure (.piece-hook);
// then the live chart takes its place.
function hook(api, fig, committed) {
  api.el.querySelectorAll(".piece-hook").forEach(function (n) { n.style.display = committed ? "none" : ""; });
  fig.style.display = committed ? "" : "none";
}
function sliderRow(id, label, min, max, step, value) {
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": id }); lab.innerHTML = label;
  var input = el("input", { id: id, type: "range", min: String(min), max: String(max), step: String(step), value: String(value) });
  var out = el("output", { "for": id });
  row.appendChild(lab); row.appendChild(input); row.appendChild(out);
  return { row: row, input: input, out: out };
}

/* ================================================================ L36 */

/* The column curve, critical stress against slenderness, for the scaffold:
   Euler (fixed), the parabola for the chosen steel, the 235 MPa parabola for
   comparison, and the tube. */
function drawScaffold(svg, m) {
  clear(svg);
  var X0 = 64, X1 = 548, Y0 = 282, Y1 = 18, XM = 200, YM = 420;
  svg.setAttribute("viewBox", "0 0 560 330");
  var px = function (lk) { return X0 + (X1 - X0) * lk / XM; };
  var py = function (s) { return Y0 - (Y0 - Y1) * s / YM; };
  var g;
  for (g = 0; g <= 400; g += 100) {
    svgEl("line", { x1: X0, y1: py(g), x2: X1, y2: py(g), stroke: GRID, "stroke-width": 1 }, svg);
    svgText(svg, X0 - 8, py(g) + 5, String(g), { "text-anchor": "end", "font-size": 15, fill: MUTED });
  }
  for (g = 0; g <= 200; g += 50) {
    svgEl("line", { x1: px(g), y1: Y0, x2: px(g), y2: Y0 + 6, stroke: AXIS, "stroke-width": 1.5 }, svg);
    svgText(svg, px(g), Y0 + 23, String(g), { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  }
  svgEl("line", { x1: X0, y1: Y0, x2: X1, y2: Y0, stroke: AXIS, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: X0, y1: Y0, x2: X0, y2: Y1, stroke: AXIS, "stroke-width": 1.5 }, svg);
  svgText(svg, X1, Y0 + 44, "slenderness ratio, l/k", { "text-anchor": "end", "font-size": 16 });
  svgText(svg, X0 + 8, Y1 + 4, "P_cr/A, MPa", { "font-size": 16 });
  // Euler: dashed where the steel yields first, solid where it governs.
  var lkTop = Math.sqrt(PI * PI * E / YM), off = [], on = [], lk;
  for (lk = lkTop; lk <= XM + 0.01; lk += 1) {
    var q = [px(lk), py(eulerStress(lk, 1))];
    if (lk < m.lk1) off.push(q); else { if (!on.length && off.length) on.push([px(m.lk1), py(eulerStress(m.lk1, 1))]); on.push(q); }
  }
  if (off.length) svgEl("path", { d: pathOf(off), fill: "none", stroke: AXIS, "stroke-width": 2.5, "stroke-dasharray": "6 5" }, svg);
  svgEl("path", { d: pathOf(on), fill: "none", stroke: BLUE, "stroke-width": 4 }, svg);
  svgText(svg, px(160), py(eulerStress(160, 1)) - 14, "Euler", { fill: BLUE, "font-weight": 700 });
  // The 235 MPa parabola, for comparison.
  function parabola(Sy, lk1) { var pts = []; for (var x = 0; x <= lk1; x += 2) pts.push([px(x), py(johnsonStress(Sy, x, 1))]); pts.push([px(lk1), py(Sy / 2)]); return pts; }
  if (m.Sy !== BASE_SY) svgEl("path", { d: pathOf(parabola(BASE_SY, m.lk1base)), fill: "none", stroke: AXIS, "stroke-width": 2.5, "stroke-dasharray": "3 4" }, svg);
  svgEl("path", { d: pathOf(parabola(m.Sy, m.lk1)), fill: "none", stroke: RED, "stroke-width": 4 }, svg);
  svgText(svg, px(4), py(m.Sy) - 10, "S_y = " + m.Sy + " MPa", { fill: RED, "font-weight": 700 });
  if (m.Sy !== BASE_SY) svgText(svg, px(4), py(BASE_SY) + 22, "235 MPa", { fill: MUTED, "font-size": 15 });
  svgEl("circle", { cx: px(m.lk1), cy: py(m.Sy / 2), r: 5, fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  svgText(svg, px(m.lk1) - 8, py(m.Sy / 2) + 24, "transition, " + fmt(m.lk1, 0), { "text-anchor": "end", "font-size": 15, fill: INK });
  // The tube.
  var tx = px(Math.min(m.lk, XM)), ty = py(m.stress);
  svgEl("line", { x1: tx, y1: ty, x2: tx, y2: Y0, stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "4 4" }, svg);
  svgEl("circle", { cx: tx, cy: ty, r: 8, fill: VIOLET, stroke: "#fff", "stroke-width": 2 }, svg);
  var right = tx < X1 - 130;
  svgText(svg, tx + (right ? 8 : -8), Y0 - 10, "tube, l/k = " + fmt(m.lk, 0), { fill: VIOLET, "font-weight": 700, "text-anchor": right ? "start" : "end" });
}
function scaffoldRead(m) {
  var where = m.euler
    ? "l/k = " + fmt(m.lk, 0) + ", above the transition, " + fmt(m.lk1, 0) + ": the Euler curve, which has no S_y in it."
    : "l/k = " + fmt(m.lk, 0) + ", below the transition, " + fmt(m.lk1, 0) + ": the parabola for short columns (Lecture 37), which starts at S_y.";
  var more = (m.P / m.Pbase - 1) * 100;
  var cmp = m.Sy === BASE_SY ? "" : Math.abs(more) < 0.5 ? " With the 235 MPa steel: the same." :
    " With the 235 MPa steel: " + fmt(m.Pbase, 1) + " kN, so " + fmt(Math.abs(more), 0) + " percent " + (more > 0 ? "more" : "less") + ".";
  return where + " The tube buckles at P_cr = " + fmt(m.P, 1) + " kN." + cmp + " Squashing it would take A S_y = " + fmt(m.squash, 0) + " kN.";
}

Deck.piece("week14-l36-scaffold", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img" });
  var sy = sliderRow(api.id + "-sy", "Yield strength, S<sub>y</sub>", 200, 400, 5, st.Sy || BASE_SY);
  var len = sliderRow(api.id + "-l", "Braces apart, <i>l</i>", 0.5, 3, 0.1, st.l ? st.l / 1000 : 2.5);
  var sliders = el("div", { "class": "controls" });
  sliders.appendChild(sy.row); sliders.appendChild(len.row);
  var read = el("p", { "class": "read" });
  var note = el("p", { "class": "small" });
  note.innerHTML = rich("The tube: 48.3 mm by 3.2 mm, A = 453 mm², k = 16.0 mm, E = 207 GPa, pinned between braces (C = 1).");
  [svg, sliders, read, note].forEach(function (n) { fig.appendChild(n); });
  var ask = el("p", { "class": "read" }, "With the 355 MPa steel, the extra load before the tube buckles is:");
  var pred = choiceGroup(api.id + "-pred", [["half", "about 50 percent"], ["little", "a little"], ["none", "none"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var badge = el("span", { "class": "badge" }, "Done");
  [ask, pred, fb, badge].forEach(function (n) { ctl.appendChild(n); });
  function values() { return { Sy: parseInt(sy.input.value, 10), l: Math.round(parseFloat(len.input.value) * 10) * 100 }; }
  function unlock() { lock(sliders, !st.prediction); sy.input.disabled = len.input.disabled = !st.prediction; hook(api, fig, !!st.prediction); }
  function update() {
    var v = values(), m = scaffold(v.Sy, v.l);
    sy.out.textContent = v.Sy + " MPa";
    len.out.textContent = fmt(v.l / 1000, 1) + " m";
    drawScaffold(svg, m);
    svg.setAttribute("aria-label", "Critical stress against slenderness ratio for steel yielding at " + v.Sy + " MPa: the tube at slenderness " + fmt(m.lk, 0) +
      " buckles at " + fmt(m.stress, 0) + " MPa, on the " + (m.euler ? "Euler curve" : "short-column parabola"));
    read.innerHTML = rich(scaffoldRead(m));
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the sliders."); return; }
    var named = { half: "about 50 percent more", little: "a little more", none: "none" }[st.prediction];
    if (v.Sy === 355 && v.l === 2500) {
      var right = st.prediction === "none";
      setFb(fb, right, (right ? "As you predicted: none. " : "You chose " + named + ". It is none: ") +
        "both tubes buckle at 37.9 kN. At l/k = 156 the tube is on the Euler curve, and S_y appears nowhere in it. Now move the braces closer together: where does the stronger steel start to count?");
      st.seen = true; api.save(); api.done();
    } else if (!st.seen) {
      setFb(fb, null, "Set S_y to 355 MPa with the braces 2.5 m apart, the scaffold in the question.");
    } else if (m.euler) {
      setFb(fb, null, "Still on the Euler curve: moving S_y changes only the parabola and the transition, never the curve the tube sits on.");
    } else {
      setFb(fb, null, "Below the transition the tube is on the parabola, which starts at S_y, so here the stronger steel carries more.");
    }
  }
  [sy, len].forEach(function (s) {
    s.input.addEventListener("input", function () { var v = values(); st.Sy = v.Sy; st.l = v.l; api.save(); update(); });
  });
  unlock(); update();
});

/* ================================================================ L37 */

/* The column curve on logarithmic axes, so that ten times the slenderness is
   one step right and, on the Euler line, a hundredth of the stress is two
   steps down. */
function drawRods(svg, m) {
  clear(svg);
  var X0 = 66, X1 = 544, Y0 = 292, Y1 = 30;
  var LX0 = Math.log(8) / Math.LN10, LX1 = Math.log(2500) / Math.LN10, LY0 = Math.log(0.3) / Math.LN10, LY1 = Math.log(1500) / Math.LN10;
  svg.setAttribute("viewBox", "0 0 560 336");
  var px = function (lk) { return X0 + (X1 - X0) * (Math.log(lk) / Math.LN10 - LX0) / (LX1 - LX0); };
  var py = function (s) { return Y0 - (Y0 - Y1) * (Math.log(s) / Math.LN10 - LY0) / (LY1 - LY0); };
  var dec, j, v;
  for (dec = 1; dec <= 1000; dec *= 10) for (j = 1; j <= 9; j++) {
    v = dec * j;
    if (v < 8 || v > 2500) continue;
    svgEl("line", { x1: px(v), y1: Y0, x2: px(v), y2: Y1, stroke: GRID, "stroke-width": j === 1 ? 1.4 : 0.7 }, svg);
    if (j === 1) svgText(svg, px(v), Y0 + 22, String(v), { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  }
  for (dec = 0.1; dec <= 1000; dec *= 10) for (j = 1; j <= 9; j++) {
    v = dec * j;
    if (v < 0.3 || v > 1500) continue;
    svgEl("line", { x1: X0, y1: py(v), x2: X1, y2: py(v), stroke: GRID, "stroke-width": j === 1 ? 1.4 : 0.7 }, svg);
    if (j === 1) svgText(svg, X0 - 8, py(v) + 5, String(Math.round(v)), { "text-anchor": "end", "font-size": 15, fill: MUTED });
  }
  svgEl("line", { x1: X0, y1: Y0, x2: X1, y2: Y0, stroke: AXIS, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: X0, y1: Y0, x2: X0, y2: Y1, stroke: AXIS, "stroke-width": 1.5 }, svg);
  svgText(svg, X1, Y0 + 40, "slenderness ratio, l/k (logarithmic)", { "text-anchor": "end", "font-size": 16 });
  svgText(svg, 8, 16, "P_cr/A, MPa", { "font-size": 16 });
  var lk1 = m.short.lk1, lkTop = Math.sqrt(PI * PI * E / 1500), lk, off = [], on = [];
  for (lk = lkTop; lk < lk1; lk *= 1.05) off.push([px(lk), py(eulerStress(lk, 1))]);
  off.push([px(lk1), py(eulerStress(lk1, 1))]);
  on.push(off[off.length - 1]); on.push([px(2500), py(eulerStress(2500, 1))]);
  svgEl("path", { d: pathOf(off), fill: "none", stroke: AXIS, "stroke-width": 2.5, "stroke-dasharray": "6 5" }, svg);
  svgEl("path", { d: pathOf(on), fill: "none", stroke: BLUE, "stroke-width": 4 }, svg);
  svgText(svg, px(900), py(eulerStress(900, 1)) - 12, "Euler", { fill: BLUE, "font-weight": 700 });
  var jp = [];
  for (lk = 8; lk < lk1; lk *= 1.04) jp.push([px(lk), py(johnsonStress(ROD_SY, lk, 1))]);
  jp.push([px(lk1), py(ROD_SY / 2)]);
  svgEl("path", { d: pathOf(jp), fill: "none", stroke: RED, "stroke-width": 4 }, svg);
  svgText(svg, px(9), py(ROD_SY) - 10, "Johnson, from S_y = 370 MPa", { fill: RED, "font-weight": 700, "font-size": 15 });
  svgEl("circle", { cx: px(lk1), cy: py(ROD_SY / 2), r: 5, fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  svgText(svg, px(lk1) + 8, py(ROD_SY / 2) + 22, "transition, 105", { "font-size": 15 });
  // The two rods, and the factor between them.
  var sx = px(m.short.lk), sy = py(m.short.stress), lx = px(m.long.lk), ly = py(m.long.stress);
  svgEl("line", { x1: sx, y1: sy, x2: lx + 14, y2: sy, stroke: VIOLET, "stroke-width": 1.5, "stroke-dasharray": "4 4" }, svg);
  svgEl("line", { x1: lx + 14, y1: sy, x2: lx + 14, y2: ly, stroke: VIOLET, "stroke-width": 2.5 }, svg);
  svgEl("path", { d: "M" + (lx + 8) + " " + (ly - 9) + " L" + (lx + 14) + " " + ly + " L" + (lx + 20) + " " + (ly - 9), fill: "none", stroke: VIOLET, "stroke-width": 2.5 }, svg);
  svgText(svg, lx + 8, (sy + ly) / 2 + 5, ratioText(m.ratio), { "text-anchor": "end", fill: VIOLET, "font-weight": 700 });
  svgEl("circle", { cx: sx, cy: sy, r: 8, fill: VIOLET, stroke: "#fff", "stroke-width": 2 }, svg);
  svgEl("circle", { cx: lx, cy: ly, r: 8, fill: INK, stroke: "#fff", "stroke-width": 2 }, svg);
  svgText(svg, sx, sy + 26, "short", { "text-anchor": "middle", fill: VIOLET, "font-weight": 700 });
  svgText(svg, lx, ly + 26, "long", { "text-anchor": "middle", fill: INK, "font-weight": 700 });
}
function ratioRounded(r) { return r >= 10 ? Math.round(r) : Math.round(r * 10) / 10; }
function ratioText(r) { return ratioRounded(r) + " times"; }
function rodLine(name, rod) {
  return name + ", " + rod.l + " mm: l/k = " + fmt(rod.lk, 0) + (rod.euler ? ", Euler: " : ", below the transition, Johnson: ") + "P_cr = " + load(rod.P) + ".";
}

Deck.piece("week14-l37-rods", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img" });
  var len = sliderRow(api.id + "-l", "Short rod, <i>l</i>", 25, 500, 25, st.l || 100);
  var sliders = el("div", { "class": "controls" });
  sliders.appendChild(len.row);
  var read = el("p", { "class": "read" });
  var note = el("p", { "class": "small" });
  note.innerHTML = rich("Both rods: 10 mm cold-drawn 1018 steel, S_y = 370 MPa, E = 207 GPa, pinned at both ends (C = 1).");
  [svg, sliders, read, note].forEach(function (n) { fig.appendChild(n); });
  var ask = el("p", { "class": "read" }, "The 1000 mm rod, against the 100 mm rod, is:");
  var pred = choiceGroup(api.id + "-pred", [["hundred", "100 times weaker"], ["fewer", "fewer times"], ["more", "more times"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var badge = el("span", { "class": "badge" }, "Done");
  [ask, pred, fb, badge].forEach(function (n) { ctl.appendChild(n); });
  function unlock() { lock(sliders, !st.prediction); len.input.disabled = !st.prediction; hook(api, fig, !!st.prediction); }
  function update() {
    var l = parseInt(len.input.value, 10), m = rods(l);
    len.out.textContent = l + " mm";
    drawRods(svg, m);
    svg.setAttribute("aria-label", "Critical stress against slenderness ratio on logarithmic axes, for 10 mm steel rods " + l + " and " + (10 * l) +
      " mm long: the long rod is " + ratioText(m.ratio) + " weaker");
    read.innerHTML = rich(rodLine("Short rod", m.short) + " " + rodLine("Long rod", m.long) + " The long rod is " + ratioText(m.ratio) + " weaker.");
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the slider."); return; }
    var named = { hundred: "100 times", fewer: "fewer", more: "more" }[st.prediction];
    var verdict = (st.prediction === "fewer" ? "As you predicted, fewer: " : "You chose " + named + ". It is fewer: ") +
      "the 100 mm rod is a Johnson column and carries 27.0 kN, not Euler's 100 kN, so the long rod (1.00 kN) is 27 times weaker. ";
    var both = m.short.euler && m.long.euler, r = ratioRounded(m.ratio);
    if (both) {
      setFb(fb, st.prediction === "fewer", verdict + "Here both rods are Euler columns, so the load goes as 1/l²: exactly 100 times. That takes a short rod of at least 275 mm on this slider (l/k = 110, above 105).");
      st.found = true; api.save(); api.done();
    } else if (!m.long.euler) {
      setFb(fb, st.prediction === "fewer", verdict + "Here both rods are below the transition, near the yield strength: only " + r + " times apart. Slide until the long rod is exactly 100 times weaker.");
    } else {
      setFb(fb, st.prediction === "fewer", verdict + "Slide until the long rod is exactly 100 times weaker.");
    }
  }
  len.input.addEventListener("input", function () { st.l = parseInt(len.input.value, 10); api.save(); update(); });
  unlock(); update();
});

/* ================================================================ L38 */

var END_TEXT = {
  "pinned": "pinned at both ends",
  "fixed-pinned": "clamped at the bottom and pinned at the top",
  "fixed-fixed": "clamped at both ends",
  "fixed-free": "clamped at the bottom and free at the top"
};
var C_TEXT = { 1: "1", 1.2: "1.2", 0.25: "1/4", 2: "2", 4: "4" };
function cHint(ends, Cw) {
  if (ends === "pinned") return "C = 1.2 is the recommended value for a clamped end. Pinned ends keep C = 1.";
  if (ends === "fixed-free") return Cw === 1 ? "C = 1 is for two pinned ends. A free top lets the rod sway sideways: C = 1/4."
    : "C = 1.2 is for a clamped end whose other end is pinned or clamped. With a free top, C = 1/4.";
  if (Cw === 1) return "C = 1 treats the clamped end as a pin, the conservative choice when in doubt. Design here with the recommended C = 1.2.";
  return "C = " + Cw + " is the theoretical value, for a perfectly rigid clamp. No clamp is perfectly rigid: design with the recommended C = 1.2.";
}
/* A sketch of the rod with its ends: a clamp is a hatched block, a pin a
   triangle, a free end nothing at all. */
function drawProp(svg, q) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 230 330");
  var x = 92, top = 58, bot = 280;
  function clamp(y, below) {
    var y0 = below ? y : y - 18;
    svgEl("rect", { x: x - 34, y: y0, width: 68, height: 18, fill: "#e3e7ef", stroke: INK, "stroke-width": 2 }, svg);
    for (var i = 0; i < 6; i++) svgEl("line", { x1: x - 30 + 11 * i, y1: y0 + 18, x2: x - 22 + 11 * i, y2: y0, stroke: INK, "stroke-width": 1.2 }, svg);
  }
  function pin(y, below) {
    var s = below ? 1 : -1;
    svgEl("path", { d: "M" + x + " " + y + " l-15 " + (24 * s) + " h30 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
    svgEl("circle", { cx: x, cy: y, r: 4, fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
    svgEl("line", { x1: x - 22, y1: y + 26 * s, x2: x + 22, y2: y + 26 * s, stroke: INK, "stroke-width": 2 }, svg);
  }
  svgEl("line", { x1: x, y1: top, x2: x, y2: bot, stroke: BLUE, "stroke-width": 8, "stroke-linecap": "butt" }, svg);
  if (q.ends === "pinned") pin(bot, true); else clamp(bot, true);
  if (q.ends === "pinned" || q.ends === "fixed-pinned") pin(top, false);
  else if (q.ends === "fixed-fixed") clamp(top, false);
  // The load, down the axis at the top.
  var ay = q.ends === "fixed-free" ? top : top - 30;
  svgEl("line", { x1: x + (q.ends === "fixed-free" ? 0 : 30), y1: ay - 44, x2: x + (q.ends === "fixed-free" ? 0 : 30), y2: ay - 10, stroke: RED, "stroke-width": 4 }, svg);
  var axx = x + (q.ends === "fixed-free" ? 0 : 30);
  svgEl("path", { d: "M" + (axx - 7) + " " + (ay - 12) + " L" + axx + " " + ay + " L" + (axx + 7) + " " + (ay - 12) + " Z", fill: RED }, svg);
  svgText(svg, axx + 10, ay - 28, "P = " + q.P + " N", { fill: RED, "font-weight": 700 });
  // The length.
  svgEl("line", { x1: x + 52, y1: top, x2: x + 52, y2: bot, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: x + 46, y1: top, x2: x + 58, y2: top, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: x + 46, y1: bot, x2: x + 58, y2: bot, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgText(svg, x + 60, (top + bot) / 2 + 5, "l = " + q.l + " mm", { "font-size": 15 });
  var bottomName = q.ends === "pinned" ? "pinned" : "clamped";
  var topName = { "pinned": "pinned", "fixed-pinned": "pinned", "fixed-fixed": "clamped", "fixed-free": "free" }[q.ends];
  svgText(svg, x, 322, bottomName, { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  svgText(svg, x - 26, top + (q.ends === "fixed-free" ? 4 : -12), topName, { "text-anchor": "end", "font-size": 15, fill: MUTED });
}

Deck.piece("week14-l38-prop", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var wrap = el("div", { style: "display:flex;gap:16px;align-items:flex-start" });
  var svg = svgEl("svg", { role: "img" });
  svg.style.flex = "0 0 34%"; svg.style.maxHeight = "100%";
  var side = el("div", { style: "flex:1;display:flex;flex-direction:column;gap:10px;min-width:0" });
  var head = el("p", { "class": "read" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-d" }); lab.innerHTML = "Smallest diameter, <i>d</i> =";
  var inp = el("input", { id: api.id + "-d", type: "text", inputmode: "decimal", autocomplete: "off" });
  var unit = el("span", { "class": "read" }, "mm");
  var btn = el("button", { type: "button", "class": "primary" }, "Check");
  [lab, inp, unit, btn].forEach(function (n) { row.appendChild(n); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [head, row, fb].forEach(function (n) { side.appendChild(n); });
  wrap.appendChild(svg); wrap.appendChild(side);
  fig.appendChild(wrap);
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another rod");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  var sol = el("p", { "class": "read" }); sol.hidden = true;
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var Q;
  var HINT = {
    radius: "That is half the right size: a radius, or I = πd⁴/4. For a solid round of diameter d, I = πd⁴/64.",
    noFactor: "That rod buckles at exactly P: the factor of safety is left out. Size it for P_cr = n_d P = 3P.",
    GPa: "Check the units of E: with newtons and millimeters, E = 207 000 MPa (N/mm²), not 207."
  };
  function setup() {
    var p = api.problem();
    Q = prop(p);
    if (st.problem !== p) { st.problem = p; st.d = null; api.save(); }
    head.innerHTML = rich("Problem " + p + ": a solid round steel rod, " + Q.l + " mm long, " + END_TEXT[Q.ends] + ", carries P = " + Q.P +
      " N along its axis. E = 207 GPa. What diameter gives a buckling factor of safety of n_d = 3?");
    drawProp(svg, Q);
    svg.setAttribute("aria-label", "A steel rod " + Q.l + " mm long, " + END_TEXT[Q.ends] + ", loaded by " + Q.P + " N along its axis");
    inp.value = st.d ? st.d.text : "";
    setFb(fb, st.d ? st.d.ok : null, st.d ? st.d.fb : "");
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  btn.addEventListener("click", function () {
    var v = Deck.parseNumber(inp.value);
    var mk = Object.keys(Q.mistakes).map(function (k) {
      return { value: Q.mistakes[k], hint: HINT[k] || cHint(Q.ends, parseFloat(k.slice(1))), kind: k };
    });
    var r = Deck.classify(v, Q.d, mk, {
      units: "Off by a factor of 1000: give d in millimeters.",
      sign: "A diameter is positive.",
      generic: "Solve the Euler load for d: n_d P = Cπ²E(πd⁴/64)/l², with the design C for these ends."
    });
    var text = r.ok ? "Right: d = " + fmt(Q.d, 2) + " mm. Check the branch: l/k = 4l/d = " + fmt(Q.lk, 0) + ", above (l/k)_1 = " + fmt(Q.lk1, 0) +
      " for C = " + C_TEXT[Q.C] + " and S_y = 370 MPa, so Euler holds. Round up to the next stock size and recompute n." : r.hint;
    var first = !(st.d && st.d.ok);
    st.d = { text: inp.value, ok: r.ok, fb: text };
    if (r.ok && first) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb, r.ok, text);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    sol.innerHTML = rich("1. Required load: P_cr = n_d P = 3(" + Q.P + ") = " + Q.Pcr + " N. " +
      "2. Ends " + END_TEXT[Q.ends] + ": design C = " + C_TEXT[Q.C] + ". " +
      "3. d = (64 P_cr l²/(π³ C E))<sup>1/4</sup> = (64(" + Q.Pcr + ")(" + Q.l + ")²/(π³(" + C_TEXT[Q.C] + ")(207 000)))<sup>1/4</sup> = " + fmt(Q.d, 2) + " mm. " +
      "4. Branch: l/k = 4l/d = " + fmt(Q.lk, 0) + ", above (l/k)_1 = " + fmt(Q.lk1, 0) + ", so Euler holds. " +
      "5. The stress at the load is only " + fmt(Q.stress, 1) + " MPa: stiffness, not strength, sizes this rod.");
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
