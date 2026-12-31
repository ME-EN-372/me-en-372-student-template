/* Week 15 interactive pieces for the L39 presentation.

   The top half is pure arithmetic with no page access: the mesh study's
   numbers, copied from checks/ccx_l39_results.json (the CalculiX results the
   L39 figures are drawn from), and the seeded hand-check generator.
   checks/check_week15.py runs it under Node for every problem number, 0 to
   9999, and compares each result with its Python version in
   checks/week15_pieces_ref.py. The bottom half draws the pieces and wires
   them to ../../../assets/deck/deck.js, which saves their state in the
   browser.

   Units: N, mm and MPa (N/mm^2). */
(function (global) {
"use strict";

/* ================================================================ arithmetic */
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
var SALT = { handcheck: 0x4A2D39 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }
// True when every pair differs by at least pct percent of the larger.
function separated(values, pct) {
  for (var i = 0; i < values.length; i++) for (var j = i + 1; j < values.length; j++) {
    if (100 * Math.abs(values[i] - values[j]) < pct * Math.max(Math.abs(values[i]), Math.abs(values[j]))) return false;
  }
  return true;
}
// The deck's convergence measure: the change from a to b as a percentage of
// b, the value on the finer mesh.
function pct(a, b) { return Math.abs(b - a) / Math.abs(b) * 100; }

/* Piece: the mesh study. Six meshes, each halving the element size. The
   bracket (L39 Example 2) has a sharp inside corner and its whole back face
   held, with 1000 N on the tip; the strap (L39 Example 1, slide 5) is 40 mm
   wide with a 10 mm hole and carries 20 kN. Values exactly as CalculiX gave
   them; the slides round them. */
var MESH = {
  h: [4, 2, 1, 0.5, 0.25, 0.125],                               // bracket element size, mm
  bracketElements: [117, 468, 1872, 7488, 29952, 119808],
  corner: [217.25702367917336, 268.0049428813545, 367.84742583520955,
           503.48472885158094, 688.7973462758405, 942.2087534934283],   // peak von Mises at the corner, MPa
  tip: [0.40947433333333333, 0.41228116666666653, 0.4135756944444444,
        0.4141809722222222, 0.41446521527777774, 0.4145987986111111],   // tip deflection, mm
  strapElements: [16, 64, 256, 1024, 4096, 16384],
  hole: [314.039, 328.675, 325.43, 324.871, 324.818, 324.82],        // peak at the edge of the hole, MPa
  kt: [2.3552924999999996, 2.4650624999999997, 2.440725,
       2.4365324999999998, 2.4361349999999997, 2.4361499999999996]
};
/* Each mesh with its change from the one before, by the deck's measure. */
function meshStep(i) {
  var m = MESH;
  return {
    i: i, h: m.h[i], bracketElements: m.bracketElements[i], strapElements: m.strapElements[i],
    corner: m.corner[i], hole: m.hole[i], kt: m.kt[i], tip: m.tip[i],
    dCorner: i ? pct(m.corner[i - 1], m.corner[i]) : null,
    rCorner: i ? m.corner[i] / m.corner[i - 1] : null,
    dHole: i ? pct(m.hole[i - 1], m.hole[i]) : null,
    dTip: i ? pct(m.tip[i - 1], m.tip[i]) : null
  };
}

/* Piece: check the mesh by hand, as slide 9 does. A bracket held on its back
   face: an arm b thick and h deep, a load F at L from the wall, and a section
   x from the wall, at least one depth past the corner (the upright is as
   thick as the arm is deep) and one depth short of the load. The top fiber's
   bending stress is M c / I = F (L - x)(h/2) / (b h^3/12) = 6 F (L - x)/(b h^2).
   Each value is an exact integer divided by an exact integer, so JavaScript
   and Python round it the same way. */
function handCandidates(F, L, x, b, h) {
  var num = 6 * F * (L - x), den = b * h * h;
  return {
    right: num / den,
    swapI: num / (b * b * b),          // I = h b^3/12, with c = h/2
    swapBoth: num / (h * b * b),       // I = h b^3/12 and c = b/2
    full: 6 * F * L / den,             // M = F L, the whole arm
    fromWall: 6 * F * x / den,         // M = F x, the distance from the wall
    cDepth: 2 * num / den              // c = h instead of h/2
  };
}
var HAND_KINDS = ["swapI", "swapBoth", "full", "fromWall", "cDepth"];
function handcheck(p) {
  var r = stream(p, "handcheck");
  for (var tries = 1; tries < 200; tries++) {
    var F = pick(r, range(200, 2000, 50));
    var h = pick(r, [8, 10, 12, 14, 16]);
    var b = pick(r, [10, 12, 15, 18, 20, 24, 25, 30]);
    var L = pick(r, range(60, 200, 4));
    var x = pick(r, range(2 * h, L - h, 2));
    var c = handCandidates(F, L, x, b, h);
    var vals = [c.right, 1000 * c.right, c.right / 1000].concat(HAND_KINDS.map(function (k) { return c[k]; }));
    if (c.right >= 40 && c.right <= 160 && separated(vals, 4)) {
      var mistakes = {};
      HAND_KINDS.forEach(function (k) { mistakes[k] = c[k]; });
      return { problem: p, tries: tries, F: F, L: L, x: x, b: b, h: h,
               M: F * (L - x), I: b * h * h * h / 12, c: h / 2, sigma: c.right, mistakes: mistakes };
    }
  }
  throw new Error("handcheck: no problem for " + p);
}

var W15 = { mulberry32: mulberry32, stream: stream, pct: pct, MESH: MESH, meshStep: meshStep,
            handCandidates: handCandidates, handcheck: handcheck, HAND_KINDS: HAND_KINDS };
if (typeof module !== "undefined" && module.exports) module.exports = W15;
global.W15 = W15;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function fmt(v, d) { var s = (Math.abs(v) < 0.5 * Math.pow(10, -d) ? 0 : v).toFixed(d); return s.replace("-", "−"); }
// Whole numbers with a comma every three digits: 119808 -> "119,808".
function group(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
// The same with d decimals: 426.667 -> "426.7", 1250 -> "1,250".
function groupFixed(v, d) { var s = v.toFixed(d).split("."); return group(Number(s[0])) + (s[1] ? "." + s[1] : ""); }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
function text(parent, x, y, str, attrs) {
  var a = { x: x, y: y, "font-size": 15, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent); t.textContent = str; return t;
}
var INK = "#14203f", GRID = "#d8dde8", MUTED = "#687187", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6";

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
// Feedback and solutions are built only from this file's own text and numbers,
// never from what a student typed, so they may carry markup.
function setFb(node, ok, html) { node.innerHTML = html; node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }

/* ================================================================ L39 pieces */

/* Peak stress against the mesh: the sharp corner climbs, the hole settles. */
function drawMesh(svg, upto) {
  clear(svg);
  var X0 = 60, X1 = 372, Y0 = 200, Y1 = 32;
  var px = function (i) { return X0 + (X1 - X0) * i / 5; };
  var py = function (v) { return Y0 - (Y0 - Y1) * v / 1000; };
  [0, 250, 500, 750, 1000].forEach(function (v) {
    svgEl("line", { x1: X0, y1: py(v), x2: X1, y2: py(v), stroke: GRID, "stroke-width": v ? 1 : 1.6 }, svg);
    text(svg, X0 - 7, py(v) + 5, String(v), { "text-anchor": "end", fill: MUTED, "font-size": 14 });
  });
  text(svg, 4, 12, "peak (MPa)", { fill: MUTED, "font-size": 14 });
  MESH.h.forEach(function (h, i) {
    svgEl("line", { x1: px(i), y1: Y0, x2: px(i), y2: Y0 + 5, stroke: MUTED, "stroke-width": 1.4 }, svg);
    text(svg, px(i), Y0 + 21, String(h), { "text-anchor": "middle", fill: MUTED, "font-size": 14 });
  });
  text(svg, (X0 + X1) / 2, Y0 + 42, "mesh, by its element size in the bracket (mm)", { "text-anchor": "middle", fill: MUTED, "font-size": 14 });
  if (upto === null) {
    text(svg, (X0 + X1) / 2, py(560), "Choose an answer to run the mesh study.", { "text-anchor": "middle", fill: MUTED, "font-size": 15 });
    return;
  }
  svgEl("line", { x1: px(upto), y1: Y1 - 6, x2: px(upto), y2: Y0, stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "5 4" }, svg);
  var series = [[MESH.hole, BLUE, "edge of a hole", 1], [MESH.corner, RED, "sharp corner", 0]];
  var ends = [];
  series.forEach(function (s) {
    var d = "";
    for (var i = 0; i <= upto; i++) d += (i ? " L" : "M") + px(i).toFixed(1) + " " + py(s[0][i]).toFixed(1);
    svgEl("path", { d: d, fill: "none", stroke: s[1], "stroke-width": 3 }, svg);
    for (i = 0; i <= upto; i++) svgEl("circle", { cx: px(i), cy: py(s[0][i]), r: 5, fill: s[1] }, svg);
    ends.push({ y: py(s[0][upto]), v: s[0][upto], color: s[1], name: s[2], dec: s[3] });
  });
  // The two plots of the question: the left one is mesh 1, the right one mesh 5.
  text(svg, px(0) + 8, py(MESH.corner[0]) + 20, "left plot", { fill: RED, "font-size": 13 });
  if (upto >= 4) text(svg, px(4) - 8, py(MESH.corner[4]) - 10, "right plot", { fill: RED, "font-size": 13, "text-anchor": "end" });
  // Labels right of the plot, pushed apart when the two values are close.
  ends.sort(function (a, b) { return a.y - b.y; });
  if (ends[1].y - ends[0].y < 38) { var mid = (ends[0].y + ends[1].y) / 2; ends[0].y = mid - 19; ends[1].y = mid + 19; }
  ends.forEach(function (e) {
    text(svg, X1 + 12, e.y - 2, e.name, { fill: e.color, "font-size": 14 });
    text(svg, X1 + 12, e.y + 15, fmt(e.v, e.dec) + " MPa", { fill: e.color, "font-size": 14, "font-weight": 700 });
  });
}

Deck.piece("week15-l39-mesh", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), rd = api.slot("readout"), st = api.state;
  var svg = svgEl("svg", { viewBox: "0 0 520 250", role: "img",
    "aria-label": "Peak stress against the mesh, for the bracket's sharp corner and for the edge of the hole in the strap of slide 5" });
  fig.appendChild(svg);
  var pred = choiceGroup(api.id + "-pred", [["217", "217 MPa"], ["689", "689 MPa"], ["neither", "neither"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-m" }, "Mesh:");
  var slider = el("input", { id: api.id + "-m", type: "range", min: "0", max: "5", step: "1", value: String(st.mesh || 0),
                             "aria-describedby": api.id + "-out" });
  var out = el("output", { id: api.id + "-out", "for": api.id + "-m" });
  row.appendChild(lab); row.appendChild(slider); row.appendChild(out);
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [pred, row].forEach(function (n) { ctl.appendChild(n); });
  var where = el("p", { "class": "small" });
  var table = el("table", { "class": "meshread" });
  [table, where, fb].forEach(function (n) { rd.appendChild(n); });
  function unlock() { slider.disabled = !st.prediction; row.classList.toggle("locked", !st.prediction); }
  slider.addEventListener("input", function () { st.mesh = parseInt(slider.value, 10); api.save(); update(); });
  function cell(tr, html, cls) { var td = el("td", cls ? { "class": cls } : {}); td.innerHTML = html; tr.appendChild(td); }
  function change(d, dec) {
    if (d === null) return ["first mesh", ""];
    return [d < 0.01 ? "under 0.01 %" : fmt(d, dec) + " %", d < 2 ? "ok" : "no"];
  }
  function update() {
    var i = parseInt(slider.value, 10), m = meshStep(i);
    out.textContent = (i + 1) + " of 6, " + m.h + " mm";
    drawMesh(svg, st.prediction ? i : null);
    clear(table);
    if (!st.prediction) {
      table.hidden = true; where.textContent = "";
      setFb(fb, null, "Choose an answer to unlock the mesh study.");
      return;
    }
    table.hidden = false;
    var head = el("tr");
    ["", "Mesh " + (i + 1), "Change"].forEach(function (t) { head.appendChild(el("th", {}, t)); });
    table.appendChild(head);
    [["Corner peak", fmt(m.corner, 0) + " MPa", change(m.dCorner, 1)],
     ["Hole peak", fmt(m.hole, 1) + " MPa", change(m.dHole, 2)],
     ["Tip deflection", fmt(m.tip, 4) + " mm", change(m.dTip, 2)]].forEach(function (r) {
      var tr = el("tr"); cell(tr, r[0]); cell(tr, r[1]); cell(tr, r[2][0], r[2][1]); table.appendChild(tr);
    });
    where.textContent = "Change from the mesh before, by the 2 percent rule; green is under 2 percent. Elements: " +
      group(m.bracketElements) + " in the bracket, " + group(m.strapElements) + " in the strap with the hole (slide 5).";
    if (i < 5) {
      setFb(fb, null, i === 4 ? "This is the right-hand plot's mesh, 689 MPa at the corner. Halve the element size once more."
                              : "Keep halving the element size, to the finest mesh, 0.125 mm.");
      return;
    }
    var p = st.prediction, right = p === "neither";
    var lead = right ? "As you chose: neither. " : p === "689" ? "You chose 689 MPa. " : "You chose 217 MPa, the coarsest reading. ";
    setFb(fb, right, lead + "The corner's peak climbs on every mesh, to 942 MPa, about 1.37 times per halving on the fine meshes: " +
      "neither plot's peak is a result. The hole's edge settles at 324.8 MPa, and the tip deflection at 0.4146 mm.");
    api.done();
  }
  unlock(); update();
});

/* Your own bracket: the bending stress a mesh should report at a section. */
function drawBracket(svg, P) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 520 250");
  var X0 = 52, span = 318, s = span / P.L;
  var d = Math.max(16, Math.min(40, P.h * s)), top = 78, foot = 238, tip = X0 + span;
  for (var y = top + 8; y < foot; y += 22) svgEl("line", { x1: X0 - 14, y1: y + 10, x2: X0, y2: y, stroke: "#8a8f9c", "stroke-width": 2 }, svg);
  svgEl("path", { d: "M" + X0 + " " + top + " H" + tip + " V" + (top + d) + " H" + (X0 + d) + " V" + foot + " H" + X0 + " Z",
                  fill: "#dfe7f0", stroke: INK, "stroke-width": 2.5 }, svg);
  svgEl("line", { x1: X0, y1: top - 6, x2: X0, y2: foot, stroke: INK, "stroke-width": 4 }, svg);
  // The load at the arm's end.
  svgEl("line", { x1: tip - 6, y1: 8, x2: tip - 6, y2: top - 12, stroke: RED, "stroke-width": 4 }, svg);
  svgEl("path", { d: "M" + (tip - 14) + " " + (top - 16) + " L" + (tip - 6) + " " + (top - 2) + " L" + (tip + 2) + " " + (top - 16) + " Z", fill: RED }, svg);
  text(svg, tip - 16, 26, "F = " + group(P.F) + " N", { fill: RED, "text-anchor": "end", "font-size": 16 });
  // L from the wall to the load, above the arm.
  var yL = 50;
  svgEl("line", { x1: X0, y1: yL, x2: tip - 6, y2: yL, stroke: MUTED, "stroke-width": 1.5 }, svg);
  [X0, tip - 6].forEach(function (x) { svgEl("line", { x1: x, y1: yL - 6, x2: x, y2: yL + 6, stroke: MUTED, "stroke-width": 1.5 }, svg); });
  text(svg, X0 + 8, yL - 7, "L = " + P.L + " mm", { fill: MUTED, "font-size": 15 });
  // The section, x from the wall, and its dimension below the arm.
  var xs = X0 + P.x * s, yx = top + d + 26;
  svgEl("line", { x1: xs, y1: top - 14, x2: xs, y2: top + d + 14, stroke: VIOLET, "stroke-width": 3, "stroke-dasharray": "7 5" }, svg);
  svgEl("line", { x1: X0, y1: yx, x2: xs, y2: yx, stroke: MUTED, "stroke-width": 1.5 }, svg);
  [X0, xs].forEach(function (x) { svgEl("line", { x1: x, y1: yx - 6, x2: x, y2: yx + 6, stroke: MUTED, "stroke-width": 1.5 }, svg); });
  text(svg, xs + 6, yx + 5, "x = " + P.x + " mm", { fill: VIOLET, "font-size": 15 });
  // The arm's cross section at the cut, b thick and h deep.
  var k = 62 / Math.max(P.b, P.h), bw = P.b * k, hh = P.h * k, cx = 452, cy = 172;
  text(svg, cx, cy - hh / 2 - 12, "the section", { fill: MUTED, "text-anchor": "middle", "font-size": 14 });
  svgEl("rect", { x: cx - bw / 2, y: cy - hh / 2, width: bw, height: hh, fill: "#dfe7f0", stroke: VIOLET, "stroke-width": 2.5 }, svg);
  text(svg, cx, cy + hh / 2 + 18, "b = " + P.b + " mm", { "text-anchor": "middle", "font-size": 14 });
  text(svg, cx - bw / 2 - 6, cy + 5, "h = " + P.h + " mm", { "text-anchor": "end", "font-size": 14 });
}

Deck.piece("week15-l39-handcheck", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "Sketch of the bracket: the arm, the load F at its end L from the wall, the section x from the wall, and the arm's cross section, b thick and h deep" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-s" }, "Bending stress at the top fiber, σ =");
  var inp = el("input", { id: api.id + "-s", type: "text", inputmode: "decimal", autocomplete: "off" });
  var unit = el("span", { "class": "read" }, "MPa");
  var btn = el("button", { type: "button", "class": "primary" }, "Check");
  [lab, inp, unit, btn].forEach(function (n) { row.appendChild(n); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another bracket");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  [head, svg, row, fb, sol].forEach(function (n) { fig.appendChild(n); });
  ctl.appendChild(foot);
  var P;
  var SWAP = "Check I. The load bends the arm through its depth h, so I = b h³/12, with h cubed, and c = h/2.";
  var HINT = {
    swapI: SWAP,
    swapBoth: SWAP,
    full: "That uses the whole arm, L. The moment at the section is F times the distance from the section to the load, L − x.",
    fromWall: "That uses the distance from the wall, x. The moment at the section is F times the distance from the section to the load, L − x.",
    cDepth: "Check c: it runs from the neutral axis, at mid-depth, to the top fiber, so c = h/2."
  };
  function setup() {
    var p = api.problem();
    P = handcheck(p);
    if (st.problem !== p) { st.problem = p; st.answer = null; st.tries = 0; api.save(); }
    head.textContent = "Problem " + p + ": a steel bracket, its back face held by the wall. " +
      "The arm is b = " + P.b + " mm thick and h = " + P.h + " mm deep, and F = " + group(P.F) + " N acts down on its end, L = " + P.L +
      " mm from the wall. What bending stress should the mesh report at the top fiber of the section x = " + P.x + " mm from the wall?";
    drawBracket(svg, P);
    svg.style.flex = "none";
    inp.value = st.answer ? st.answer.text : "";
    setFb(fb, st.answer ? st.answer.ok : null, st.answer ? st.answer.fb : "");
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  btn.addEventListener("click", function () {
    var v = Deck.parseNumber(inp.value);
    var mk = W15.HAND_KINDS.map(function (k) { return { value: P.mistakes[k], hint: HINT[k], kind: k }; });
    var r = Deck.classify(v, P.sigma, mk, {
      units: "Off by a factor of 1000: with N and mm, M c / I comes out in N/mm², which is MPa.",
      sign: "The arm hogs, so its top fiber is in tension: give the stress there as a positive number.",
      generic: "Cut the arm at the section and keep the piece out to the load: M = F(L − x). Then σ = M c / I, with c = h/2 and I = b h³/12."
    });
    var msg = r.ok ? "Right: σ = " + fmt(P.sigma, 1) + " MPa, tension at the top fiber. A mesh that reports this at the section passes the hand check." : r.hint;
    var first = !(st.answer && st.answer.ok);
    st.answer = { text: inp.value, ok: r.ok, fb: msg }; st.tries = (st.tries || 0) + 1;
    if (r.ok && first) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb, r.ok, msg);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    sol.innerHTML = "<p>1. The moment at the section, from the piece out to the load: M = F(L − x) = " + group(P.F) + "(" + P.L + " − " + P.x +
      ") = " + group(P.M) + " N·mm.</p>" +
      "<p>2. I = b h³/12 = " + P.b + "(" + P.h + ")³/12 = " + groupFixed(P.I, P.I % 1 ? 1 : 0) +
      " mm⁴, and c = h/2 = " + fmt(P.c, P.c % 1 ? 1 : 0) + " mm.</p>" +
      "<p>3. σ = M c / I = " + group(P.M) + "(" + fmt(P.c, P.c % 1 ? 1 : 0) + ")/" + groupFixed(P.I, P.I % 1 ? 1 : 0) + " = " +
      fmt(P.sigma, 1) + " MPa, tension at the top fiber. N and mm give N/mm², which is MPa.</p>";
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
