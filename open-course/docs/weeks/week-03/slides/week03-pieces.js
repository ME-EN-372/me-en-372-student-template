/* Week 3 interactive pieces for the L5 presentation.

   The top half is pure arithmetic with no page access: the seeded bar
   generator and the ruler's section moduli. checks/check_week03_pieces.py
   runs it under Node for every problem number, 0 to 9999, and compares each
   result with its own Python version, week03_pieces_ref.py. The bottom half
   draws the pieces and wires them to ../../../assets/deck/deck.js, which
   saves their state in the browser.

   Units: moment in N m (times 1000 to N mm), lengths in mm, stress in MPa.
   For a rectangle b wide and h deep in the direction of the load,
   Z = bh^2/6 and sigma_max = M/Z (Shigley Section 3-10). */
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
var SALT = { bar: 0xBA25 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }
// True when every pair differs by at least pct percent of the larger.
function separated(vals, pct) {
  for (var i = 0; i < vals.length; i++) for (var j = i + 1; j < vals.length; j++) {
    if (100 * Math.abs(vals[i] - vals[j]) < pct * Math.max(Math.abs(vals[i]), Math.abs(vals[j]))) return false;
  }
  return true;
}

/* Peak bending stress of a rectangle, M in N m, b and h in mm, in MPa. */
function bending(M, b, h) { return 6 * M * 1000 / (b * h * h); }

/* Piece: your own bar. A width, a depth, the size of the moment at the
   critical section, and how the bar is held and loaded. Redrawn until the
   stress lies between 20 and 200 MPa and every wrong answer a hint names is
   at least 3 percent clear of the right one and of each other. */
function bar(p) {
  var r = stream(p, "bar");
  for (var tries = 1; tries < 200; tries++) {
    var b = pick(r, range(10, 60, 5));
    var h = pick(r, range(20, 120, 5));
    var M = pick(r, range(100, 4000, 50));
    var held = pick(r, ["cantilever", "simple"]);
    var s = bending(M, b, h);
    var mistakes = {
      swap: 6 * M * 1000 / (h * b * b),  // width and depth swapped
      ch: 2 * s,                         // c taken as h instead of h/2
      no6: s / 6,                        // Z taken as bh^2
      base: s / 4,                       // I = bh^3/3, about the bottom edge
      nmm: s / 1000,                     // M left in N m with mm
      pa: s * 1000000                    // the answer in pascals
    };
    if (s >= 20 && s <= 200 && separated([s].concat(values(mistakes)), 3)) {
      return { problem: p, tries: tries, b: b, h: h, M: M, held: held, sigma: s,
               tension: held === "cantilever" ? "top" : "bottom", mistakes: mistakes };
    }
  }
  throw new Error("bar: no problem for " + p);
}

/* Piece: the ruler, w wide and t thick. Flat it bends about its thin
   direction, on edge about its wide one; the stress ratio is w/t. */
function ruler(w, t) {
  var flat = w * t * t / 6, edge = t * w * w / 6;
  return { flat: flat, edge: edge, ratio: edge / flat, Iratio: (t * w * w * w / 12) / (w * t * t * t / 12) };
}

