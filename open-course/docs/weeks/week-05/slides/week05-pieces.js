/* Week 5 interactive pieces for the L12 presentation.

   The top half is arithmetic with no page access: Example 1's pump shaft for
   any bearing span and overhang, and the seeded acrylic beams with their
   answer checks. checks/check_week05_pieces.py runs it under Node for every
   problem number, 0 to 9999, and compares each result with its Python
   version, checks/week05_pieces_ref.py. The bottom half draws the pieces and
   wires them to ../../../assets/deck/deck.js, which saves their state in the
   browser.

   Units: N, mm and MPa (N/mm^2) throughout. Deflection y is positive up, as
   in L11 and L12, so a sag is negative. No Math.pow: powers are written as
   products, so that JavaScript and Python round every step the same way. */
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
var SALT = { gauge: 0xACE1 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }
// True when every pair differs by at least pct percent of the larger.
function separated(vals, pct) {
  for (var i = 0; i < vals.length; i++) for (var j = i + 1; j < vals.length; j++) {
    if (100 * Math.abs(vals[i] - vals[j]) < pct * Math.max(Math.abs(vals[i]), Math.abs(vals[j]))) return false;
  }
  return true;
}

/* Piece: spread the bearings or shorten the overhang. Example 1's pump shaft
   (solid steel, d = 30 mm, F = 600 N at the impeller, E = 207 GPa) on simple
   supports A and B a span l apart, with the impeller C an overhang a beyond B.
   L12, slide 4: theta_B = -F a l/(3EI), y_C = theta_B a - F a^3/(3EI). */
var PUMP = { d: 30, F: 600, E: 207000, l: 200, a: 120, clearance: 0.25, tilt: 0.001 };
function pumpEI() { var d = PUMP.d; return PUMP.E * (Math.PI * d * d * d * d / 64); }
function overhang(l, a) {
  var EI = pumpEI(), F = PUMP.F;
  var thB = -F * a * l / (3 * EI);
  var yrot = thB * a;
  var ycant = -F * a * a * a / (3 * EI);
  var yC = yrot + ycant;
  return { l: l, a: a, thB: thB, yrot: yrot, ycant: ycant, yC: yC, share: -yC / PUMP.clearance };
}
/* The deflected shape at x mm from A: the span bows up under the moment F a
   at B, and the overhang leaves B along the tilt and bends as a cantilever. */
function overhangShape(l, a, x) {
  var EI = pumpEI(), F = PUMP.F;
  if (x <= l) return F * a * x * (l * l - x * x) / (6 * l * EI);
  var s = x - l;
  return (-F * a * l * s / 3 - F * (a * s * s / 2 - s * s * s / 6)) / EI;
}

/* Piece: a longer jib boom. L11 Example 2: a steel rectangular tube, 80 mm
   wide, 160 mm tall, 5 mm wall, a cantilever from a rigid pillar with the
   hoist's F = 1.5 kN at its tip and its own weight q = -rho g A along it;
   the crane maker limits the tip deflection to l/250. Only the reach l
   changes. L11, slides 9 and 15: y1 = -F l^3/(3EI), y2 = q l^4/(8EI). */
var BOOM = { F: 1500, E: 207000, b: 80, h: 160, t: 5, rho: 7850, g: 9.81, l: 3000, limit: 250 };
function boomI() {
  var b = BOOM.b, h = BOOM.h, bi = b - 2 * BOOM.t, hi = h - 2 * BOOM.t;
  return (b * h * h * h - bi * hi * hi * hi) / 12;
}
function boomQ() {                            // N/mm, negative downward
  var b = BOOM.b, h = BOOM.h, bi = b - 2 * BOOM.t, hi = h - 2 * BOOM.t;
  return -BOOM.rho * BOOM.g * (b * h - bi * hi) / 1e9;
}
function boom(l) {
  var EI = BOOM.E * boomI(), q = boomQ(), F = BOOM.F;
  var y1 = -F * l * l * l / (3 * EI);
  var y2 = q * l * l * l * l / (8 * EI);
  var y = y1 + y2, limit = l / BOOM.limit;
  return { l: l, y1: y1, y2: y2, y: y, limit: limit, passes: -y <= limit, share: y2 / y };
}
// The deflected shape at x mm from the pillar: the two cantilever cases added.
function boomShape(l, x) {
  var EI = BOOM.E * boomI(), q = boomQ(), F = BOOM.F;
  return (-F * x * x * (3 * l - x) / 6 + q * x * x * (6 * l * l - 4 * l * x + x * x) / 24) / EI;
}

