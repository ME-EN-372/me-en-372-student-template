/* Week 2 interactive pieces for the L3 and L4 presentations.

   The top half is pure arithmetic with no page access: the seeded problem
   generators and the answer checks. checks/check_week02.py runs it under
   Node for every problem number, 0 to 9999, and compares each result with
   its own Python version. The bottom half draws the pieces and wires them
   to ../../../assets/deck/deck.js, which saves their state in the browser.

   Units: forces in N, lengths in mm inside the generators; shown in kN, mm
   or m, and N m. Shigley's convention: loads positive upward, positive V
   turns a slice clockwise, positive M sags the member. */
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
var SALT = { shaft: 0x5EED0B, critical: 0xC217, arm: 0xA4D };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
function range(a, b, step) { var out = []; for (var v = a; v <= b; v += step) out.push(v); return out; }
// True when every pair differs by at least pct percent of the larger (integers, exact).
function separated(values, pct) {
  for (var i = 0; i < values.length; i++) for (var j = i + 1; j < values.length; j++) {
    if (100 * Math.abs(values[i] - values[j]) < pct * Math.max(Math.abs(values[i]), Math.abs(values[j]))) return false;
  }
  return true;
}

/* A simply supported beam: pin at x = 0, roller at x = L, point loads {x, P}
   (P positive up). Returns reactions, the shear on each span and the moment
   at each load, all scaled by L so that integer inputs stay integers:
   RA_L = R_A L (N mm), V_L[k] = V L on span k, M_L[j] = M L at load j. */
function solveBeam(L, loads) {
  var sumP = 0, sumPx = 0;
  loads.forEach(function (ld) { sumP += ld.P; sumPx += ld.P * ld.x; });
  var RB_L = -sumPx;
  var RA_L = -L * sumP - RB_L;
  var V_L = [RA_L], M_L = [], run = 0;
  loads.forEach(function (ld, j) {
    var m = RA_L * ld.x;
    for (var i = 0; i < j; i++) m += L * loads[i].P * (ld.x - loads[i].x);
    M_L.push(m);
    run += ld.P;
    V_L.push(RA_L + L * run);
  });
  return { RA_L: RA_L, RB_L: RB_L, V_L: V_L, M_L: M_L };
}

/* Piece: your own shaft. Two belt pulls, both down, between two bearings. */
function shaftCandidates(L, a, b, F1, F2) {
  var RA_L = F1 * (L - a) + F2 * (L - b), RB_L = F1 * a + F2 * b;
  var M1 = RA_L * a, M2 = RB_L * (L - b);
  return {
    RA_L: RA_L, RB_L: RB_L, M1: M1, M2: M2,
    // R_A and its wrong versions, all scaled by 2L (N mm).
    ra: { right: 2 * RA_L, swap: 2 * RB_L, half: (F1 + F2) * L, total: 2 * (F1 + F2) * L, one: 2 * F1 * (L - a) },
    // The largest M and its wrong versions, all scaled by L (N mm^2).
    m: { right: Math.max(M1, M2), other: Math.min(M1, M2), swapA: RB_L * a, swapB: RA_L * (L - b),
         Fa: F1 * a * L, Fb: F2 * (L - b) * L }
  };
}
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }
function shaft(p) {
  var r = stream(p, "shaft");
  for (var tries = 1; tries < 200; tries++) {
    var L = pick(r, [300, 350, 400, 450, 500, 600]);
    var a = L * pick(r, [15, 20, 25, 30, 35]) / 100;
    var b = L * pick(r, [55, 60, 65, 70, 75, 80, 85]) / 100;
    var F1 = pick(r, range(600, 3000, 200));
    var F2 = pick(r, range(600, 3000, 200));
    var c = shaftCandidates(L, a, b, F1, F2);
    if (10 * Math.abs(c.M1 - c.M2) >= Math.max(c.M1, c.M2) && separated(values(c.ra), 4) && separated(values(c.m), 4)) {
      // R_L (N mm) / (L 1000) is kN; M scaled by L (N mm^2) / (L 1000) is N m.
      var D = L * 1000;
      return {
        problem: p, tries: tries, L: L, a: a, b: b, F1: F1, F2: F2,
        RA: c.RA_L / D, RB: c.RB_L / D,
        M1: c.M1 / D, M2: c.M2 / D, Mmax: Math.max(c.M1, c.M2) / D,
        where: c.M1 > c.M2 ? "p1" : "p2",
        mistakesRA: { swap: c.RB_L / D, half: (F1 + F2) / 2000, total: (F1 + F2) / 1000, one: F1 * (L - a) / D },
        mistakesM: { other: Math.min(c.M1, c.M2) / D, swapA: c.RB_L * a / D, swapB: c.RA_L * (L - b) / D,
                     Fa: F1 * a / 1000, Fb: F2 * (L - b) / 1000 }
      };
    }
  }
  throw new Error("shaft: no problem for " + p);
}

/* Piece: tap the critical section. Two or three point loads on a simply
   supported shaft; the first points down, a later one may point up. */
function critical(p) {
  var r = stream(p, "critical");
  for (var tries = 1; tries < 200; tries++) {
    var L = pick(r, [600, 800, 1000, 1200]);
    var n = 2 + (r() % 2);
    var ks = [], guard = 0;
    while (ks.length < n && guard < 50) {
      guard++;
      var k = 1 + (r() % 9);
      var ok = true;
      for (var i = 0; i < ks.length; i++) if (Math.abs(ks[i] - k) < 2) ok = false;
      if (ok) ks.push(k);
    }
    if (ks.length < n) continue;
    ks.sort(function (x, y) { return x - y; });
    var loads = [];
    for (var j = 0; j < n; j++) {
      var F = 500 * (1 + (r() % 6));
      var up = j > 0 && (r() % 10) < 3;
      loads.push({ x: L * ks[j] / 10, P: up ? F : -F });
    }
    var s = solveBeam(L, loads);
    var mags = s.M_L.map(Math.abs);
    var best = 0;
    for (j = 1; j < n; j++) if (mags[j] > mags[best]) best = j;
    var second = 0;
    for (j = 0; j < n; j++) if (j !== best && mags[j] > second) second = mags[j];
    var spansNonzero = s.V_L.every(function (v) { return v !== 0; });
    if (s.RA_L !== 0 && s.RB_L !== 0 && spansNonzero && mags[best] > 0 && 10 * mags[best] >= 12 * second) {
      return { problem: p, tries: tries, L: L, loads: loads, RA_L: s.RA_L, RB_L: s.RB_L, V_L: s.V_L, M_L: s.M_L, best: best };
    }
  }
  throw new Error("critical: no problem for " + p);
}
/* The sections a student can tap, left to right: bearing A, then for each
   load the middle of the span before it and the load itself, then the middle
   of the last span and bearing B. */
