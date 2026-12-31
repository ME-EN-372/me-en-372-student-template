/* Week 10 interactive pieces for the L27 presentation.

   The top half is pure arithmetic with no page access: the seeded problem
   generator and the soda can's stresses. checks/check_week10_pieces.py runs
   it under Node for every problem number, 0 to 9999, and compares each
   result with its own Python version, checks/week10_pieces_ref.py. The
   bottom half draws the pieces and wires them to ../../../assets/deck/deck.js,
   which saves their state in the browser.

   Units: pressure in bar (the pipe) or kPa (the can), lengths in mm,
   stresses in MPa. The thin-wall stresses as the deck writes them:
   sigma_t = p d_i / (2t) and sigma_l = p d_i / (4t). */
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
var SALT = { pipe: 0x9A1E27 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }

/* Piece: your own steam line. Welded steel pipe with inside diameter d (mm),
   wall t (mm) and pressure in bar (1 bar = 0.1 MPa). Thin by the deck's rule,
   r_i/t >= 10, so d >= 20 t; and d <= 48 t, so that the peak hoop stress
   p (d_i + t)/(2t) stays more than 2 percent above the average and its hint
   can never be taken for the right answer. Every drawn value is exact in
   binary: whole millimeters and bar, half millimeters of wall. */
var D_MM = range(100, 400, 25);
var T_MM = range(4, 12, 0.5);
var P_BAR = range(10, 60, 1);
function pipe(p) {
  var r = stream(p, "pipe");
  for (var tries = 1; tries < 200; tries++) {
    var d = pick(r, D_MM), t = pick(r, T_MM), bar = pick(r, P_BAR);
    var seam = pick(r, ["long", "girth"]);
    if (d < 20 * t || d > 48 * t) continue;
    var st = bar * d / (20 * t);          // (bar / 10) d / (2 t), MPa
    var sl = bar * d / (40 * t);          // (bar / 10) d / (4 t), MPa
    return {
      problem: p, tries: tries, d: d, t: t, bar: bar, seam: seam,
      p: bar / 10, rt: d / (2 * t), st: st, sl: sl,
      seamStress: seam === "long" ? st : sl,
      // Wrong hoop stresses the hints name: half (the longitudinal formula, or
      // the radius where the diameter goes), double (the diameter in p r_i/t),
      // bar left unconverted, bar divided by 100, and the peak formula.
      mistakesT: { half: st / 2, double: 2 * st, noconv: 10 * st, conv100: st / 10,
                   peak: bar * (d + t) / (20 * t) },
      mistakesSeam: { other: seam === "long" ? sl : st }
    };
  }
  throw new Error("pipe: no problem for " + p);
}

/* Piece: the soda can of slide 6. Pressure in kPa and wall in hundredths of
   a millimeter, as the sliders set them; d_i = 66 mm. Returns MPa. */
var CAN_D = 66;
function can(pKpa, tHund) {
  var st = pKpa * CAN_D / (20 * tHund);   // (pKpa / 1000) 66 / (2 tHund / 100)
  return { p: pKpa / 1000, t: tHund / 100, st: st, sl: st / 2, dt: 100 * CAN_D / tHund,
           psi: pKpa * 0.1450377 };
}

