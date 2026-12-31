/* Week 1 interactive pieces for the L2 presentation.

   The top half is pure arithmetic with no page access: the seeded half-shaft
   generator and the stress on a turned face. checks/check_week01_pieces.py
   runs it under Node for every problem number, 0 to 9999, and compares each
   result with its own Python version, week01_pieces_ref.py. The bottom half
   draws the pieces and wires them to ../../../assets/deck/deck.js, which
   saves their state in the browser.

   Units: torque in N m, diameter in mm, stress in MPa. The stress element
   has x along the shaft or can and y around it; tension is positive, and
   tau_xy is positive in +y on the +x face (Shigley Section 3-5). */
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
var SALT = { halfshaft: 0x4A1F5 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }

/* Torsion at the surface of a solid round shaft, tau = 16T/(pi d^3), with T
   in N m (times 1000 to N mm) and d in mm, so tau is in MPa. */
function shear(T, d) { return 16 * T * 1000 / (Math.PI * d * d * d); }

/* Piece: your own half shaft. A torque and a diameter, redrawn until the
   stress lies between 100 MPa and the deck's 401 MPa. The wrong answers a
   hint names are fixed multiples of the right one, so they never land on it. */
function halfshaft(p) {
  var r = stream(p, "halfshaft");
  for (var tries = 1; tries < 200; tries++) {
    var T = pick(r, range(400, 1600, 50));
    var d = pick(r, range(20, 36, 1));
    var tau = shear(T, d);
    if (tau >= 100 && tau <= 401) {
      return {
        problem: p, tries: tries, T: T, d: d, tau: tau,
        mistakes: {
          rd: 2 * tau,          // r = d in Tr/J, or J taken as pi d^4/64
          rI: 4 * tau,          // both of those at once
          r8: 8 * tau,          // the radius put into 16T/(pi d^3)
          dr8: tau / 8,         // the diameter put into J = pi r^4/2 and into r
          nopi: tau * Math.PI,  // pi left out
          nmm: tau / 1000,      // T left in N m with d in mm
          pa: tau * 1000000     // the answer in pascals
        }
      };
    }
  }
  throw new Error("halfshaft: no problem for " + p);
}

/* Pieces: the stress on a face turned phi degrees counterclockwise from x,
   Shigley Eq. (3-8) and the shear equation beside it. */
function turned(sx, sy, txy, phiDeg) {
  var p = 2 * phiDeg * Math.PI / 180;
  var c = (sx + sy) / 2, b = (sx - sy) / 2;
  return { s: c + b * Math.cos(p) + txy * Math.sin(p), t: -b * Math.sin(p) + txy * Math.cos(p), sy: sx + sy - (c + b * Math.cos(p) + txy * Math.sin(p)) };
}