var W3 = { mulberry32: mulberry32, stream: stream, bending: bending, bar: bar, ruler: ruler, separated: separated };
if (typeof module !== "undefined" && module.exports) module.exports = W3;
global.W3 = W3;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
function svgText(parent, x, y, text, attrs) {
  var a = { x: x, y: y, "font-size": 17, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent);
  t.textContent = text;
  return t;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function fmt(v, d) { var s = (Math.abs(v) < 0.5 * Math.pow(10, -d) ? 0 : v).toFixed(d); return s.replace("-", "−"); }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
var INK = "#14203f", GRID = "#b9bfcc", RED = "#b84f32", BLUE = "#166487", MUTED = "#687187", WOOD = "#e8d9b8";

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
function setFb(node, ok, text) { node.textContent = text; node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function arrow(g, x1, y1, x2, y2, color, width) {
  var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
  if (L < 1) return;
  var ux = dx / L, uy = dy / L, hl = Math.min(11, 0.6 * L), hw = 6;
  var bx = x2 - ux * hl, by = y2 - uy * hl;
  svgEl("line", { x1: x1.toFixed(1), y1: y1.toFixed(1), x2: bx.toFixed(1), y2: by.toFixed(1), stroke: color, "stroke-width": width || 3.5 }, g);
  svgEl("path", { d: "M" + x2.toFixed(1) + " " + y2.toFixed(1) + " L" + (bx - uy * hw).toFixed(1) + " " + (by + ux * hw).toFixed(1) +
    " L" + (bx + uy * hw).toFixed(1) + " " + (by - ux * hw).toFixed(1) + " Z", fill: color }, g);
}
/* A rectangular section w wide and d deep (pixels) centered at (cx, cy),
   with its neutral axis and, when sTop is given, the bending stress across
   its depth drawn to the right: sTop pixels at the top fiber, positive for
   tension (red), negative for compression (blue). */
function section(g, cx, cy, w, d, sTop, px0) {
  svgEl("rect", { x: (cx - w / 2).toFixed(1), y: (cy - d / 2).toFixed(1), width: w.toFixed(1), height: d.toFixed(1),
                  fill: WOOD, stroke: INK, "stroke-width": 2.5 }, g);
  svgEl("line", { x1: (cx - w / 2 - 12).toFixed(1), y1: cy, x2: (px0 + 8).toFixed(1), y2: cy, stroke: GRID, "stroke-width": 1.5, "stroke-dasharray": "6 5" }, g);
  if (sTop === null || sTop === undefined) return;
  var top = cy - d / 2, bot = cy + d / 2;
  svgEl("line", { x1: px0, y1: top.toFixed(1), x2: px0, y2: bot.toFixed(1), stroke: INK, "stroke-width": 2 }, g);
  var ct = sTop > 0 ? RED : BLUE, cb = sTop > 0 ? BLUE : RED;
  svgEl("polygon", { points: px0 + "," + cy + " " + px0 + "," + top.toFixed(1) + " " + (px0 + sTop).toFixed(1) + "," + top.toFixed(1),
                     fill: ct, "fill-opacity": 0.22, stroke: ct, "stroke-width": 2 }, g);
  svgEl("polygon", { points: px0 + "," + cy + " " + px0 + "," + bot.toFixed(1) + " " + (px0 - sTop).toFixed(1) + "," + bot.toFixed(1),
                     fill: cb, "fill-opacity": 0.22, stroke: cb, "stroke-width": 2 }, g);
}

/* ================================================================ L5 pieces */

/* The ruler, flat and on edge: choose the ratio, then size your own ruler. */
Deck.piece("week03-l5-ruler", function (api) {
  var fig = api.slot("figure"), st = api.state;
  var svg = svgEl("svg", { viewBox: "0 0 560 300", role: "img", "aria-label": "The ruler's cross section flat and on edge, drawn to scale, each with its bending stress for the same moment" });
  var read = el("p", { "class": "read" });
  var ask = el("p", { "class": "read" }, "On edge, for the same moment, the peak stress is:");
  var pred = choiceGroup(api.id + "-pred", [["1", "the same"], ["3", "3 times lower"], ["10", "10 times lower"], ["100", "100 times lower"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var sliders = el("div", { "class": "controls" });
  function sliderRow(label, id, min, max, step, value, unit) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }, label);
    var inp = el("input", { id: id, type: "range", min: String(min), max: String(max), step: String(step), value: String(value) });
    var out = el("output", { "for": id });
    row.appendChild(lab); row.appendChild(inp); row.appendChild(out);
    sliders.appendChild(row);
    return { inp: inp, out: out, unit: unit };
  }
  var wS = sliderRow("Width of your ruler:", api.id + "-w", 20, 40, 1, st.w || 30, "mm");
  var tS = sliderRow("Thickness:", api.id + "-t", 1, 5, 0.5, st.t || 3, "mm");
  [svg, read, ask, pred, fb, sliders].forEach(function (n) { fig.appendChild(n); });
  var VERDICT = {
    "1": "You chose the same. Z = bh²/6 squares the depth in the direction of the load: 3 mm flat, 30 mm on edge.",
    "3": "You chose 3 times. Z = bh²/6 squares the depth in the direction of the load and takes the width once: 3(30)²/6 against 30(3)²/6.",
    "10": "As you predicted: 10 times lower.",
    "100": "You chose 100 times: that is the ratio of I = bh³/12, which sets how far the ruler bends. The stress goes with Z = I/c, and c grows 10 times too."
  };
  function unlock() { lock(sliders, !st.prediction); }
  function update() {
    var w = parseFloat(wS.inp.value), t = parseFloat(tS.inp.value), R = ruler(w, t);
    wS.out.textContent = fmt(w, 0) + " mm"; tS.out.textContent = fmt(t, 1) + " mm";
    clear(svg);
    var S = 3.6, show = !!st.prediction;          // pixels per mm
    // Flat: w wide, t deep. On edge: t wide, w deep. The same moment on both,
    // pushing down, so the top is in compression and the bottom in tension.
    var sF = 80, sE = sF / R.ratio;              // top-fiber stress in pixels
    svgText(svg, 20, 30, show ? "Flat: Z = " + fmt(R.flat, 1) + " mm³" : "Flat", { "font-size": 18, "font-weight": 700 });
    section(svg, 92, 125, w * S, t * S, show ? -sF : null, 250);
    svgText(svg, 340, 30, show ? "On edge: Z = " + fmt(R.edge, 0) + " mm³" : "On edge", { "font-size": 18, "font-weight": 700 });
    section(svg, 420, 160, t * S, w * S, show ? -sE : null, 470);
    svgText(svg, 92, 125 + t * S / 2 + 26, fmt(w, 0) + " by " + fmt(t, 1) + " mm", { "text-anchor": "middle", "font-size": 15, fill: MUTED });
    svgText(svg, 420, 160 + w * S / 2 + 22, fmt(t, 1) + " by " + fmt(w, 0) + " mm", { "text-anchor": "middle", "font-size": 15, fill: MUTED });
    arrow(svg, 92, 70, 92, 104, RED, 3); arrow(svg, 420, 44, 420, 74, RED, 3);
    svgText(svg, 102, 84, "load", { "font-size": 15, fill: RED });
    if (show) {
      svgText(svg, 250 + sF + 6, 125 + t * S / 2 + 5, "σ", { "font-size": 18, fill: RED });
      svgText(svg, 470 + sE + 6, 160 + w * S / 2 + 5, "σ/" + fmt(R.ratio, 1), { "font-size": 18, fill: RED });
      read.textContent = "Flat, Z = wt²/6 = " + fmt(R.flat, 1) + " mm³. On edge, Z = tw²/6 = " + fmt(R.edge, 0) +
        " mm³. For the same moment the stress on edge is " + fmt(R.ratio, 1) + " times lower: the width over the thickness.";
    } else {
      read.textContent = "Choose an answer to see the stresses.";
    }
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the stresses and the sliders."); return; }
    var right = st.prediction === "10";
    setFb(fb, right, VERDICT[st.prediction] + " For the 30 by 3 mm ruler, Z is 45 mm³ flat and 450 mm³ on edge. Now set the sliders to your own ruler.");
    api.done();
  }
  [wS, tS].forEach(function (s) {
    s.inp.addEventListener("input", function () { st.w = parseFloat(wS.inp.value); st.t = parseFloat(tS.inp.value); api.save(); update(); });
  });
  unlock(); update();
});

/* Your own bar: the peak bending stress and the face in tension, checked
   with a hint aimed at the mistake. */
Deck.piece("week03-l5-bar", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { viewBox: "0 0 520 250", role: "img", "aria-label": "The bar held as a cantilever or on two supports with its load, beside its cross section drawn to scale" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-s" }); lab.innerHTML = "Peak bending stress, σ<sub>max</sub> =";
  var inp = el("input", { id: api.id + "-s", type: "text", inputmode: "decimal", autocomplete: "off" });
  var unit = el("span", { "class": "read" }, "MPa");
  [lab, inp, unit].forEach(function (n) { row.appendChild(n); });
  var faceRow = el("div", { "class": "row" });
  var faceLab = el("label", { "for": api.id + "-face" }, "Tension on the:");
  var face = el("select", { id: api.id + "-face" });
  [["", "choose a face"], ["top", "top face"], ["bottom", "bottom face"]].forEach(function (o) { face.appendChild(el("option", { value: o[0] }, o[1])); });
  var btn = el("button", { type: "button", "class": "primary" }, "Check");
  [faceLab, face, btn].forEach(function (n) { faceRow.appendChild(n); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another bar");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  var sol = el("p", { "class": "read" }); sol.hidden = true;
  [head, svg, row, faceRow, fb].forEach(function (n) { fig.appendChild(n); });
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var HINT = {
    swap: "That puts the width where the depth goes. In Z = bh²/6, h is the depth in the direction of the load, and it is squared: the ruler on edge.",
    ch: "Twice the answer: c is the distance from the neutral axis to the farthest fiber, h/2, not h.",
    no6: "Missing the 6: Z = bh²/6 for a rectangle.",
    base: "A quarter of the answer: I = bh³/3 is about the bottom edge. Bending is about the neutral axis through the centroid, where I = bh³/12.",
    nmm: "Off by 1000: M is in N·m and b and h in mm. Convert M to N·mm (times 1000) so the stress comes out in MPa.",
    pa: "That is in pascals. Give the stress in MPa: 1 MPa = 10⁶ Pa."
  };
  var HELD = {
    cantilever: { text: "a cantilever, clamped at one end and pushed down at its free tip", why: "A cantilever pushed down at its tip hogs, so its top is in tension." },
    simple: { text: "on two supports, pushed down at midspan", why: "A beam on two supports pushed down between them sags, so its bottom is in tension." }
  };
  function draw(done) {
    clear(svg);
    // The bar from the side, with its supports and the load.
    var X0 = 30, X1 = 230, Y = 110;
    svgEl("rect", { x: X0, y: Y - 9, width: X1 - X0, height: 18, fill: WOOD, stroke: INK, "stroke-width": 2 }, svg);
    if (P.held === "cantilever") {
      svgEl("rect", { x: X0 - 16, y: Y - 50, width: 16, height: 100, fill: "#d8dde8", stroke: INK, "stroke-width": 2 }, svg);
      arrow(svg, X1 - 6, Y - 64, X1 - 6, Y - 12, RED, 4);
    } else {
      svgEl("path", { d: "M" + (X0 + 10) + " " + (Y + 9) + " l-11 19 h22 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
      svgEl("path", { d: "M" + (X1 - 10) + " " + (Y + 9) + " l-11 15 h22 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
      svgEl("circle", { cx: X1 - 16, cy: Y + 28, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.6 }, svg);
      svgEl("circle", { cx: X1 - 4, cy: Y + 28, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.6 }, svg);
      arrow(svg, (X0 + X1) / 2, Y - 64, (X0 + X1) / 2, Y - 12, RED, 4);
    }
    svgText(svg, (X0 + X1) / 2, Y + 64, "|M| = " + P.M + " N·m at the critical section", { "text-anchor": "middle", "font-size": 15, fill: MUTED });
    // The cross section to scale, with b and h.
    var S = Math.min(1.4, 150 / Math.max(P.b, P.h)), w = P.b * S, d = P.h * S, cx = 375, cy = 118;
    var sTop = done ? (P.tension === "top" ? 45 : -45) : null;
    section(svg, cx, cy, w, d, sTop, 470);
    svgText(svg, cx, cy + d / 2 + 22, "b = " + P.b + " mm", { "text-anchor": "middle", "font-size": 16 });
    svgText(svg, cx - w / 2 - 8, cy - 10, "h = " + P.h + " mm", { "text-anchor": "end", "font-size": 16 });
    if (done) {
      var yT = P.tension === "top" ? cy - d / 2 - 8 : cy + d / 2 + 20;
      svgText(svg, 515, yT, "tension, " + fmt(P.sigma, 1) + " MPa", { "font-size": 15, fill: RED, "text-anchor": "end" });
    }
  }
  function setup() {
    var p = api.problem();
    P = bar(p);
    if (st.problem !== p) { st.problem = p; st.ans = null; st.face = ""; st.tries = 0; api.save(); }
    head.textContent = "Problem " + p + ": a steel bar " + P.b + " mm wide and " + P.h + " mm deep, the depth in the direction of the load, is " +
      HELD[P.held].text + ". At the critical section the bending moment has a size of " + P.M + " N·m.";
    inp.value = st.ans ? st.ans.text : ""; face.value = st.face || "";
    setFb(fb, st.ans ? st.ans.ok : null, st.ans ? st.ans.fb : "");
    draw(!!(st.ans && st.ans.ok));
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  btn.addEventListener("click", function () {
    var v = Deck.parseNumber(inp.value);
    var mk = Object.keys(P.mistakes).map(function (k) { return { value: P.mistakes[k], hint: HINT[k], kind: k }; });
    var r = Deck.classify(v, P.sigma, mk, {
      units: "Off by a factor of 1000: give the stress in MPa, with M in N·mm and b and h in mm.",
      sign: "Give the size of the stress; the face answers which side is in tension.",
      generic: "Find Z for the rectangle, with h the depth in the direction of the load, then divide M by it. M in N·mm with b and h in mm gives MPa."
    });
    var text;
    if (!r.ok) text = r.hint;
    else if (!face.value) text = "The size is right. Now choose the face in tension.";
    else if (face.value === P.tension) text = "Right: σmax = " + fmt(P.sigma, 1) + " MPa, in tension on the " + P.tension + " face and in compression on the other. " + HELD[P.held].why;
    else text = "The size is right, the face is not. " + HELD[P.held].why;
    var ok = r.ok && face.value === P.tension;
    var first = !(st.ans && st.ans.ok);
    st.ans = { text: inp.value, ok: ok, fb: text }; st.face = face.value; st.tries = (st.tries || 0) + 1;
    if (ok && first) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb, ok, text);
    draw(ok);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    var Z = P.b * P.h * P.h / 6;
    sol.textContent = "Z = bh²/6 = " + P.b + "(" + P.h + ")²/6 = " + fmt(Z, 0) + " mm³, with h the depth in the direction of the load. " +
      "σmax = M/Z = " + P.M + " × 1000 N·mm / " + fmt(Z, 0) + " mm³ = " + fmt(P.sigma, 1) + " MPa. " + HELD[P.held].why;
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