function sections(c) {
  var out = [{ x: 0, kind: "support", name: "bearing A" }];
  var xs = [0].concat(c.loads.map(function (l) { return l.x; }), [c.L]);
  c.loads.forEach(function (ld, j) {
    out.push({ x: (xs[j] + xs[j + 1]) / 2, kind: "span", span: j });
    out.push({ x: ld.x, kind: "load", load: j });
  });
  out.push({ x: (xs[c.loads.length] + c.L) / 2, kind: "span", span: c.loads.length });
  out.push({ x: c.L, kind: "support", name: "bearing B" });
  return out;
}
function criticalVerdict(c, s) {
  if (s.kind === "support") return "support";
  if (s.kind === "span") {
    var big = 0;
    for (var k = 1; k < c.V_L.length; k++) if (Math.abs(c.V_L[k]) > Math.abs(c.V_L[big])) big = k;
    return s.span === big ? "span-max-shear" : "span";
  }
  if (s.load === c.best) return "right";
  var before = c.V_L[s.load], after = c.V_L[s.load + 1];
  return (before > 0) !== (after > 0) ? "smaller-peak" : "no-sign-change";
}

/* Piece: check the tool. A monitor arm clamped to a desk. */
var G = 9.81;
function arm(p) {
  var r = stream(p, "arm");
  var m2 = 6 + (r() % 13);           // half kilograms: 3.0 to 9.0 kg
  var l20 = 5 + (r() % 8);           // twentieths of a meter: 0.25 to 0.60 m
  var tool = pick(r, ["right", "right", "nog", "half", "cm"]);
  var m = m2 / 2, l = l20 / 20, W = m * G, M = W * l;
  var says = { right: M, nog: m * l, half: W * l / 2, cm: W * (l * 100) }[tool];
  return { problem: p, m: m, l: l, W: W, M: M, tool: tool, says: says,
           mistakes: { nog: m * l, cm: W * (l * 100), half: W * l / 2, g10: m * 10 * l } };
}

/* Piece: turn pulley 2's belt. The L3 countershaft: 400 mm span, 1.8 kN down
   at 100 mm, 1.2 kN at b, down or up. Returns values in kN and N m. */
function belt(dir, b) {
  var loads = [{ x: 100, P: -1800 }, { x: b, P: dir === "up" ? 1200 : -1200 }];
  var s = solveBeam(400, loads);
  var M = s.M_L.map(function (v) { return v / (400 * 1000); });
  var best = Math.abs(M[0]) >= Math.abs(M[1]) ? 0 : 1;
  return { RA: s.RA_L / 400000, RB: s.RB_L / 400000, V: s.V_L.map(function (v) { return v / 400000; }),
           M: M, best: best, Mmax: M[best], loads: loads, L: 400 };
}

/* Piece: pile or spread the books (the existing slide). P = 200 N centered
   over a width b on a 0.8 m shelf; M at midspan = Pl/4 - Pb/8. */
function books(f) { var P = 200, l = 0.8; return P * l / 4 - P * (f * l) / 8; }

/* ================================================================ printed lines
   Every number in a worked line is one a student can reproduce from the
   numbers printed beside it. check_week02.py recomputes each result from the
   printed factors, for every problem number.

   fixed(v, d) prints v to d decimals as a calculator rounds it: v is read at
   12 significant digits, then a tie rounds away from zero. toFixed rounds the
   binary value instead, so 80.55 (stored as 80.5499...) would print 80.5.
   For values from 1e-6 to 1e12, and zero. */
function fixed(v, d) {
  var a = Math.abs(v), s = a < 1e-6 ? "0" : a.toPrecision(12);
  var i = s.indexOf("."), whole = i < 0 ? s : s.slice(0, i), frac = i < 0 ? "" : s.slice(i + 1);
  while (frac.length <= d) frac += "0";
  var n = Number(whole + frac.slice(0, d)) + (frac.charAt(d) >= "5" ? 1 : 0);
  var t = String(n);
  while (t.length <= d) t = "0" + t;
  if (d) t = t.slice(0, t.length - d) + "." + t.slice(t.length - d);
  return (v < 0 && n !== 0 ? "−" : "") + t;
}
// A force in N, printed in kN: 1500 is "1.5 kN", 1250 is "1.25 kN".
function kN(n) { return fixed(n / 1000, n % 100 === 0 ? 1 : 2) + " kN"; }

/* The monitor arm's hand calculation. W carries two decimals, as on the L4
   presentation's slide 8 (58.86 N), so W l gives the printed M. */
function armLines(A) {
  var W = fixed(A.W, 2), M = "M = W l = " + W + "(" + fixed(A.l, 2) + ") = " + fixed(A.M, 1) + " N·m.";
  return { right: "Right: " + M + " Now check the tool.",
           solution: "W = m g = " + fixed(A.m, 1) + "(9.81) = " + W + " N. " + M };
}

/* The shaft's worked solution, one string per step. Lengths are in mm, as in
   the problem, so kN times mm gives N·m with no factor of 1000. */