/* Piece: your own acrylic beam under a dial gauge. Simple supports l apart, a
   force F at midspan, a b x h section with h in the direction of the load,
   and the deck's E = 3.2 GPa (L12, slide 12). The gauge then reads the
   deflection a modulus of E10 tenths of a GPa would give: inside the
   handbook's 2.8 to 3.3 GPa for 29 to 31, outside for the others. */
var ACRYLIC_E = 3200;                         // N/mm^2
function gauge(p) {
  var r = stream(p, "gauge");
  for (var tries = 1; tries < 200; tries++) {
    var F = pick(r, [4, 5, 6, 8, 10, 12, 15]);
    var l = pick(r, [250, 300, 350, 400, 450, 500]);
    var b = pick(r, [20, 25, 30, 40]);
    var h = pick(r, [4, 5, 6, 8]);
    var E10 = pick(r, [25, 26, 29, 30, 31, 35, 36]);
    var I = b * h * h * h / 12;
    var y = F * l * l * l / (48 * ACRYLIC_E * I);
    var stress = 3 * F * l / (2 * b * h * h);
    // The wrong answers the hints name: I with b and h swapped, the section
    // modulus b h^2/6 in place of I; then a cantilever's coefficient (1/3),
    // the uniform-load case (5/384), I swapped, the span in m, E in Pa.
    var mI = { swap: h * b * b * b / 12, modulus: b * h * h / 6 };
    var mY = { cantilever: 16 * y, uniform: 0.625 * y, swap: y * h * h / (b * b), meters: y / 1e9, pascals: y / 1e6 };
    if (y >= 2 && y <= 20 && 25 * y <= l && stress <= 10 &&
        separated([I].concat(values(mI)), 3) && separated([y].concat(values(mY)), 3)) {
      return { problem: p, tries: tries, F: F, l: l, b: b, h: h, E: ACRYLIC_E, I: I, y: y, stress: stress,
               lo: y * 32 / 33, hi: y * 32 / 28, E10: E10, reading: y * 32 / E10, inside: E10 >= 29 && E10 <= 31,
               mistakesI: mI, mistakesY: mY };
    }
  }
  throw new Error("gauge: no problem for " + p);
}

var W5 = { mulberry32: mulberry32, stream: stream, PUMP: PUMP, pumpEI: pumpEI, overhang: overhang,
           overhangShape: overhangShape, BOOM: BOOM, boom: boom, boomShape: boomShape, gauge: gauge };
if (typeof module !== "undefined" && module.exports) module.exports = W5;
global.W5 = W5;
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
  var a = { x: x, y: y, "font-size": 17, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent); t.textContent = text; return t;
}
// "sym = rest" with the symbol in the deck's math font.
// A symbol in running HTML text, in the same italic serif as the slide's math,
// so that an italic l never reads as a capital I.
function sym(t) { return '<i style="font-family: KaTeX_Math, Times New Roman, serif">' + t + "</i>"; }

function svgSym(parent, x, y, sym, rest, attrs) {
  var t = svgText(parent, x, y, "", attrs);
  var a = svgEl("tspan", { "font-family": "KaTeX_Math, Times New Roman, serif", "font-style": "italic" }, t);
  a.textContent = sym;
  var b = svgEl("tspan", {}, t); b.textContent = rest;
  return t;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
function fmt(v, d) { var s = (Math.abs(v) < 0.5 * Math.pow(10, -d) ? 0 : v).toFixed(d); return s.replace("-", "−"); }
function fmtI(v) { return v % 1 === 0 ? String(v) : v.toFixed(1); }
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
function setChoice(box, value) {
  box.querySelectorAll("input").forEach(function (i) { i.checked = i.value === value; i.parentNode.classList.toggle("picked", i.checked); });
}
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) {
  node.classList.toggle("locked", !!on); node.inert = !!on;
  node.querySelectorAll("input,button").forEach(function (i) { i.disabled = !!on; });
}
// Feedback is built only from this file's own text and numbers, never from
// what a student typed, so it may carry markup.
// Running text with each one-letter symbol marked $x$, set with sym().
function syms(t) { return String(t).replace(/\$([A-Za-z])\$/g, function (m, c) { return sym(c); }); }
function setFb(node, ok, html) { node.innerHTML = syms(html); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
function hideStep(node, on) { lock(node, on); node.hidden = !!on; }
function fbEl() { return el("p", { "class": "fb", "aria-live": "polite" }); }
/* Deck.parseNumber stops at an "e", so "2.44e-9" would read as 2.44. Read
   scientific notation here ("2.44e-9", "2.44E-9", "2.44 x 10^-9"), and
   leave everything else to the engine. */
function readNumber(text) {
  var t = String(text || "").replace(/\u2212/g, "-").replace(/\s+/g, "").replace(/,(?=\d*[eExX\u00d7*])/, ".");
  var m = /^(-?(?:\d+\.?\d*|\.\d+))(?:[eE]|[xX\u00d7*]10\^?)([+-]?\d+)/.exec(t);
  return m ? parseFloat(m[1] + "e" + m[2]) : Deck.parseNumber(text);
}
function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }

/* The pump shaft, side view: bearing A (pin) and B (roller), the impeller at
   C between the two halves of its wear ring, and the deflected shape. The
   deflection and the 0.25 mm clearance share one exaggerated scale. */
function drawOverhang(svg, o) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 600 286");
  var S = 0.85, XB = 380, Y0 = 140, K = 160, R = 34, C = K * PUMP.clearance;
  var xA = XB - S * o.l, xC = XB + S * o.a;
  var px = function (x) { return xA + S * x; };
  var py = function (y) { return Y0 - K * y; };
  svgEl("line", { x1: xA, y1: Y0, x2: xC, y2: Y0, stroke: GRID, "stroke-width": 2, "stroke-dasharray": "6 5" }, svg);
  var d = "", n = 96, L = o.l + o.a;
  for (var i = 0; i <= n; i++) {
    var x = L * i / n;
    d += (i ? " L" : "M") + px(x).toFixed(1) + " " + py(overhangShape(o.l, o.a, x)).toFixed(1);
  }
  svgEl("path", { d: d, fill: "none", stroke: BLUE, "stroke-width": 7, "stroke-linecap": "round" }, svg);
  // Bearings: a pin at A, a roller at B.
  svgEl("path", { d: "M" + xA + " " + (Y0 + 5) + " l-12 20 h24 Z", fill: "#fff", stroke: INK, "stroke-width": 2.2 }, svg);
  svgEl("path", { d: "M" + XB + " " + (Y0 + 5) + " l-12 16 h24 Z", fill: "#fff", stroke: INK, "stroke-width": 2.2 }, svg);
  svgEl("circle", { cx: XB - 6, cy: Y0 + 26, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.8 }, svg);
  svgEl("circle", { cx: XB + 6, cy: Y0 + 26, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.8 }, svg);
  svgText(svg, xA, Y0 + 52, "A", { "text-anchor": "middle", "font-weight": 700, "font-size": 20 });
  svgText(svg, XB, Y0 + 52, "B", { "text-anchor": "middle", "font-weight": 700, "font-size": 20 });
  // The wear ring, then the impeller, stopped at the ring if it reaches it.
  svgEl("rect", { x: xC - 17, y: Y0 - R - C - 9, width: 34, height: 9, fill: "#c4cad6" }, svg);
  svgEl("rect", { x: xC - 17, y: Y0 + R + C, width: 34, height: 9, fill: "#c4cad6" }, svg);
  var rubs = o.share >= 1;
  var yc = Math.min(Y0 + C, py(o.yC));
  svgEl("rect", { x: xC - 6, y: yc - R, width: 12, height: 2 * R, rx: 3, fill: rubs ? RED : VIOLET }, svg);
  svgText(svg, xC + 22, yc + 7, "C", { "font-weight": 700, "font-size": 20 });
  svgText(svg, xC + 22, Y0 + R + C + 10, "wear ring", { "font-size": 17, fill: MUTED });
  // The water's push on the impeller.
  svgEl("line", { x1: xC, y1: 6, x2: xC, y2: Y0 - R - C - 24, stroke: RED, "stroke-width": 4 }, svg);
  svgEl("path", { d: "M" + (xC - 7) + " " + (Y0 - R - C - 26) + " l7 13 l7 -13 Z", fill: RED }, svg);
  svgSym(svg, xC - 10, 26, "F", " = 600 N", { "text-anchor": "end", fill: RED, "font-size": 20 });
  // Dimensions.
  var yd = 268;
  [[xA, XB, "l", " = " + o.l + " mm"], [XB, xC, "a", " = " + o.a + " mm"]].forEach(function (m) {
    svgEl("line", { x1: m[0], y1: yd, x2: m[1], y2: yd, stroke: MUTED, "stroke-width": 1.5 }, svg);
    svgEl("line", { x1: m[0], y1: yd - 6, x2: m[0], y2: yd + 6, stroke: MUTED, "stroke-width": 1.5 }, svg);
    svgEl("line", { x1: m[1], y1: yd - 6, x2: m[1], y2: yd + 6, stroke: MUTED, "stroke-width": 1.5 }, svg);
    svgSym(svg, (m[0] + m[1]) / 2, yd - 8, m[2], m[3], { "text-anchor": "middle", "font-size": 19 });
  });
  svgText(svg, 6, 22, "Deflection and clearance", { "font-size": 16, fill: MUTED });
  svgText(svg, 6, 42, "share one exaggerated scale.", { "font-size": 16, fill: MUTED });
}