var W10 = { mulberry32: mulberry32, stream: stream, pipe: pipe, can: can, CAN_D: CAN_D };
if (typeof module !== "undefined" && module.exports) module.exports = W10;
global.W10 = W10;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
var INK = "#14203f", GRID = "#b9bfcc", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6", MUTED = "#687187";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
function svgText(parent, x, y, text, attrs) {
  var a = { x: x, y: y, "font-size": 16, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent);
  // "σ_t = 40.6 MPa": the letter after an underscore is drawn as a subscript.
  String(text).split(/(σ_[tl])/).forEach(function (part) {
    if (/^σ_[tl]$/.test(part)) {
      t.appendChild(document.createTextNode("σ"));
      var sub = svgEl("tspan", { "baseline-shift": "sub", "font-size": "75%" }, t);
      sub.textContent = part.charAt(2);
      svgEl("tspan", { "baseline-shift": "baseline" }, t);
    } else if (part) {
      t.appendChild(document.createTextNode(part));
    }
  });
  return t;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
// Three significant figures, whole numbers as they are; a true minus sign.
function sig(v) {
  var a = Math.abs(v), s;
  if (Math.abs(v - Math.round(v)) < 1e-9 && a < 10000) s = String(Math.round(v));
  else s = v.toFixed(a >= 100 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : 3);
  return s.replace("-", "−");
}
function mm(v) { return v % 1 === 0 ? String(v) : v.toFixed(1); }
// Feedback and solutions are built only from this file's own text and
// numbers, never from what a student typed, so they may carry markup.
function rich(text) { return String(text).replace(/(σ|\b[dr])_([tli])\b/g, "$1<sub>$2</sub>"); }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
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
function arrow(parent, x1, y1, x2, y2, color) {
  // A tension arrow from (x1, y1) out to its head at (x2, y2).
  var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / L, uy = dy / L;
  svgEl("line", { x1: x1, y1: y1, x2: x2 - 9 * ux, y2: y2 - 9 * uy, stroke: color, "stroke-width": 4 }, parent);
  svgEl("path", { d: "M" + x2 + " " + y2 + " L" + (x2 - 12 * ux - 6 * uy) + " " + (y2 - 12 * uy + 6 * ux) +
                     " L" + (x2 - 12 * ux + 6 * uy) + " " + (y2 - 12 * uy - 6 * ux) + " Z", fill: color }, parent);
}

/* The steam line: a length of pipe in side view, its lengthwise seam and a
   girth weld, the weld asked about in red. Once solved, arrows pull that weld
   apart, labeled with the stress across it. */
function drawPipe(svg, P, solved) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 520 224");
  var asked = P.seam;
  svgEl("rect", { x: 70, y: 50, width: 400, height: 110, fill: "#e3e7ef", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("path", { d: "M470 50 A20 55 0 0 1 470 160", fill: "none", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("ellipse", { cx: 70, cy: 105, rx: 20, ry: 55, fill: "#c9d3e0", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("ellipse", { cx: 70, cy: 105, rx: 15, ry: 44, fill: "#fff", stroke: INK, "stroke-width": 1.5 }, svg);
  var seamOn = asked === "long", girthOn = asked === "girth";
  svgEl("line", { x1: 88, y1: 76, x2: 470, y2: 76, stroke: seamOn ? RED : MUTED, "stroke-width": seamOn ? 5 : 2.5,
                  "stroke-dasharray": "9 5" }, svg);
  svgEl("path", { d: "M300 50 A20 55 0 0 1 300 160", fill: "none", stroke: girthOn ? RED : MUTED,
                  "stroke-width": girthOn ? 5 : 2.5, "stroke-dasharray": "9 5" }, svg);
  // Above the pipe when it is the weld asked about; below it otherwise, clear of the hoop-stress label.
  svgText(svg, 300, girthOn ? 40 : 184, "girth weld", { "text-anchor": "middle", fill: girthOn ? RED : MUTED, "font-weight": girthOn ? 700 : 400 });
  svgText(svg, 96, 98, "lengthwise seam", { "text-anchor": "start", fill: seamOn ? RED : MUTED, "font-weight": seamOn ? 700 : 400 });
  svgText(svg, 175, 138, "p = " + P.bar + " bar", { "text-anchor": "middle", "font-size": 18 });
  svgText(svg, 70, 214, "inside diameter " + P.d + " mm, wall " + mm(P.t) + " mm", { "font-size": 16, fill: MUTED });
  if (solved) {
    var label = (asked === "long" ? "σ_t = " : "σ_l = ") + sig(P.seamStress) + " MPa";
    if (asked === "long") {      // the hoop stress acts around the pipe: across a lengthwise seam
      arrow(svg, 400, 72, 400, 18, BLUE); arrow(svg, 400, 80, 400, 134, BLUE);
      svgText(svg, 392, 24, label, { "text-anchor": "end", fill: BLUE, "font-weight": 700 });
    } else {                     // the longitudinal stress acts along the axis: across a girth weld
      arrow(svg, 296, 140, 236, 140, VIOLET); arrow(svg, 324, 140, 384, 140, VIOLET);
      svgText(svg, 300, 184, label, { "text-anchor": "middle", fill: VIOLET, "font-weight": 700 });
    }
  }
}

/* The can: a wall element with hoop and longitudinal arrows, and a log scale
   from 1 to 1000 MPa with the three choices marked. */
function drawCan(svg, c, pick, show) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 520 270");
  svgEl("rect", { x: 40, y: 40, width: 130, height: 200, rx: 8, fill: "#eef2f7", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("ellipse", { cx: 105, cy: 40, rx: 65, ry: 12, fill: "#c9d3e0", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("rect", { x: 87, y: 122, width: 36, height: 36, fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  var X0 = 230, X1 = 500, Y = 150;
  function sx(s) { return X0 + (X1 - X0) * Math.log(s) / Math.log(1000); }
  svgEl("line", { x1: X0, y1: Y, x2: X1, y2: Y, stroke: INK, "stroke-width": 2 }, svg);
  [1, 10, 100, 1000].forEach(function (s) {
    var chosen = pick && Number(pick) === s;
    svgEl("line", { x1: sx(s), y1: Y - 8, x2: sx(s), y2: Y + 8, stroke: INK, "stroke-width": 2 }, svg);
    if (chosen) svgEl("circle", { cx: sx(s), cy: Y, r: 11, fill: "none", stroke: RED, "stroke-width": 3 }, svg);
    svgText(svg, sx(s), Y + 30, String(s), { "text-anchor": "middle", fill: chosen ? RED : INK, "font-weight": chosen ? 700 : 400 });
  });
  svgText(svg, (X0 + X1) / 2, Y + 58, "wall stress, MPa (log scale)", { "text-anchor": "middle", fill: MUTED, "font-size": 15 });
  if (!show) {
    svgText(svg, (X0 + X1) / 2, 70, "Choose an answer first.", { "text-anchor": "middle", fill: MUTED, "font-size": 15 });
    return;
  }
  function len(s) { return 10 + 60 * Math.min(s, 400) / 400; }
  var lt = len(c.st), ll = len(c.sl);
  arrow(svg, 87, 140, 87 - lt, 140, BLUE); arrow(svg, 123, 140, 123 + lt, 140, BLUE);
  arrow(svg, 105, 122, 105, 122 - ll, VIOLET); arrow(svg, 105, 158, 105, 158 + ll, VIOLET);
  svgText(svg, 123 + lt + 2, 132, "σ_t", { fill: BLUE, "font-weight": 700 });
  svgText(svg, 112, 122 - ll + 4, "σ_l", { fill: VIOLET, "font-weight": 700 });
  [[c.st, BLUE, "σ_t"], [c.sl, VIOLET, "σ_l"]].forEach(function (m) {
    var x = sx(Math.max(1, Math.min(1000, m[0])));
    svgEl("circle", { cx: x, cy: Y, r: 7, fill: m[1] }, svg);
    svgText(svg, x, Y - 16, m[2], { "text-anchor": "middle", fill: m[1], "font-weight": 700 });
  });
}

/* ================================================================ L27 pieces */

/* The can's wall stress: choose 1, 10 or 100 MPa, then move the sliders. */
Deck.piece("week10-l27-can", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img", "aria-label": "A soda can with a wall element pulled by the hoop and longitudinal stresses, beside a scale from 1 to 1000 MPa" });
  function sliderRow(label, id, min, max, step, value) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }, label);
    var inp = el("input", { id: id, type: "range", min: String(min), max: String(max), step: String(step), value: String(value) });
    var out = el("output", { "for": id });
    [lab, inp, out].forEach(function (n) { row.appendChild(n); });
    return { row: row, inp: inp, out: out };
  }
  var pRow = sliderRow("Pressure, p:", api.id + "-p", 100, 600, 10, st.p || 300);
  var tRow = sliderRow("Wall, t:", api.id + "-t", 10, 30, 1, st.t || 10);
  var sliders = el("div", { "class": "controls" });
  sliders.appendChild(pRow.row); sliders.appendChild(tRow.row);
  var read = el("p", { "class": "read" });
  [svg, sliders, read].forEach(function (n) { fig.appendChild(n); });
  var ask = el("p", { "class": "read" }, "At about 44 psi, the can wall's hoop stress is closer to:");
  var pred = choiceGroup(api.id + "-pred", [["1", "1 MPa"], ["10", "10 MPa"], ["100", "100 MPa"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var badge = el("span", { "class": "badge" }, "Done");
  [ask, pred, fb, badge].forEach(function (n) { ctl.appendChild(n); });
  function unlock() {
    var on = !!st.prediction;
    lock(sliders, !on); pRow.inp.disabled = !on; tRow.inp.disabled = !on;
  }
  function update() {
    var pk = parseInt(pRow.inp.value, 10), th = parseInt(tRow.inp.value, 10), c = can(pk, th);
    pRow.out.textContent = c.p.toFixed(2) + " MPa (" + c.psi.toFixed(0) + " psi)";
    tRow.out.textContent = c.t.toFixed(2) + " mm";
    drawCan(svg, c, st.prediction, !!st.prediction);
    if (!st.prediction) {
      read.textContent = "";
      setFb(fb, null, "Choose an answer to see the stresses and unlock the sliders.");
      return;
    }
    read.innerHTML = rich("σ_t = " + sig(c.st) + " MPa and σ_l = " + sig(c.sl) + " MPa, with d_i = " + CAN_D +
      " mm and d_i/t = " + sig(c.dt) + ".");
    if (pk === 300 && th === 10) {
      var right = st.prediction === "100";
      setFb(fb, right, (right ? "As you predicted: " : "You chose " + st.prediction + " MPa. ") +
        "about 100 MPa. The slide's can gives 99 MPa: a pressure of only 0.30 MPa, multiplied by d_i/t = 660 and halved.");
      api.done();
    } else {
      setFb(fb, null, "σ_t grows with p and with 1/t: halve the wall and the hoop stress doubles. " +
        "Set 0.30 MPa and 0.10 mm for the slide's can.");
    }
  }
  pRow.inp.addEventListener("input", function () { st.p = parseInt(pRow.inp.value, 10); api.save(); update(); });
  tRow.inp.addEventListener("input", function () { st.t = parseInt(tRow.inp.value, 10); api.save(); update(); });
  unlock(); update();
});

/* Your own steam line: the hoop stress, then the stress across a weld. */
Deck.piece("week10-l27-pipe", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "A length of welded steel pipe in side view: a seam weld runs along it and a girth weld runs around it; the weld asked about is drawn in red" });
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  [head, svg, sol].forEach(function (n) { fig.appendChild(n); });
  function inputRow(label, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = label;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var u = el("span", { "class": "read" }, "MPa");
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    [lab, inp, u, b].forEach(function (n) { row.appendChild(n); });
    return { row: row, inp: inp, btn: b };
  }
  var s1 = inputRow("Hoop stress, σ<sub>t</sub> =", api.id + "-st");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  step2.style.cssText = "display:flex;flex-direction:column;gap:9px";
  var ask2 = el("p", { "class": "read" });
  var s2 = inputRow("Stress across it =", api.id + "-seam");
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  [ask2, s2.row, fb2].forEach(function (n) { step2.appendChild(n); });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another pipe");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  [s1.row, fb1, step2, foot].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var T_HINT = {
    half: "That is half the hoop stress: either the longitudinal formula, or the inside radius used where the hoop formula has the diameter.",
    double: "That is twice the hoop stress: the diameter went into σ_t = p r_i/t, which is written with the radius.",
    noconv: "Off by a factor of 10: 1 bar is 0.1 MPa, so convert the pressure before you substitute.",
    conv100: "Off by a factor of 10 the other way: 1 bar is 0.1 MPa, not 0.01 MPa.",
    peak: "That is the peak hoop stress, from the mean diameter d_i + t. Give the average stress, from the inside diameter."
  };
  var SEAM_HINT = {
    long: "A seam along the pipe is pulled apart by the stress around the circumference: the hoop stress.",
    girth: "A girth weld runs around the pipe, so the stress across it acts along the axis: the longitudinal stress, half the hoop stress."
  };
  function setup() {
    var n = api.problem();
    P = pipe(n);
    if (st.problem !== n) { st.problem = n; st.a1 = null; st.a2 = null; st.tries = 0; api.save(); }
    head.textContent = "Problem " + n + ": a steam line of welded steel pipe has an inside diameter of " + P.d +
      " mm and a wall " + mm(P.t) + " mm thick, and runs at " + P.bar + " bar. Each length of pipe is rolled plate with a seam " +
      "welded along it, and girth welds join the lengths.";
    ask2.textContent = "What stress pulls the " + (P.seam === "long" ? "lengthwise seam" : "girth weld") + " apart?";
    drawPipe(svg, P, !!(st.a2 && st.a2.ok));
    s1.inp.value = st.a1 ? st.a1.text : ""; s2.inp.value = st.a2 ? st.a2.text : "";
    setFb(fb1, st.a1 ? st.a1.ok : null, st.a1 ? st.a1.fb : "");
    setFb(fb2, st.a2 ? st.a2.ok : null, st.a2 ? st.a2.fb : "");
    lock(step2, !(st.a1 && st.a1.ok));
    showSol.disabled = !st.tries;
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }
  s1.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s1.inp.value);
    var r = Deck.classify(v, P.st, mistakes(P.mistakesT, T_HINT), {
      units: "Off by a factor of 1000: with p in MPa and d_i and t both in mm, the stress comes out in MPa.",
      sign: "Internal pressure pulls the wall apart, so the hoop stress is positive (tension).",
      generic: "Cut the pipe along its length: the pressure on the projected area d_i l is held by two strips of wall, each t l."
    });
    var text = r.ok ? "Right: σ_t = " + sig(P.st) + " MPa. The wall is thin enough: r_i/t = " + sig(P.rt) + "." : r.hint;
    st.a1 = { text: s1.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok);
    showSol.disabled = false;
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s2.inp.value);
    var r = Deck.classify(v, P.seamStress, [{ value: P.mistakesSeam.other, hint: SEAM_HINT[P.seam], kind: "other" }], {
      units: "Off by a factor of 1000: give the stress in MPa.",
      sign: "The pressure pulls the weld apart, so the stress across it is positive (tension).",
      generic: "The stress that pulls a weld apart acts across it, at right angles to the weld line."
    });
    var text = r.ok ? "Right: the " + (P.seam === "long" ? "lengthwise seam carries the hoop stress, " : "girth weld carries the longitudinal stress, ") +
      sig(P.seamStress) + " MPa." : r.hint;
    st.a2 = { text: s2.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1;
    if (r.ok) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, r.ok, text);
    drawPipe(svg, P, r.ok);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  showSol.addEventListener("click", function () {
    var long = P.seam === "long";
    sol.hidden = false;
    sol.innerHTML = rich("1. Thin? r_i/t = " + mm(P.d / 2) + "/" + mm(P.t) + " = " + sig(P.rt) + ", at least 10, so the thin-wall formulas apply. " +
      "2. p = " + P.bar + " bar = " + P.p.toFixed(1) + " MPa. " +
      "3. σ_t = p d_i/(2t) = " + P.p.toFixed(1) + "(" + P.d + ")/(2(" + mm(P.t) + ")) = " + sig(P.st) + " MPa. " +
      "4. σ_l = p d_i/(4t) = " + sig(P.sl) + " MPa, half of σ_t. " +
      "5. The " + (long ? "lengthwise seam is pulled apart by the hoop stress, " : "girth weld is pulled apart by the longitudinal stress, ") +
      sig(P.seamStress) + " MPa" + (long ? ": a seam along a pipe carries the larger stress." : ": a girth weld carries the smaller stress."));
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