function shaftLines(P) {
  function mm(x) { return fixed(x, x % 1 ? 1 : 0) + " mm"; }
  var RA = fixed(P.RA, 3), RB = fixed(P.RB, 3), M1 = fixed(P.M1, 1), M2 = fixed(P.M2, 1);
  return [
    "1. Moments about B: R_A (" + mm(P.L) + ") = (" + kN(P.F1) + ")(" + mm(P.L - P.a) + ") + (" + kN(P.F2) + ")(" +
      mm(P.L - P.b) + "), so R_A = " + RA + " kN. Then R_B = " + fixed((P.F1 + P.F2) / 1000, 1) + " − " + RA + " = " + RB + " kN.",
    "2. M under pulley 1 = R_A a = (" + RA + " kN)(" + mm(P.a) + ") = " + M1 + " N·m (kN times mm is N·m).",
    "3. M under pulley 2 = R_B (L − b) = (" + RB + " kN)(" + mm(P.L - P.b) + ") = " + M2 + " N·m.",
    "4. The larger, " + (P.where === "p1" ? M1 : M2) + " N·m, is under pulley " + (P.where === "p1" ? 1 : 2) + ": the critical section."
  ];
}

/* The critical-section piece's shear diagram, in the drawing's units (520
   wide; the shaft runs from x = 40 to 480, the axis is at y = 205). Each
   span's step stands at least 12 above or below the axis, so a small V
   still sits clearly on its own side, and carries its value: above a step
   that is up, below one that is down. A label wider than its span (a first
   or last span of a tenth of the shaft) ends at the span's inner end. */
var SHEAR = { X0: 40, X1: 480, axis: 205, tall: 50, least: 12, font: 16 };
function shearSteps(c) {
  var V = c.V_L.map(function (v) { return v / c.L; });                    // N, whole numbers
  var big = Math.max.apply(null, V.map(Math.abs));
  var xs = [0].concat(c.loads.map(function (l) { return l.x; }), [c.L]);
  var px = function (x) { return SHEAR.X0 + (SHEAR.X1 - SHEAR.X0) * x / c.L; };
  return V.map(function (v, k) {
    var h = SHEAR.tall * v / big;
    if (Math.abs(h) < SHEAR.least) h = v < 0 ? -SHEAR.least : SHEAR.least;
    var x0 = px(xs[k]), x1 = px(xs[k + 1]), y = SHEAR.axis - h, narrow = x1 - x0 < 80;
    var first = k === 0, last = k === V.length - 1;
    return { x0: x0, x1: x1, y: y, V: v, label: kN(v),
             lx: narrow && first ? x1 - 3 : narrow && last ? x0 + 3 : (x0 + x1) / 2,
             anchor: narrow && first ? "end" : narrow && last ? "start" : "middle",
             ly: h > 0 ? y - 6 : y + 18 };
  });
}

var W2 = { mulberry32: mulberry32, stream: stream, solveBeam: solveBeam, shaft: shaft, critical: critical,
           sections: sections, criticalVerdict: criticalVerdict, arm: arm, belt: belt, books: books,
           fixed: fixed, kN: kN, armLines: armLines, shaftLines: shaftLines, shearSteps: shearSteps, SHEAR: SHEAR };
if (typeof module !== "undefined" && module.exports) module.exports = W2;
global.W2 = W2;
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
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
var INK = "#14203f", GRID = "#b9bfcc", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6";

/* Draws a beam's loading, shear and moment diagrams into an SVG of width 520.
   spec: {L (mm), loads [{x, P}], V (kN per span), M (N m at each load),
          showM, labels, marker (x in mm), steps (shearSteps(c): the shear
          drawn with a value on each span, in place of V) } */