/* The acrylic beam: simple supports, the force at midspan, the gauge under
   midspan, and the section with b across and h along the load. */
function drawGauge(svg, P) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 620 196");
  var X0 = 30, X1 = 390, XM = (X0 + X1) / 2, Y = 76;
  svgEl("rect", { x: X0, y: Y, width: X1 - X0, height: 8, fill: "#dff0f7", stroke: INK, "stroke-width": 1.5 }, svg);
  svgEl("path", { d: "M" + X0 + " " + (Y + 8) + " l-11 18 h22 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("path", { d: "M" + X1 + " " + (Y + 8) + " l-11 14 h22 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("circle", { cx: X1 - 6, cy: Y + 27, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.6 }, svg);
  svgEl("circle", { cx: X1 + 6, cy: Y + 27, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.6 }, svg);
  svgEl("line", { x1: XM, y1: 8, x2: XM, y2: Y - 12, stroke: RED, "stroke-width": 4 }, svg);
  svgEl("path", { d: "M" + (XM - 7) + " " + (Y - 14) + " l7 13 l7 -13 Z", fill: RED }, svg);
  svgSym(svg, XM + 12, 30, "F", " = " + P.F + " N", { fill: RED, "font-size": 20 });
  // The dial gauge under midspan, its plunger on the beam.
  svgEl("line", { x1: XM, y1: Y + 9, x2: XM, y2: Y + 30, stroke: INK, "stroke-width": 3 }, svg);
  svgEl("circle", { cx: XM, cy: Y + 52, r: 21, fill: "#fff", stroke: INK, "stroke-width": 2.5 }, svg);
  svgEl("line", { x1: XM, y1: Y + 52, x2: XM + 12, y2: Y + 42, stroke: RED, "stroke-width": 2.5 }, svg);
  svgText(svg, XM + 30, Y + 59, "dial gauge", { "font-size": 17, fill: MUTED });
  var yd = 182;
  svgEl("line", { x1: X0, y1: yd, x2: X1, y2: yd, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: X0, y1: yd - 6, x2: X0, y2: yd + 6, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: X1, y1: yd - 6, x2: X1, y2: yd + 6, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgSym(svg, XM, yd - 8, "l", " = " + P.l + " mm", { "text-anchor": "middle", "font-size": 19 });
  // The section, 2.2 px per mm, with the load direction above it.
  var SX = 478, SY = 96, k = 2, w = k * P.b, t = k * P.h;
  svgText(svg, SX, 22, "Section", { "text-anchor": "middle", "font-size": 17, fill: MUTED });
  svgEl("line", { x1: SX, y1: 34, x2: SX, y2: SY - t / 2 - 14, stroke: RED, "stroke-width": 2.5 }, svg);
  svgEl("path", { d: "M" + (SX - 5) + " " + (SY - t / 2 - 15) + " l5 10 l5 -10 Z", fill: RED }, svg);
  svgEl("rect", { x: SX - w / 2, y: SY - t / 2, width: w, height: t, fill: "#dff0f7", stroke: INK, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: SX - w / 2, y1: SY + t / 2 + 12, x2: SX + w / 2, y2: SY + t / 2 + 12, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgSym(svg, SX, SY + t / 2 + 34, "b", " = " + P.b + " mm", { "text-anchor": "middle", "font-size": 18 });
  svgEl("line", { x1: SX + w / 2 + 10, y1: SY - t / 2, x2: SX + w / 2 + 10, y2: SY + t / 2, stroke: MUTED, "stroke-width": 1.5 }, svg);
  svgSym(svg, SX + w / 2 + 16, SY + 6, "h", " = " + P.h + " mm", { "font-size": 18 });
}

/* The boom from the pillar with its deflected shape (exaggerated) and the
   limit at its tip; below, the tip force's part and the own weight's part as
   one stacked bar, against the limit. */
function drawBoom(svg, o) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 600 300");
  var X0 = 54, S = 0.115, Y0 = 52, K = 2, xt = X0 + S * o.l;
  svgEl("rect", { x: 26, y: 26, width: 28, height: 150, fill: "#dfe3ea", stroke: INK, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: X0, y1: Y0, x2: xt, y2: Y0, stroke: GRID, "stroke-width": 2, "stroke-dasharray": "6 5" }, svg);
  var d = "";
  for (var i = 0; i <= 60; i++) {
    var x = o.l * i / 60;
    d += (i ? " L" : "M") + (X0 + S * x).toFixed(1) + " " + (Y0 - K * boomShape(o.l, x)).toFixed(1);
  }
  svgEl("path", { d: d, fill: "none", stroke: BLUE, "stroke-width": 8 }, svg);
  var yt = Y0 - K * o.y, yl = Y0 + K * o.limit;
  svgEl("line", { x1: xt - 18, y1: yl, x2: xt + 18, y2: yl, stroke: o.passes ? "#1d6b40" : RED, "stroke-width": 3 }, svg);
  svgEl("line", { x1: xt, y1: yt + 6, x2: xt, y2: yt + 30, stroke: RED, "stroke-width": 3.5 }, svg);
  svgEl("path", { d: "M" + (xt - 6) + " " + (yt + 28) + " l6 11 l6 -11 Z", fill: RED }, svg);
  svgSym(svg, xt - 10, yt + 36, "F", " = 1.5 kN", { "text-anchor": "end", "font-size": 18, fill: RED });
  // The stacked bar, 12 px per mm of tip deflection.
  var B = 12, by = 206;
  var w1 = -B * o.y1, w2 = -B * o.y2, xl = X0 + B * o.limit;
  svgEl("rect", { x: X0, y: by, width: w1, height: 30, fill: RED, "fill-opacity": 0.75 }, svg);
  svgEl("rect", { x: X0 + w1, y: by, width: w2, height: 30, fill: VIOLET, "fill-opacity": 0.75 }, svg);
  svgEl("line", { x1: xl, y1: by - 16, x2: xl, y2: by + 44, stroke: o.passes ? "#1d6b40" : RED, "stroke-width": 2.5, "stroke-dasharray": "6 4" }, svg);
  svgText(svg, xl + 6, by - 4, "limit " + fmt(o.limit, 1) + " mm", { "font-size": 17, fill: o.passes ? "#1d6b40" : RED });
  svgText(svg, X0, by - 10, "Tip deflection", { "font-size": 17, fill: MUTED });
  svgEl("rect", { x: X0, y: by + 46, width: 14, height: 14, fill: RED, "fill-opacity": 0.75 }, svg);
  svgText(svg, X0 + 20, by + 58, "tip force", { "font-size": 17 });
  svgEl("rect", { x: X0 + 120, y: by + 46, width: 14, height: 14, fill: VIOLET, "fill-opacity": 0.75 }, svg);
  svgText(svg, X0 + 140, by + 58, "own weight", { "font-size": 17 });
  svgText(svg, 74, 22, "Deflection exaggerated. The short line at the tip marks the limit.", { "font-size": 16, fill: MUTED });
}

/* ================================================================ L11 pieces */

/* A longer boom: decide whether 20 percent more reach still passes, then
   slide the reach and watch the two parts add against the limit. */
Deck.piece("week05-l11-boom", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img", "aria-label": "The boom as a cantilever from the pillar with its deflected shape and the limit at its tip, above one bar made of the tip force's part and the own weight's part of the tip deflection, against the limit" });
  var read = el("p", { "class": "read", "aria-live": "polite" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-l" }); lab.innerHTML = "Reach, " + sym("l");
  var slider = el("input", { id: api.id + "-l", type: "range", min: "2000", max: "4500", step: "100", value: String(st.l || BOOM.l) });
  var out = el("output", { "for": api.id + "-l" });
  var badge = el("span", { "class": "badge" }, "Done");
  [lab, slider, out, badge].forEach(function (n) { row.appendChild(n); });
  var pred = choiceGroup(api.id + "-pred", [["pass", "Yes, it still passes"], ["fail", "No, it fails"]], st.prediction,
    function (v) { st.prediction = v; api.save(); unlock(); update(); });
  var fb = fbEl();
  [svg, read, row].forEach(function (n) { fig.appendChild(n); });
  [pred, fb].forEach(function (n) { ctl.appendChild(n); });
  function unlock() { lock(row, !st.prediction); }
  function update() {
    var l = parseInt(slider.value, 10), o = boom(l);
    out.textContent = fmt(l / 1000, 1) + " m";
    drawBoom(svg, o);
    read.innerHTML = "Reach " + fmt(l / 1000, 1) + " m: the tip force gives " + fmt(-o.y1, 2) + " mm and the own weight " +
      fmt(-o.y2, 2) + " mm, " + fmt(-o.y, 2) + " mm in all, against " + sym("l") + "/250 = " + fmt(o.limit, 1) + " mm: " +
      (o.passes ? "inside, with " + fmt(o.limit + o.y, 2) + " mm to spare." : "past it by " + fmt(-o.y - o.limit, 2) + " mm.") +
      " The weight is " + fmt(100 * o.share, 0) + " percent of the total.";
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the slider."); return; }
    if (st.seen) {
      var right = st.prediction === "fail";
      setFb(fb, right, (right ? "As you predicted: " : "You predicted it would still pass. ") +
        "at 3.6 m the tip moves 17.15 mm, past the 14.4 mm limit. The force's part grows with the cube of the reach " +
        "and the weight's with its fourth power, but the limit only in proportion, so this boom passes up to about 3.3 m.");
      api.done();
    } else {
      setFb(fb, null, "Now slide the reach to 3.6 m.");
    }
  }
  slider.addEventListener("input", function () {
    st.l = parseInt(slider.value, 10); if (st.l >= 3600) st.seen = true; api.save(); update();
  });
  unlock(); update();
});

/* ================================================================ L12 pieces */

/* Spread the bearings or shorten the overhang: choose, then try both. */
Deck.piece("week05-l12-overhang", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img", "aria-label": "The pump shaft on bearings A and B with the impeller C on the overhang, its deflected shape, and the wear ring around the impeller" });
  var read = el("p", { "class": "read", "aria-live": "polite" });
  function sliderRow(name, label, min, max, value) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": api.id + "-" + name }); lab.innerHTML = label;
    var inp = el("input", { id: api.id + "-" + name, type: "range", min: String(min), max: String(max), step: "10", value: String(value) });
    var out = el("output", { "for": api.id + "-" + name });
    row.appendChild(lab); row.appendChild(inp); row.appendChild(out);
    return { row: row, inp: inp, out: out };
  }
  var span = sliderRow("l", "Bearing span, " + sym("l"), 100, 400, st.l || PUMP.l);
  var over = sliderRow("a", "Overhang, " + sym("a"), 40, 200, st.a || PUMP.a);
  var reset = el("button", { type: "button" }, "Back to Example 1: 200 mm and 120 mm");
  var badge = el("span", { "class": "badge" }, "Done");
  var foot = el("div", { "class": "row" });
  foot.appendChild(reset); foot.appendChild(badge);
  var sliders = el("div", { "class": "piece-step" });
  [span.row, over.row].forEach(function (n) { sliders.appendChild(n); });
  sliders.style.display = "flex"; sliders.style.flexDirection = "column"; sliders.style.gap = "6px";
  var LABEL = { spread: "spread the bearings", short: "shorten the overhang" };
  var pred = choiceGroup(api.id + "-pred", [["spread", "Spread the bearings"], ["short", "Shorten the overhang"]],
    st.prediction, function (v) { st.prediction = v; api.save(); unlock(); update(); });
  var fb = fbEl();
  [svg, read, sliders, foot].forEach(function (n) { fig.appendChild(n); });
  [pred, fb].forEach(function (n) { ctl.appendChild(n); });
  function unlock() { lock(sliders, !st.prediction); lock(reset, !st.prediction); }
  function update() {
    var l = parseInt(span.inp.value, 10), a = parseInt(over.inp.value, 10);
    var o = overhang(l, a);
    span.out.textContent = l + " mm"; over.out.textContent = a + " mm";
    drawOverhang(svg, o);
    var share = o.share >= 1 ? "more than its 0.25 mm clearance, so it rubs the wear ring"
                             : fmt(100 * o.share, 0) + " percent of its 0.25 mm clearance";
    read.innerHTML = "The impeller moves " + fmt(-o.yC, 3) + " mm, " + share + ": " + fmt(-o.yrot, 3) +
      " mm from the tilt at B and " + fmt(-o.ycant, 3) + " mm from the overhang bending. Bearing B tilts " +
      fmt(-o.thB, 5) + " rad" + (-o.thB > PUMP.tilt ? ", more than the 0.001 rad it tolerates." : "; it tolerates 0.001 rad.");
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the sliders."); return; }
    if (st.triedL && st.triedA) {
      var right = st.prediction === "short";
      setFb(fb, right, (right ? "As you predicted: " : "You chose " + LABEL[st.prediction] + ". ") +
        "shortening the overhang helps, and spreading the bearings makes it worse. From Example 1, a span 50 mm " +
        "longer moves the impeller 16 percent more; an overhang 50 mm shorter moves it 71 percent less.");
      api.done();
    } else if (!st.triedL && !st.triedA) {
      setFb(fb, null, "Now move bearing A away from B with the span slider, then shorten the overhang, and watch the impeller.");
    } else if (!st.triedL) {
      setFb(fb, null, "Now move bearing A farther from B: a span longer than 200 mm.");
    } else {
      setFb(fb, null, "Now shorten the overhang below 120 mm.");
    }
  }
  span.inp.addEventListener("input", function () {
    st.l = parseInt(span.inp.value, 10); if (st.l > PUMP.l) st.triedL = true; api.save(); update();
  });
  over.inp.addEventListener("input", function () {
    st.a = parseInt(over.inp.value, 10); if (st.a < PUMP.a) st.triedA = true; api.save(); update();
  });
  reset.addEventListener("click", function () {
    span.inp.value = String(PUMP.l); over.inp.value = String(PUMP.a); st.l = PUMP.l; st.a = PUMP.a; api.save(); update();
  });
  unlock(); update();
});

/* Your own acrylic beam: I, then the gauge reading, then whether a reading
   lies inside the band the handbook range of E allows. */
Deck.piece("week05-l12-gauge", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "The beam on two simple supports with the force at midspan and the dial gauge under midspan, and its section, b wide and h deep in the direction of the load" });
  function inputRow(label, unit, name) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": api.id + "-" + name }); lab.innerHTML = label;
    var inp = el("input", { id: api.id + "-" + name, type: "text", inputmode: "decimal", autocomplete: "off" });
    var u = el("span", { "class": "read" }, unit);
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp); row.appendChild(u); row.appendChild(b);
    return { row: row, inp: inp, btn: b };
  }
  var s1 = inputRow("Second moment of area, " + sym("I") + " =", "mm⁴", "i");
  var fb1 = fbEl();
  var s2 = inputRow("Gauge reading, |" + sym("y") + "| =", "mm", "y");
  var fb2 = fbEl();
  var step2 = el("div", { "class": "piece-step" });
  step2.appendChild(s2.row); step2.appendChild(fb2);
  var says = el("p", { "class": "read" });
  var verdict = choiceGroup(api.id + "-v", [["in", "Inside the range"], ["out", "Outside it"]], null, function (v) { judge(v); });
  var fb3 = fbEl();
  var step3 = el("div", { "class": "piece-step" });
  [says, verdict, fb3].forEach(function (n) { step3.appendChild(n); });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another beam");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  var sol = el("p", { "class": "read" }); sol.hidden = true; sol.style.fontSize = "15px";
  [head, svg, s1.row, fb1, step2, step3].forEach(function (n) { fig.appendChild(n); });
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var I_HINT = {
    swap: "$b$ and $h$ are swapped. The depth $h$, the side the load bends the beam across, is the one cubed.",
    modulus: "That is the section modulus $b$ $h$²/6, which gives stress. Deflection needs the second moment of area."
  };
  var Y_HINT = {
    cantilever: "That uses a cantilever's coefficient, 1/3. This beam sits on two simple supports with the force at midspan.",
    uniform: "That is the uniform-load case, 5/384. The gauge's beam carries one force, at midspan.",
    swap: "That uses $I$ with $b$ and $h$ swapped. Use the $I$ you checked above.",
    meters: "The span went in meters with the section in mm. Put every length in mm, with $E$ in N/mm².",
    pascals: "$E$ went in as pascals with the lengths in mm. In N and mm, $E$ = 3.2 GPa = 3200 N/mm²."
  };
  function setup() {
    var p = api.problem();
    P = gauge(p);
    if (st.problem !== p) { st.problem = p; st.i = null; st.y = null; st.verdict = null; st.verdictFb = ""; st.shown = false; api.save(); }
    head.innerHTML = syms("Problem " + p + ": an acrylic beam " + P.b + " mm wide and " + P.h + " mm deep, on simple supports " +
      P.l + " mm apart, carries " + P.F + " N at midspan. Use $E$ = 3.2 GPa.");
    drawGauge(svg, P);
    s1.inp.value = st.i ? st.i.text : ""; s2.inp.value = st.y ? st.y.text : "";
    setFb(fb1, st.i ? st.i.ok : null, st.i ? st.i.fb : "");
    setFb(fb2, st.y ? st.y.ok : null, st.y ? st.y.fb : "");
    says.innerHTML = syms("On the bench the gauge reads " + fmt(P.reading, 2) + " mm. Is that inside the band that $E$ = 2.8 to 3.3 GPa allows?");
    setChoice(verdict, st.verdict);
    setFb(fb3, st.verdict ? st.verdictOk : null, st.verdict ? st.verdictFb : "");
    lock(step2, !(st.i && st.i.ok) && !st.shown);
    hideStep(step3, !(st.y && st.y.ok) && !st.shown);
    sol.hidden = true;
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  s1.btn.addEventListener("click", function () {
    var r = Deck.classify(readNumber(s1.inp.value), P.I, mistakes(P.mistakesI, I_HINT), {
      units: "Off by a factor of 1000: give $I$ in mm⁴, with $b$ and $h$ in mm.",
      sign: "$I$ is positive.",
      generic: "For a rectangle, $I$ = $b$ $h$³/12, with $h$ the depth in the direction of the load."
    });
    var text = r.ok ? "Right: $I$ = " + fmtI(P.I) + " mm⁴." : r.hint;
    st.i = { text: s1.inp.value, ok: r.ok, fb: text }; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok && !st.shown);
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var r = Deck.classify(readNumber(s2.inp.value), P.y, mistakes(P.mistakesY, Y_HINT), {
      units: "Off by a factor of 1000: $E$ = 3.2 GPa is 3200 N/mm², and the reading is in mm.",
      sign: "The gauge reads the size of the deflection: enter it as a positive number.",
      generic: "Simple supports with the force at midspan: |$y$| = $F$ $l$³/(48$E$$I$), every length in mm and $E$ in N/mm²."
    });
    var text = r.ok ? "Right: the gauge should read " + fmt(P.y, 2) + " mm." : r.hint;
    st.y = { text: s2.inp.value, ok: r.ok, fb: text }; api.save();
    setFb(fb2, r.ok, text);
    hideStep(step3, !r.ok && !st.shown);
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  function judge(v) {
    st.verdict = v;
    var right = (v === "in") === P.inside;
    var band = "$E$ from 3.3 to 2.8 GPa puts the reading between " + fmt(P.lo, 2) + " and " + fmt(P.hi, 2) + " mm, so " +
      fmt(P.reading, 2) + " mm is " + (P.inside ? "inside the band: the model need not be wrong." :
      "outside it. Check the span, the load and the supports before trusting the model.");
    var text = (right ? "Right. " : "Not this time. ") + band;
    st.verdictFb = text; st.verdictOk = right;
    if (right) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb3, right, text);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  showSol.addEventListener("click", function () {
    st.shown = true; api.save();
    sol.hidden = false;
    sol.innerHTML = syms("1. $I$ = $b$ $h$<sup>3</sup>/12 = (" + P.b + ")(" + P.h + ")<sup>3</sup>/12 = " + fmtI(P.I) +
      " mm<sup>4</sup>, with $h$, the depth, in the direction of the load.<br>2. |$y$| = $F$ $l$<sup>3</sup>/(48$E$$I$) = (" + P.F + ")(" + P.l +
      ")<sup>3</sup>/[48(3200)(" + fmtI(P.I) + ")] = " + fmt(P.y, 2) + " mm, with $E$ = 3.2 GPa = 3200 N/mm<sup>2</sup>.<br>" +
      "3. |$y$| goes as 1/$E$: " + fmt(P.lo, 2) + " mm at 3.3 GPa and " + fmt(P.hi, 2) + " mm at 2.8 GPa, so a reading of " +
      fmt(P.reading, 2) + " mm is " + (P.inside ? "inside" : "outside") + " that band.");
    lock(step2, false); hideStep(step3, false);
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