var W1 = { mulberry32: mulberry32, stream: stream, shear: shear, halfshaft: halfshaft, turned: turned };
if (typeof module !== "undefined" && module.exports) module.exports = W1;
global.W1 = W1;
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
// A symbol with a subscript, such as sigma 1, as SVG text.
function svgSub(parent, x, y, base, sub, attrs) {
  var t = svgText(parent, x, y, base, attrs);
  var s = svgEl("tspan", { "baseline-shift": "sub", "font-size": "70%" }, t);
  s.textContent = sub;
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
var INK = "#14203f", GRID = "#b9bfcc", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6", MUTED = "#687187";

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
// An arrow from (x1, y1) to (x2, y2) with a filled head, drawn as a line and a triangle.
function arrow(g, x1, y1, x2, y2, color, width) {
  var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
  if (L < 1) return;
  var ux = dx / L, uy = dy / L, hl = Math.min(11, 0.6 * L), hw = 6;
  var bx = x2 - ux * hl, by = y2 - uy * hl;
  svgEl("line", { x1: x1.toFixed(1), y1: y1.toFixed(1), x2: bx.toFixed(1), y2: by.toFixed(1), stroke: color, "stroke-width": width || 3.5 }, g);
  svgEl("path", { d: "M" + x2.toFixed(1) + " " + y2.toFixed(1) + " L" + (bx - uy * hw).toFixed(1) + " " + (by + ux * hw).toFixed(1) +
    " L" + (bx + uy * hw).toFixed(1) + " " + (by - ux * hw).toFixed(1) + " Z", fill: color }, g);
}

/* ================================================================ L2 pieces */

/* Your own half shaft: a torque and a diameter from the problem number, and
   the shear stress at the surface checked with a hint aimed at the mistake. */
Deck.piece("week01-l2-halfshaft", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { viewBox: "0 0 520 290", role: "img", "aria-label": "The half shaft's cross section with its diameter, the torque it carries, and the shear stress growing from zero at the axis to its largest at the surface" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-tau" }); lab.innerHTML = "Shear at the surface, τ<sub>max</sub> =";
  var inp = el("input", { id: api.id + "-tau", type: "text", inputmode: "decimal", autocomplete: "off" });
  var unit = el("span", { "class": "read" }, "MPa");
  var btn = el("button", { type: "button", "class": "primary" }, "Check");
  [lab, inp, unit, btn].forEach(function (n) { row.appendChild(n); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another half shaft");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  var sol = el("p", { "class": "read" }); sol.hidden = true;
  [head, svg, row, fb].forEach(function (n) { fig.appendChild(n); });
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var HINT = {
    rd: "Twice the answer. In Tr/J the distance r is the radius, d/2, and J = πd⁴/32 for a solid round section; πd⁴/64 is I, half of J.",
    rI: "Four times the answer: r is d/2, not d, and J is πd⁴/32, not πd⁴/64.",
    r8: "Eight times the answer: 16T/(πd³) takes the diameter. With the radius in it, the cube makes the error 8 times.",
    dr8: "An eighth of the answer: J = πr⁴/2 and Tr/J take the radius, d/2. With the diameter in both, the error is 8 times.",
    nopi: "Too large by a factor of π: the formula is 16T/(πd³).",
    nmm: "Off by 1000: T is in N·m and d in mm. Convert T to N·mm (times 1000) so the stress comes out in N/mm², which is MPa.",
    pa: "That is in pascals. Give the stress in MPa: 1 MPa = 10⁶ Pa."
  };
  function draw(done) {
    clear(svg);
    var CX = 160, CY = 140, R = 2.4 * P.d;
    svgEl("circle", { cx: CX, cy: CY, r: R, fill: "#e3e7ef", stroke: INK, "stroke-width": 3 }, svg);
    svgEl("circle", { cx: CX, cy: CY, r: 3.5, fill: INK }, svg);
    // The torque: a counterclockwise arc around the section, from the upper
    // left down past the bottom to the upper right, its head pointing up there.
    var RT = R + 18, a0 = 1.15 * Math.PI, a1 = -0.15 * Math.PI;
    var xs = CX + RT * Math.cos(a0), ys = CY + RT * Math.sin(a0), xe = CX + RT * Math.cos(a1), ye = CY + RT * Math.sin(a1);
    svgEl("path", { d: "M" + xs.toFixed(1) + " " + ys.toFixed(1) + " A" + RT + " " + RT + " 0 1 0 " + xe.toFixed(1) + " " + ye.toFixed(1),
                    fill: "none", stroke: RED, "stroke-width": 3.5 }, svg);
    var ux = Math.sin(a1), uy = -Math.cos(a1);
    arrow(svg, xe - 4 * ux, ye - 4 * uy, xe + 12 * ux, ye + 12 * uy, RED, 3.5);
    svgText(svg, 8, 24, "T = " + P.T + " N·m", { fill: RED, "font-size": 19 });
    // The shear on one radius: zero at the axis, largest at the surface, and
    // turning the same way as the torque.
    svgEl("line", { x1: CX, y1: CY, x2: CX, y2: CY - R, stroke: GRID, "stroke-width": 2, "stroke-dasharray": "5 4" }, svg);
    for (var k = 1; k <= 4; k++) {
      var y = CY - R * k / 4, len = 12 * k;
      arrow(svg, CX, y, CX - len, y, BLUE, 3);
    }
    // The diameter.
    var yd = CY + R + 26;
    svgEl("line", { x1: CX - R, y1: yd, x2: CX + R, y2: yd, stroke: MUTED, "stroke-width": 1.5 }, svg);
    [CX - R, CX + R].forEach(function (x) { svgEl("line", { x1: x, y1: yd - 7, x2: x, y2: yd + 7, stroke: MUTED, "stroke-width": 1.5 }, svg); });
    svgText(svg, CX, yd + 22, "d = " + P.d + " mm", { "text-anchor": "middle", "font-size": 19 });
    // The stress against the distance from the axis, beside the section.
    var GX = 320, GY = CY, GT = 88;
    svgEl("line", { x1: GX, y1: GY, x2: GX + 120, y2: GY, stroke: GRID, "stroke-width": 1.5 }, svg);
    svgEl("line", { x1: GX, y1: GY, x2: GX, y2: GY - R - 10, stroke: GRID, "stroke-width": 1.5 }, svg);
    svgEl("path", { d: "M" + GX + " " + GY + " L" + (GX + GT) + " " + (GY - R) + " L" + GX + " " + (GY - R) + " Z", fill: BLUE, "fill-opacity": 0.12, stroke: "none" }, svg);
    svgEl("line", { x1: GX, y1: GY, x2: GX + GT, y2: GY - R, stroke: BLUE, "stroke-width": 3 }, svg);
    svgText(svg, GX + 6, GY + 22, "axis", { "font-size": 15, fill: MUTED });
    svgText(svg, GX + 6, GY - R - 16, "surface", { "font-size": 15, fill: MUTED });
    svgSub(svg, GX + GT + 6, GY - R + 6, "τ", "max", { fill: BLUE, "font-size": 19 });
    if (done) svgText(svg, GX + GT + 6, GY - R + 30, "= " + fmt(P.tau, 0) + " MPa", { fill: BLUE, "font-size": 17 });
  }
  function setup() {
    var p = api.problem();
    P = halfshaft(p);
    if (st.problem !== p) { st.problem = p; st.ans = null; st.tries = 0; api.save(); }
    head.textContent = "Problem " + p + ": your car's half shaft is solid steel, " + P.d + " mm across. With the front tire about to spin, it carries T = " +
      P.T + " N·m. How large is the shear stress at its surface?";
    inp.value = st.ans ? st.ans.text : "";
    setFb(fb, st.ans ? st.ans.ok : null, st.ans ? st.ans.fb : "");
    draw(!!(st.ans && st.ans.ok));
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  btn.addEventListener("click", function () {
    var v = Deck.parseNumber(inp.value);
    var mk = Object.keys(P.mistakes).map(function (k) { return { value: P.mistakes[k], hint: HINT[k], kind: k }; });
    var r = Deck.classify(v, P.tau, mk, {
      units: "Off by a factor of 1000: give the stress in MPa, with T in N·mm and d in mm.",
      sign: "Give the size of the stress.",
      generic: "Use the torsion formula at the surface, where r = d/2, and keep the units consistent: N·mm and mm give MPa."
    });
    var text = r.ok ? "Right: τmax = " + fmt(P.tau, 0) + " MPa at the surface, and zero on the axis." : r.hint;
    var first = !(st.ans && st.ans.ok);
    st.ans = { text: inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1;
    if (r.ok && first) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb, r.ok, text);
    draw(r.ok);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    sol.textContent = "τmax = 16T/(πd³) = 16(" + P.T + " × 1000 N·mm)/(π(" + P.d + " mm)³) = " + fmt(P.tau, 0) +
      " MPa. The torque goes into N·mm so that, with d in mm, the stress comes out in N/mm², which is MPa. The same from Tr/J: r = " +
      fmt(P.d / 2, 1) + " mm and J = πd⁴/32 = " + fmt(Math.PI * Math.pow(P.d, 4) / 32, 0) + " mm⁴.";
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); inp.focus(); });
  setup();
});

/* Twist a can: choose the wrinkle direction, then turn a stress element on
   the can's wall beside Mohr's circle until it finds the largest compression.
   The wall is in pure shear, tau_xy = tau, shown as fractions of tau. */
Deck.piece("week01-l2-can", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { viewBox: "0 0 640 330", role: "img", "aria-label": "A twisted can with a stress element on its wall turned by the chosen angle, beside Mohr's circle with the turned face marked" });
  var read = el("p", { "class": "read" });
  var ask = el("p", { "class": "read" }, "The wrinkles run:");
  var pred = choiceGroup(api.id + "-pred", [["axis", "along the axis"], ["around", "around the can"], ["diagonal", "on a diagonal"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var sRow = el("div", { "class": "row" });
  var sLab = el("label", { "for": api.id + "-phi" }, "Turn the element, φ:");
  var slider = el("input", { id: api.id + "-phi", type: "range", min: "0", max: "180", step: "5", value: String(st.phi || 0) });
  var out = el("output", { "for": api.id + "-phi" });
  [sLab, slider, out].forEach(function (n) { sRow.appendChild(n); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [svg, read, sRow].forEach(function (n) { fig.appendChild(n); });
  [ask, pred, fb].forEach(function (n) { ctl.appendChild(n); });

  // Fixed parts: the can, its twist, the clip for the wrinkles, and the axes of the circle.
  var defs = svgEl("defs", {}, svg);
  var clip = svgEl("clipPath", { id: api.id + "-clip" }, defs);
  var BX0 = 44, BX1 = 300, BY0 = 95, BY1 = 235;
  svgEl("rect", { x: BX0, y: BY0, width: BX1 - BX0, height: BY1 - BY0 }, clip);
  svgEl("rect", { x: BX0, y: BY0, width: BX1 - BX0, height: BY1 - BY0, fill: "#dde3ed", stroke: "none" }, svg);
  svgEl("line", { x1: BX0, y1: BY0, x2: BX1, y2: BY0, stroke: INK, "stroke-width": 3 }, svg);
  svgEl("line", { x1: BX0, y1: BY1, x2: BX1, y2: BY1, stroke: INK, "stroke-width": 3 }, svg);
  svgEl("ellipse", { cx: BX0, cy: (BY0 + BY1) / 2, rx: 13, ry: (BY1 - BY0) / 2, fill: "#dde3ed", stroke: INK, "stroke-width": 3 }, svg);
  svgEl("ellipse", { cx: BX1, cy: (BY0 + BY1) / 2, rx: 13, ry: (BY1 - BY0) / 2, fill: "#c8d0de", stroke: INK, "stroke-width": 3 }, svg);
  // The twist: one end turned each way, as in the slide's figure.
  svgEl("path", { d: "M20 78 Q4 165 20 252", fill: "none", stroke: RED, "stroke-width": 3.5 }, svg);
  arrow(svg, 17, 236, 25, 256, RED, 3.5);
  svgEl("path", { d: "M324 252 Q340 165 324 78", fill: "none", stroke: RED, "stroke-width": 3.5 }, svg);
  arrow(svg, 327, 94, 319, 74, RED, 3.5);
  svgText(svg, 172, 270, "axis of the can", { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  svgEl("line", { x1: BX0 + 20, y1: 284, x2: BX1 - 20, y2: 284, stroke: GRID, "stroke-width": 1.5 }, svg);
  var wrinkles = svgEl("g", { "clip-path": "url(#" + api.id + "-clip)" }, svg);
  for (var k = -5; k < 9; k++) {
    var x0 = BX0 + 34 * k;
    svgEl("line", { x1: x0, y1: BY1, x2: x0 + (BY1 - BY0), y2: BY0, stroke: INK, "stroke-width": 3, "stroke-opacity": 0.8 }, wrinkles);
  }
  var elemG = svgEl("g", {}, svg);
  var MX = 500, MY = 165, MR = 78;
  svgEl("line", { x1: MX - MR - 30, y1: MY, x2: MX + MR + 34, y2: MY, stroke: GRID, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: MX, y1: MY - MR - 30, x2: MX, y2: MY + MR + 30, stroke: GRID, "stroke-width": 1.5 }, svg);
  svgEl("circle", { cx: MX, cy: MY, r: MR, fill: "none", stroke: INK, "stroke-width": 2.5 }, svg);
  svgText(svg, MX + MR + 38, MY + 6, "σ", { "font-size": 19 });
  svgText(svg, MX + 8, MY - MR - 18, "τ clockwise", { "font-size": 15, fill: MUTED });
  svgSub(svg, MX + MR + 4, MY + 24, "σ", "1", { "font-size": 17, fill: VIOLET });
  svgSub(svg, MX - MR - 26, MY + 24, "σ", "2", { "font-size": 17, fill: VIOLET });
  svgText(svg, MX, MY + MR + 52, "Mohr's circle, radius τ", { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  var circG = svgEl("g", {}, svg);

  function unlock() { var off = !st.prediction; slider.disabled = off; sRow.classList.toggle("locked", off); }
  function drawElement(phi, s, sy, t) {
    clear(elemG); clear(circG);
    var EX = 172, EY = 165, H = 30, GAP = 8, K = 30, p = phi * Math.PI / 180;
    var n = [Math.cos(p), -Math.sin(p)], m = [-Math.sin(p), -Math.cos(p)];
    svgEl("line", { x1: EX - 95 * n[0], y1: EY - 95 * n[1], x2: EX + 95 * n[0], y2: EY + 95 * n[1], stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "6 5" }, elemG);
    var pts = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(function (q) {
      return (EX + H * (q[0] * n[0] + q[1] * m[0])).toFixed(1) + "," + (EY + H * (q[0] * n[1] + q[1] * m[1])).toFixed(1);
    });
    svgEl("polygon", { points: pts.join(" "), fill: "#efeaf8", stroke: INK, "stroke-width": 3 }, elemG);
    // Normal stress on each pair of faces: out of the face for tension, into it for compression.
    [[n, s], [m, sy]].forEach(function (f) {
      var d = f[0], v = f[1], L = Math.abs(v) * K;
      if (L < 3) return;
      [1, -1].forEach(function (side) {
        var bx = EX + side * d[0] * (H + GAP), by = EY + side * d[1] * (H + GAP);
        var tx = bx + side * d[0] * L, ty = by + side * d[1] * L;
        if (v > 0) arrow(elemG, bx, by, tx, ty, RED, 3.5); else arrow(elemG, tx, ty, bx, by, RED, 3.5);
      });
    });
    // Shear: along +y' on the +x' face and along +x' on the +y' face when t > 0.
    var Ls = Math.abs(t) * K, sg = t >= 0 ? 1 : -1;
    if (Ls >= 3) {
      [[n, m], [m, n]].forEach(function (f) {
        var d = f[0], e = f[1];
        [1, -1].forEach(function (side) {
          var cx = EX + side * d[0] * (H + 7), cy = EY + side * d[1] * (H + 7);
          var ux = side * sg * e[0] * Ls / 2, uy = side * sg * e[1] * Ls / 2;
          arrow(elemG, cx - ux, cy - uy, cx + ux, cy + uy, BLUE, 3);
        });
      });
    }
    // The turned face on the circle: counterclockwise shear is plotted down.
    var xp = [MX + MR * s, MY + MR * t], yp = [MX + MR * sy, MY - MR * t];
    svgEl("line", { x1: xp[0], y1: xp[1], x2: yp[0], y2: yp[1], stroke: VIOLET, "stroke-width": 2 }, circG);
    svgEl("circle", { cx: yp[0], cy: yp[1], r: 6, fill: "#fff", stroke: VIOLET, "stroke-width": 3 }, circG);
    svgEl("circle", { cx: xp[0], cy: xp[1], r: 8, fill: VIOLET }, circG);
  }
  function update() {
    var phi = parseInt(slider.value, 10);
    var f = turned(0, 0, 1, phi);
    out.textContent = phi + "°";
    drawElement(phi, f.s, f.sy, f.t);
    var kind = Math.abs(f.s) < 0.005 ? "" : f.s > 0 ? " (tension)" : " (compression)";
    read.textContent = "On the face turned " + phi + "° from the axis: normal stress " + fmt(f.s, 2) + "τ" + kind +
      ", shear " + fmt(Math.abs(f.t), 2) + "τ. Violet: that face on the circle. τ is the shear stress the twist puts in the wall.";
    if (phi === 135 && st.prediction) st.found = true;
    wrinkles.style.display = st.found ? "" : "none";
    if (!st.prediction) { setFb(fb, null, "Choose a direction to unlock the element."); return; }
    if (phi === 135) {
      var right = st.prediction === "diagonal";
      var said = { axis: "along the axis", around: "around the can" }[st.prediction];
      setFb(fb, right, (right ? "As you predicted: on a diagonal. " : "You predicted " + said + ". ") +
        "The largest compression, −τ, acts on the face turned 135°, with no shear on it. The thin wall buckles under it, so the crests run across it, at 45°, along σ1.");
      api.done();
    } else if (phi === 45) {
      setFb(fb, null, "The largest tension, +τ, at 45°: chalk cracks across this direction. A thin wall fails another way. Find the largest compression.");
    } else if (st.found) {
      setFb(fb, null, "The crests run at 45°, along σ1, and σ2 squeezes across them at 135°.");
    } else {
      setFb(fb, null, "Turn the element until its face carries the largest compression: a thin wall buckles under compression.");
    }
  }
  slider.addEventListener("input", function () { st.phi = parseInt(slider.value, 10); api.save(); update(); });
  unlock(); update();
});

/* The bolt shank: pick the element that shows what acts at its surface.
   Four candidates; the right one carries the preload's normal stress on
   the x faces and the torque's shear on all four edges. The piece names
   the stresses but never sizes them: the slide's own question asks for
   their values, and its answer step shows them. */
Deck.piece("week01-l2-bolt", function (api) {
  var fig = api.slot("figure"), st = api.state;
  var svg = svgEl("svg", { viewBox: "0 0 640 420", role: "img", "aria-label": "Four candidate stress elements, A to D, from the surface of the bolt's shank, with x along the bolt" });
  var ask = el("p", { "class": "read" }, "The element at the shank's surface is:");
  var OPTS = [["A", "A"], ["B", "B"], ["C", "C"], ["D", "D"]];
  var pred = choiceGroup(api.id + "-pick", OPTS, st.pick, function (v) { choose(v); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [svg, ask, pred, fb].forEach(function (n) { fig.appendChild(n); });
  // What each candidate draws: normal stress on the x faces, shear on the x faces, shear on the y faces.
  var CAND = { A: [1, 0, 0], B: [0, 1, 1], C: [1, 1, 1], D: [1, 1, 0] };
  var CELL = { A: [0, 0], B: [320, 0], C: [0, 200], D: [320, 200] };
  var HINT = {
    A: "That leaves out the torque. The wrench twists the shank, and the twist shears the surface element.",
    B: "That leaves out the preload. The tension along the bolt pulls on the faces across the shank.",
    C: "Right: the preload pulls on the faces across the shank, which is σx, and the torque shears all four edges, which is τxy.",
    D: "Shear on the x faces alone would turn the element. Moment equilibrium puts an equal shear on the y faces."
  };
  function drawCell(key) {
    var o = CELL[key], c = CAND[key], picked = st.pick === key, right = picked && key === "C";
    var g = svgEl("g", { "class": "cand", "data-pick": key, style: "cursor:pointer" }, svg);
    svgEl("rect", { x: o[0] + 6, y: o[1] + 6, width: 308, height: 188, rx: 12, fill: picked ? "#f5f1fb" : "#fff",
                    stroke: picked ? VIOLET : "#d8dde8", "stroke-width": picked ? 3 : 1.5 }, g);
    svgText(g, o[0] + 20, o[1] + 34, key, { "font-size": 22, "font-weight": 700 });
    var cx = o[0] + 160, cy = o[1] + 106, H = 38;
    svgEl("rect", { x: cx - H, y: cy - H, width: 2 * H, height: 2 * H, fill: "#efeaf8", stroke: INK, "stroke-width": 3 }, g);
    if (c[0]) { arrow(g, cx + H + 8, cy, cx + H + 50, cy, RED, 3.5); arrow(g, cx - H - 8, cy, cx - H - 50, cy, RED, 3.5); }
    if (c[1]) { arrow(g, cx + H + 9, cy + 26, cx + H + 9, cy - 26, BLUE, 3.5); arrow(g, cx - H - 9, cy - 26, cx - H - 9, cy + 26, BLUE, 3.5); }
    if (c[2]) { arrow(g, cx - 26, cy - H - 9, cx + 26, cy - H - 9, BLUE, 3.5); arrow(g, cx + 26, cy + H + 9, cx - 26, cy + H + 9, BLUE, 3.5); }
    if (right) {
      svgSub(g, cx + H + 58, cy + 7, "σ", "x", { fill: RED, "font-size": 20 });
      svgSub(g, cx + 34, cy - H - 7, "τ", "xy", { fill: BLUE, "font-size": 20 });
    }
    g.addEventListener("click", function () {
      var inp = pred.querySelector('input[value="' + key + '"]');
      if (inp && !inp.checked) { inp.checked = true; inp.dispatchEvent(new Event("change", { bubbles: true })); }
    });
  }
  function draw() {
    clear(svg);
    ["A", "B", "C", "D"].forEach(drawCell);
    svgText(svg, 634, 414, "x along the bolt, y around it", { "text-anchor": "end", "font-size": 14, fill: MUTED });
  }
  function choose(v) {
    st.pick = v; api.save();
    if (v === "C") api.done();
    setFb(fb, v === "C", HINT[v]);
    draw();
  }
  draw();
  if (st.pick) setFb(fb, st.pick === "C", HINT[st.pick]); else setFb(fb, null, "Choose an element, by its letter or by tapping it.");
});

})(typeof window !== "undefined" ? window : globalThis);