function drawBeam(svg, spec) {
  clear(svg);
  var X0 = 40, X1 = 480, W = X1 - X0;
  var px = function (x) { return X0 + W * x / spec.L; };
  var showM = spec.showM !== false, sketch = spec.only === "loads", steps = spec.steps;
  // Labeled shear steps need room above and below, so the diagrams sit lower.
  var VY = steps ? SHEAR.axis : 200, MY = steps ? 352 : 330;
  var H = sketch ? 170 : showM ? (steps ? 436 : 400) : (steps ? 286 : 270);
  svg.setAttribute("viewBox", "0 0 520 " + H);
  // Loading: the shaft, a pin at A, a roller at B, arrows for the loads.
  svgEl("rect", { x: X0, y: 64, width: W, height: 8, fill: "#e3e7ef", stroke: INK, "stroke-width": 1.5 }, svg);
  svgEl("path", { d: "M" + X0 + " 72 l-11 19 h22 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("path", { d: "M" + X1 + " 72 l-11 15 h22 Z", fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
  svgEl("circle", { cx: X1 - 6, cy: 91, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.6 }, svg);
  svgEl("circle", { cx: X1 + 6, cy: 91, r: 4, fill: "#fff", stroke: INK, "stroke-width": 1.6 }, svg);
  var t = svgEl("text", { x: X0, y: 116, "font-size": 17, "text-anchor": "middle", fill: INK }, svg); t.textContent = "A";
  t = svgEl("text", { x: X1, y: 116, "font-size": 17, "text-anchor": "middle", fill: INK }, svg); t.textContent = "B";
  spec.loads.forEach(function (ld) {
    var x = px(ld.x), down = ld.P < 0;
    var y0 = down ? 8 : 128, y1 = down ? 60 : 76;
    svgEl("line", { x1: x, y1: y0, x2: x, y2: y1 + (down ? -8 : 8), stroke: RED, "stroke-width": 4 }, svg);
    svgEl("path", { d: down ? "M" + (x - 8) + " " + (y1 - 10) + " L" + x + " " + y1 + " L" + (x + 8) + " " + (y1 - 10) + " Z"
                            : "M" + (x - 8) + " " + (y1 + 10) + " L" + x + " " + y1 + " L" + (x + 8) + " " + (y1 + 10) + " Z", fill: RED }, svg);
    if (spec.labels !== false) {
      var lab = svgEl("text", { x: x + 10, y: down ? 26 : 128, "font-size": 17, fill: RED }, svg);
      lab.textContent = kN(Math.abs(ld.P));
    }
  });
  if (sketch) {
    // Dimensions from bearing A to each load and to bearing B, in mm.
    var dims = spec.loads.map(function (l) { return l.x; }).concat([spec.L]);
    dims.forEach(function (x, i) {
      var y = 128 + 14 * i;
      svgEl("line", { x1: X0, y1: y, x2: px(x), y2: y, stroke: GRID, "stroke-width": 1.5 }, svg);
      svgEl("line", { x1: px(x), y1: y - 5, x2: px(x), y2: y + 5, stroke: GRID, "stroke-width": 1.5 }, svg);
      var d0 = svgEl("text", { x: px(x) - 4, y: y - 2, "font-size": 13, "text-anchor": "end", fill: "#687187" }, svg);
      d0.textContent = (Math.round(x * 10) / 10) + " mm";
    });
    return { px: px, H: H };
  }
  // Shear: a step plot on its own axis, to scale unless labeled steps are given.
  if (!steps) {
    var vmax = Math.max.apply(null, spec.V.map(Math.abs).concat([0.001])), VS = 52 / vmax;
    var xs = [0].concat(spec.loads.map(function (l) { return l.x; }), [spec.L]);
    steps = spec.V.map(function (v, k) { return { x0: px(xs[k]), x1: px(xs[k + 1]), y: VY - VS * v }; });
  }
  // With labeled steps the axis names sit beside their axes, clear of the labels.
  t = svgEl("text", { x: 6, y: spec.steps ? VY + 6 : VY - 52, "font-size": 16, fill: BLUE }, svg); t.textContent = "V";
  svgEl("line", { x1: X0, y1: VY, x2: X1, y2: VY, stroke: GRID, "stroke-width": 1.5 }, svg);
  var d = "M" + X0 + " " + VY;
  steps.forEach(function (s) { d += " L" + s.x0 + " " + s.y + " L" + s.x1 + " " + s.y; });
  d += " L" + X1 + " " + VY;
  svgEl("path", { d: d + " Z", fill: BLUE, "fill-opacity": 0.12, stroke: "none" }, svg);
  svgEl("path", { d: d, fill: "none", stroke: BLUE, "stroke-width": 3 }, svg);
  steps.forEach(function (s) {
    if (!s.label) return;
    var lab = svgEl("text", { x: s.lx, y: s.ly, "font-size": SHEAR.font, "text-anchor": s.anchor, fill: BLUE }, svg);
    lab.textContent = s.label;
  });
  if (showM) {
    var mmax = Math.max.apply(null, spec.M.map(Math.abs).concat([0.001]));
    var MS = 52 / mmax;
    t = svgEl("text", { x: 6, y: spec.steps ? MY + 6 : MY - 52, "font-size": 16, fill: RED }, svg); t.textContent = "M";
    svgEl("line", { x1: X0, y1: MY, x2: X1, y2: MY, stroke: GRID, "stroke-width": 1.5 }, svg);
    var pts = [[0, 0]].concat(spec.loads.map(function (l, j) { return [l.x, spec.M[j]]; }), [[spec.L, 0]]);
    var md = pts.map(function (q, i) { return (i ? "L" : "M") + px(q[0]) + " " + (MY - MS * q[1]); }).join(" ");
    svgEl("path", { d: md + " Z", fill: RED, "fill-opacity": 0.12, stroke: "none" }, svg);
    svgEl("path", { d: md, fill: "none", stroke: RED, "stroke-width": 3 }, svg);
    spec.loads.forEach(function (l, j) {
      var y = MY - MS * spec.M[j];
      svgEl("circle", { cx: px(l.x), cy: y, r: 4.5, fill: RED }, svg);
      var lab = svgEl("text", { x: px(l.x), y: spec.M[j] >= 0 ? y - 9 : y + 22, "font-size": 16, "text-anchor": "middle", fill: RED }, svg);
      lab.textContent = fmt(spec.M[j], 0) + " N·m";
    });
  }
  if (spec.marker !== undefined && spec.marker !== null) {
    svgEl("line", { x1: px(spec.marker), y1: 40, x2: px(spec.marker), y2: H - 10, stroke: VIOLET, "stroke-width": 2.5,
                    "stroke-dasharray": "6 5" }, svg);
    svgEl("circle", { cx: px(spec.marker), cy: 68, r: 7, fill: "none", stroke: VIOLET, "stroke-width": 3 }, svg);
  }
  return { px: px, H: H };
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
// Feedback and solutions are built only from this file's own text and numbers,
// never from what a student typed, so they may carry subscript markup.
function rich(text) { return String(text).replace(/\b([RM])_([AB12])\b/g, "$1<sub>$2</sub>"); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }

/* ================================================================ L3 pieces */

/* Turn pulley 2's belt: predict, then explore direction and position. */
Deck.piece("week02-l3-belt", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img", "aria-label": "The countershaft with its two belt pulls, above its shear and moment diagrams" });
  var ask = el("p", { "class": "read" }, "If pulley 2's belt pulled up instead of down, the largest bending moment would:");
  var pred = choiceGroup(api.id + "-pred", [["grow", "grow"], ["shrink", "shrink"], ["same", "stay the same"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  var controls = el("div", { "class": "controls" });
  var dirRow = el("div", { "class": "row" });
  dirRow.appendChild(el("span", { "class": "read" }, "Belt 2 pulls:"));
  var dir = choiceGroup(api.id + "-dir", [["down", "down"], ["up", "up"]], st.dir || "down", function (v) { st.dir = v; api.save(); update(); });
  dirRow.appendChild(dir);
  var posRow = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-b" }, "Pulley 2 from A:");
  var slider = el("input", { id: api.id + "-b", type: "range", min: "150", max: "350", step: "10", value: String(st.b || 300) });
  var out = el("output", { "for": api.id + "-b" });
  posRow.appendChild(lab); posRow.appendChild(slider); posRow.appendChild(out);
  controls.appendChild(dirRow); controls.appendChild(posRow);
  var read = el("p", { "class": "read" });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [svg, read].forEach(function (n) { fig.appendChild(n); });
  [ask, pred, controls, fb].forEach(function (n) { ctl.appendChild(n); });
  function unlock() { controls.classList.toggle("locked", !st.prediction); slider.disabled = !st.prediction;
    dir.querySelectorAll("input").forEach(function (i) { i.disabled = !st.prediction; }); }
  slider.addEventListener("input", function () { st.b = parseInt(slider.value, 10); api.save(); update(); });
  function update() {
    var b = parseInt(slider.value, 10), d = st.dir || "down";
    var m = belt(d, b);
    out.textContent = b + " mm";
    drawBeam(svg, { L: 400, loads: m.loads, V: m.V, M: m.M });
    read.innerHTML = "R<sub>A</sub> = " + fmt(m.RA, 2) + " kN, R<sub>B</sub> = " + fmt(m.RB, 2) + " kN. M = " + fmt(m.M[0], 0) +
      " N·m under pulley 1 and " + fmt(m.M[1], 0) + " N·m under pulley 2. Largest size: " +
      fmt(Math.abs(m.Mmax), 0) + " N·m, under pulley " + (m.best + 1) + ".";
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the shaft."); return; }
    if (d === "up" && b === 300) {
      var right = st.prediction === "shrink";
      setFb(fb, right, (right ? "As you predicted, it shrinks" : "You predicted it would " + (st.prediction === "grow" ? "grow" : "stay the same") + ". It shrinks") +
        " from 165 to 105 N·m. The upward pull takes load off bearing A, and M under pulley 1 is R_A times 0.1 m.");
      api.done();
    } else if (d === "down" && b === 300) {
      setFb(fb, null, "The lecture's shaft: 165 N·m under pulley 1. Now turn belt 2 to pull up.");
    } else {
      setFb(fb, null, "Move pulley 2 and watch where M peaks: always at a pulley, where V changes sign.");
    }
  }
  unlock(); update();
});

/* Tap the critical section of a seeded shaft, reading only its shear diagram. */
Deck.piece("week02-l3-critical", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "A shaft on two bearings with its loads and its shear diagram" });
  var tapRow = el("div", { "class": "row" });
  var picker = el("div", { "class": "tap", tabindex: "0", role: "slider", "data-keys": "", "aria-label": "Section to check, along the shaft" });
  picker.style.flex = "1";
  var where = el("span", { "class": "read" });
  picker.appendChild(where);
  var check = el("button", { type: "button", "class": "primary" }, "Check this section");
  tapRow.appendChild(picker); tapRow.appendChild(check);
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var again = el("button", { type: "button" }, "Another shaft");
  var badge = el("span", { "class": "badge" }, "Done");
  var foot = el("div", { "class": "row" });
  var count = el("span", { "class": "small" });
  foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  [head, svg].forEach(function (n) { fig.appendChild(n); });
  [tapRow, fb, foot].forEach(function (n) { ctl.appendChild(n); });
  var c, secs, sel, committed;
  function name(s) {
    if (s.kind === "support") return "at " + s.name;
    if (s.kind === "load") return "under the " + kN(Math.abs(c.loads[s.load].P)) + " " + (c.loads[s.load].P < 0 ? "downward" : "upward") + " force, " + fmt(s.x / 1000, 2) + " m from A";
    return "between forces, " + fmt(s.x / 1000, 2) + " m from A";
  }
  function setup() {
    var p = api.problem();
    c = critical(p); secs = sections(c);
    committed = st.problem === p ? st.committed : null;
    if (st.problem !== p) { st.problem = p; st.committed = null; st.tries = 0; api.save(); }
    sel = committed !== null && committed !== undefined ? committed : null;
    head.textContent = "Problem " + p + ": a " + fmt(c.L / 1000, 1) + " m shaft on bearings at A and B. Where is the size of the bending moment largest?";
    picker.setAttribute("aria-valuemin", "0");
    picker.setAttribute("aria-valuemax", String(secs.length - 1));
    draw();
  }
  function draw() {
    var steps = shearSteps(c);
    var M = c.M_L.map(function (v) { return v / (c.L * 1000); });
    var done = committed !== null && committed !== undefined;
    var g = drawBeam(svg, { L: c.L, loads: c.loads, steps: steps, M: M, showM: done, marker: sel === null ? null : secs[sel].x });
    svg.setAttribute("aria-label", "A shaft on two bearings with its loads and its shear diagram. V on each span from A to B: " +
      steps.map(function (s) { return s.label; }).join(", ") + ".");
    // The tap target covers the loading and shear diagrams, labels included.
    var hit = svgEl("rect", { x: 0, y: 0, width: 520, height: SHEAR.axis + SHEAR.tall + 25, fill: "transparent" }, svg);
    hit.addEventListener("click", function (e) {
      // Window to drawing units. The drawing keeps its proportions and is
      // centered in its box, which can be wider than it once M is shown.
      var box = svg.getBoundingClientRect(), sc = Math.min(box.width / 520, box.height / g.H);
      var x = (e.clientX - box.left - (box.width - 520 * sc) / 2) / sc;
      var bestK = 0, bestD = 1e9;
      secs.forEach(function (s, k) { var d0 = Math.abs(g.px(s.x) - x); if (d0 < bestD) { bestD = d0; bestK = k; } });
      sel = bestK; draw(); picker.focus();
    });
    if (sel === null) {
      picker.removeAttribute("aria-valuenow");
      picker.setAttribute("aria-valuetext", "no section chosen");
      where.textContent = "No section chosen yet. Tap the diagram, or use the arrow keys here.";
    } else {
      picker.setAttribute("aria-valuenow", String(sel));
      picker.setAttribute("aria-valuetext", name(secs[sel]));
      where.textContent = "Chosen: " + name(secs[sel]) + ".";
    }
    check.disabled = sel === null;
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  var HINT = {
    "right": "Right. V changes sign here, and this peak is the larger one.",
    "support": "A pin or roller carries no moment, so M is zero at A and at B.",
    "span-max-shear": "This span has the largest shear, but M peaks where V changes sign, at the end of a span.",
    "span": "Between point forces V is constant, so M changes linearly and peaks at a force, not between forces.",
    "smaller-peak": "V changes sign here too, so M has a peak, but a smaller one. Compare the areas under V on each side.",
    "no-sign-change": "V keeps its sign through this force, so M is still rising or falling here. Look for where V changes sign."
  };
  function commit() {
    if (sel === null) return;
    var verdict = criticalVerdict(c, secs[sel]);
    st.tries = (st.tries || 0) + 1;
    if (verdict === "right") { committed = sel; st.committed = sel; st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb, verdict === "right", HINT[verdict]);
    draw();
  }
  picker.addEventListener("keydown", function (e) {
    var k = e.key;
    if (k === "ArrowRight" || k === "ArrowUp") { sel = sel === null ? 0 : Math.min(secs.length - 1, sel + 1); }
    else if (k === "ArrowLeft" || k === "ArrowDown") { sel = sel === null ? secs.length - 1 : Math.max(0, sel - 1); }
    else if (k === "Home") { sel = 0; } else if (k === "End") { sel = secs.length - 1; }
    else if (k === "Enter" || k === " ") { e.preventDefault(); commit(); return; }
    else return;
    e.preventDefault(); draw();
  });
  check.addEventListener("click", commit);
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setFb(fb, null, ""); setup(); });
  setup();
  if (committed !== null && committed !== undefined) setFb(fb, true, HINT.right);
});

/* Your own shaft: reactions, then the largest moment and where it is. */
Deck.piece("week02-l3-shaft", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "Sketch of the shaft: bearing A, pulley 1 at distance a, pulley 2 at distance b, bearing B at distance L, both belts pulling down" });
  function inputRow(label, unit, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = label;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var u = el("span", { "class": "read" }, unit);
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp); row.appendChild(u); row.appendChild(b);
    return { row: row, inp: inp, btn: b };
  }
  var s1 = inputRow("Reaction at A, R<sub>A</sub> =", "kN", api.id + "-ra");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var s2 = inputRow("Largest M =", "N·m", api.id + "-m");
  var locRow = el("div", { "class": "row" });
  var locLab = el("label", { "for": api.id + "-loc" }, "It is:");
  var loc = el("select", { id: api.id + "-loc" });
  [["", "choose where"], ["A", "at bearing A"], ["p1", "under pulley 1"], ["mid", "between the pulleys"], ["p2", "under pulley 2"], ["B", "at bearing B"]]
    .forEach(function (o) { var op = el("option", { value: o[0] }, o[1]); loc.appendChild(op); });
  locRow.appendChild(locLab); locRow.appendChild(loc);
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  step2.appendChild(s2.row); step2.appendChild(locRow); step2.appendChild(fb2);
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another shaft");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  [head, svg, s1.row, fb1, step2].forEach(function (n) { fig.appendChild(n); });
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var RA_HINT = {
    swap: "That is the reaction at B. Take moments about B to find the reaction at A.",
    half: "Half the total load is right only for loads placed symmetrically. Take moments about B.",
    total: "That is the total load, which the two bearings share. Take moments about B to split it.",
    one: "That leaves out pulley 2's pull. Both pulls enter the moment sum about B."
  };
  var M_HINT = {
    other: "That is the moment under the other pulley. Compute both: the larger one is where V changes sign.",
    swapA: "That pairs the reaction at B with a distance from A. Use R_A times the distance from A.",
    swapB: "That pairs the reaction at A with a distance from B. Use R_B times the distance from B.",
    Fa: "A belt pull times its distance treats the shaft as fixed at a bearing, which carries no moment. Start from the reaction.",
    Fb: "A belt pull times its distance treats the shaft as fixed at a bearing, which carries no moment. Start from the reaction."
  };
  function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }
  function setup() {
    var p = api.problem();
    P = shaft(p);
    if (st.problem !== p) { st.problem = p; st.ra = null; st.m = null; st.loc = ""; st.tries = 0; api.save(); }
    head.textContent = "Problem " + p + ": bearings A and B are " + P.L + " mm apart. Pulley 1, " + P.a + " mm from A, is pulled down " +
      kN(P.F1) + ". Pulley 2, " + P.b + " mm from A, is pulled down " + kN(P.F2) + ". Weights are neglected.";
    drawBeam(svg, { L: P.L, loads: [{ x: P.a, P: -P.F1 }, { x: P.b, P: -P.F2 }], only: "loads" });
    svg.style.flex = "none";
    s1.inp.value = st.ra ? st.ra.text : ""; s2.inp.value = st.m ? st.m.text : ""; loc.value = st.loc || "";
    setFb(fb1, st.ra ? st.ra.ok : null, st.ra ? st.ra.fb : "");
    setFb(fb2, st.m ? st.m.ok : null, st.m ? st.m.fb : "");
    lock(step2, !(st.ra && st.ra.ok));
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  s1.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s1.inp.value);
    var r = Deck.classify(v, P.RA, mistakes(P.mistakesRA, RA_HINT), {
      units: "Off by a factor of 1000: give R_A in kN.",
      sign: "The bearing pushes up on the shaft, so R_A is positive.",
      generic: "Take moments about bearing B: R_A L is the sum of each pull times its distance from B."
    });
    var text = r.ok ? "Right: R_A = " + fmt(P.RA, 3) + " kN, and R_B = " + fmt(P.RB, 3) + " kN." : r.hint;
    st.ra = { text: s1.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok);
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s2.inp.value);
    var r = Deck.classify(v, P.Mmax, mistakes(P.mistakesM, M_HINT), {
      units: "Off by a factor of 1000: give M in N·m (1 N·m = 1000 N·mm).",
      sign: "Both pulls are down and the shaft sags, so M is positive by Shigley's convention.",
      generic: "M under pulley 1 is the area under V from bearing A: R_A times a. Find M under pulley 2 the same way from B."
    });
    var text;
    if (!r.ok) text = r.hint;
    else if (!loc.value) text = "The size is right. Now say where it is.";
    else if (loc.value === P.where) text = "Right: " + fmt(P.Mmax, 0) + " N·m under pulley " + (P.where === "p1" ? 1 : 2) + ", where V changes sign.";
    else if (loc.value === "A" || loc.value === "B") text = "The size is right, the place is not: a bearing carries no moment.";
    else if (loc.value === "mid") text = "The size is right, the place is not: between the pulleys V is constant, so M is a straight line with its ends at the pulleys.";
    else text = "The size is right, the place is not: check which pulley has V changing sign.";
    var ok = r.ok && loc.value === P.where;
    st.m = { text: s2.inp.value, ok: ok, fb: text }; st.loc = loc.value; st.tries = (st.tries || 0) + 1;
    if (ok) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, ok, text);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    sol.innerHTML = shaftLines(P).map(rich).join("<br>");
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

/* Pile or spread the books: commit to a ratio, then move the slider. */
Deck.piece("week02-l3-books", function (api) {
  var ctl = api.slot("controls"), st = api.state;
  var input = api.el.querySelector("input[type=range]");
  var ask = el("p", { "class": "read" }, "Piled at midspan, the largest moment is this many times the spread value:");
  var pred = choiceGroup(api.id + "-pred", [["1", "about 1"], ["1.5", "1.5"], ["2", "2"], ["4", "4"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); draw();
  });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  ctl.appendChild(ask); ctl.appendChild(pred); ctl.appendChild(fb);
  var P = 200, L = 0.8, X0 = 60, X1 = 580, Y0 = 240, SCALE = 80 / 40; // px per N m, 40 N m drawn 80 px tall
  function px(x) { return X0 + (X1 - X0) * x / L; }
  function M(x, b) {
    var xs = Math.min(x, L - x), a1 = L / 2 - b / 2;
    if (b <= 0 || xs <= a1) return P * xs / 2;
    return P * xs / 2 - (P / b) * (xs - a1) * (xs - a1) / 2;
  }
  function path(b) {
    var d = "";
    for (var i = 0; i <= 160; i++) { var x = L * i / 160; d += (i ? "L" : "M") + px(x).toFixed(1) + " " + (Y0 - SCALE * M(x, b)).toFixed(1); }
    return d;
  }
  var q = function (id) { return api.el.querySelector("#" + id); };
  q("mref").setAttribute("d", path(0));
  function unlock() { input.disabled = !st.prediction; }
  function draw() {
    var f = parseInt(input.value, 10) / 20, b = f * L;
    var d = path(b);
    q("mcurve").setAttribute("d", d);
    q("mfill").setAttribute("d", d + "L" + px(L) + " " + Y0 + "L" + px(0) + " " + Y0 + "Z");
    var mmax = books(f), ymax = Y0 - SCALE * mmax;
    var dot = q("mdot"); dot.setAttribute("cx", px(L / 2)); dot.setAttribute("cy", ymax);
    var lab = q("mlabel"); lab.setAttribute("x", px(L / 2) + 12); lab.setAttribute("y", ymax - 6);
    lab.textContent = mmax.toFixed(0) + " N·m";
    // The books: the same total volume, so a narrow pile is tall and a spread row is low.
    var g = q("books"); clear(g);
    var w = Math.max(26, (X1 - X0) * f), h = Math.min(70, Math.max(12, 1300 / w)), n = Math.max(3, Math.round(w / 13));
    var left = px(L / 2) - w / 2, bw = w / n;
    var colors = ["#b84f32", "#166487", "#7252a6", "#24784c", "#c98f00"];
    for (var i = 0; i < n; i++) {
      var hh = h * (0.86 + 0.14 * ((i * 7) % 5) / 4);
      svgEl("rect", { x: (left + i * bw).toFixed(1), y: (86 - hh).toFixed(1), width: (bw - 1).toFixed(1), height: hh.toFixed(1),
                      fill: colors[i % 5], "fill-opacity": 0.55, stroke: INK, "stroke-width": 1 }, g);
    }
    q("spreadval").textContent = f.toFixed(2);
    q("bookread").textContent = (f === 0 ? "Books piled at midspan." : "Books spread over " + b.toFixed(2) + " m, " + Math.round(100 * f) + " percent of the span.") +
      " Largest moment, at midspan: " + mmax.toFixed(0) + " N·m, " + (mmax / (P * L / 4)).toFixed(2) + " of the piled value.";
    if (!st.prediction) setFb(fb, null, "Choose a ratio to unlock the slider.");
    else if (f === 1) {
      var right = st.prediction === "2";
      setFb(fb, right, (right ? "As you predicted, piled" : "You chose " + st.prediction + ". Piled") + " gives 40 N·m and spread end to end gives 20 N·m, a ratio of 2.");
      api.done();
    } else setFb(fb, null, "Slide to 1.00 to spread the books from end to end.");
  }
  if (st.f !== undefined) input.value = String(st.f);
  input.addEventListener("input", function () { st.f = parseInt(input.value, 10); api.save(); draw(); });
  unlock(); draw();
});

/* ================================================================ L4 pieces */

/* Solve first, then check the tool: a seeded monitor arm. */
Deck.piece("week02-l4-arm", function (api) {
  var fig = api.slot("figure"), st = api.state;
  var head = el("p", { "class": "read" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-m" }, "Moment at the clamp, M =");
  var inp = el("input", { id: api.id + "-m", type: "text", inputmode: "decimal", autocomplete: "off" });
  var unit = el("span", { "class": "read" }, "N·m");
  var btn = el("button", { type: "button", "class": "primary" }, "Check");
  [lab, inp, unit, btn].forEach(function (n) { row.appendChild(n); });
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  var says = el("p", { "class": "read" });
  var verdict = choiceGroup(api.id + "-v", [["accept", "Accept the tool's answer"], ["reject", "Reject it"]], null, function (v) { judge(v); });
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  step2.appendChild(says); step2.appendChild(verdict); step2.appendChild(fb2);
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the hand calculation");
  var again = el("button", { type: "button" }, "Another monitor arm");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  var sol = el("p", { "class": "read" }); sol.hidden = true;
  [head, row, fb1, step2, foot, sol].forEach(function (n) { fig.appendChild(n); });
  var A;
  var HINT = {
    nog: "Your number is the mass in kilograms times the reach. The force is the weight, mass times g = 9.81 m/s².",
    cm: "Check the reach: it is in meters, not centimeters.",
    half: "The monitor's whole weight acts the full reach from the clamp, not half of it.",
    g10: "Close. Use g = 9.81 m/s²."
  };
  var TOOL = {
    nog: "It is too small by a factor of g: it multiplied kilograms by meters, and kg·m is not a moment.",
    cm: "It is 100 times too large: it used the reach in centimeters.",
    half: "It is half the moment: it put the weight at half the reach."
  };
  function setup() {
    var p = api.problem();
    A = arm(p);
    if (st.problem !== p) { st.problem = p; st.hand = null; st.verdict = null; api.save(); }
    head.textContent = "Problem " + p + ": a " + fmt(A.m, 1) + " kg monitor sits " + fmt(A.l, 2) + " m out from the desk clamp. Work the moment at the clamp yourself first.";
    says.textContent = "Then you ask an AI tool, and it says the moment at the clamp is " + fmt(A.says, A.says < 10 ? 2 : 1) + " N·m.";
    inp.value = st.hand ? st.hand.text : "";
    // A right answer saved by an earlier version of this file gets the current worked line.
    setFb(fb1, st.hand ? st.hand.ok : null, st.hand ? (st.hand.ok ? armLines(A).right : st.hand.fb) : "");
    verdict.querySelectorAll("input").forEach(function (i) { i.checked = i.value === st.verdict; i.parentNode.classList.toggle("picked", i.checked); });
    setFb(fb2, st.verdict ? st.verdictOk : null, st.verdict ? st.verdictFb : "");
    lock(step2, !(st.hand && st.hand.ok) && !st.shown);
    sol.hidden = true;
    count.textContent = "Checked so far: " + (st.solved || 0) + ".";
  }
  btn.addEventListener("click", function () {
    var v = Deck.parseNumber(inp.value);
    var mk = Object.keys(A.mistakes).map(function (k) { return { value: A.mistakes[k], hint: HINT[k], kind: k }; });
    var r = Deck.classify(v, A.M, mk, { sign: "Give the size of the moment.", generic: "Treat the arm as a cantilever fixed at the clamp: M is the monitor's weight times its horizontal distance from the clamp." });
    var text = r.ok ? armLines(A).right : r.hint;
    st.hand = { text: inp.value, ok: r.ok, fb: text }; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok && !st.shown);
  });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  function judge(v) {
    st.verdict = v;
    var right = (v === "accept") === (A.tool === "right");
    var text;
    if (A.tool === "right") text = right ? "Right to accept: it matches your hand calculation." : "It matches the hand calculation, " + fmt(A.M, 1) + " N·m. Checking can confirm a tool as well as catch it.";
    else text = (right ? "Right to reject. " : "It is wrong. ") + TOOL[A.tool];
    st.verdictFb = text; st.verdictOk = right;
    if (right) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, right, text);
    count.textContent = "Checked so far: " + (st.solved || 0) + ".";
  }
  showSol.addEventListener("click", function () {
    st.shown = true; api.save();
    sol.hidden = false;
    sol.textContent = armLines(A).solution;
    lock(step2, false);
  });
  again.addEventListener("click", function () { api.nextProblem(); st.shown = false; st.verdict = null; st.verdictFb = ""; api.save(); setup(); inp.focus(); });
  setup();
});

/* Sort the semester's work into Against, Explore or Adopt (choices saved). */
Deck.piece("week02-l4-sorter", function (api) {
  var box = api.el.querySelector(".sorter"), score = api.el.querySelector(".score"), st = api.state;
  st.picks = st.picks || {};
  st.first = st.first || {};
  var CHOICES = ["Against", "Explore", "Adopt"];
  var ITEMS = [
    ["Exam 2, November 18 to 21, in the Testing Center", "Against", "Closed-AI, closed-internet and proctored."],
    ["Brainstorming which product your team buys for the teardown", "Explore", "Project ideation: any tool, and say what you used."],
    ["Asking an AI tool to check your P3 hand calculation", "Adopt", "Project analysis: validate it yourself and record it in the AI Use Statement."],
    ["Your individual oral defense of the project", "Against", "Closed-AI: printed copies of your project deliverables only."],
    ["Exam 1 Part D, the take-home, October 8 to 10", "Adopt", "Adopt through one channel: Claude via @claude in your own repository, and nothing else."],
    ["Tightening the grammar of your P4 report's methods section", "Adopt", "Report writing: grammar and structure help is fine; AI-written paragraphs and invented citations are not."]
  ];
  function tally() {
    var answered = Object.keys(st.first).length, right = 0;
    Object.keys(st.first).forEach(function (k) { if (st.first[k]) right++; });
    score.textContent = answered ? "First tries right: " + right + " of " + answered + (answered < ITEMS.length ? " so far." : ".") : "";
    if (answered === ITEMS.length) api.done();
  }
  ITEMS.forEach(function (it, n) {
    var row = el("div", { "class": "srow" });
    var item = el("div", { "class": "item" }, it[0]);
    var btns = el("div", { "class": "btns", role: "group", "aria-label": it[0] });
    var fb = el("div", { "class": "fb", "aria-live": "polite" });
    function show(c) {
      btns.querySelectorAll("button").forEach(function (x) { x.classList.toggle("picked", x.textContent === c); x.setAttribute("aria-pressed", String(x.textContent === c)); });
      var ok = c === it[1];
      row.classList.toggle("right", ok); row.classList.toggle("wrong", !ok);
      fb.textContent = (ok ? "Right. " : "It is " + it[1] + ". ") + it[2];
    }
    CHOICES.forEach(function (c) {
      var b = el("button", { type: "button", "aria-pressed": "false" }, c);
      b.addEventListener("click", function (e) {
        e.stopPropagation();
        if (!(n in st.first)) st.first[n] = c === it[1];
        st.picks[n] = c; api.save();
        show(c); tally();
      });
      btns.appendChild(b);
    });
    row.appendChild(item); row.appendChild(btns); row.appendChild(fb); box.appendChild(row);
    if (st.picks[n]) show(st.picks[n]);
  });
  tally();
});

})(typeof window !== "undefined" ? window : globalThis);
