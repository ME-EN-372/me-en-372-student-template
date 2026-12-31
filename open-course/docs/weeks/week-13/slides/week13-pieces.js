/* Week 13 interactive pieces for the L35 presentation.

   The top half is pure arithmetic with no page access: the seeded notch
   problem and the bearing-life relation. checks/check_week13_pieces.py runs
   it under Node (checks/dump_pieces.js) for every problem number, 0 to 9999,
   and every slider state, and compares each value with week13_pieces_ref.py.
   The bottom half draws the pieces and wires them to
   ../../../assets/deck/deck.js, which saves their state in the browser.

   Units: N, mm, N mm and MPa. The peak stress at a notch is
   sigma_max = K_t sigma_0, with sigma_0 = 32M/(pi d^3) at the notch's smaller
   diameter (Shigley Section 3-13, p. 136). The K_t values are the
   first-iteration bending factors of Table 7-1 (Section 7-4, p. 392) that
   the deck's slide 8 and the L35 page state. Two identical ball bearings at
   the same reliability: L_A/L_B = (R_B/R_A)^3 (Section 11-3, p. 594), with R
   for the load as on the L35 page. */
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
var SALT = { notch: 0x35A7C };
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

/* Piece: which notch on your own pinion shaft cracks first. A shaft on
   bearings A (x = 0) and B (x = l), simple supports, carries the tooth force W
   at the pinion's center, x_p. One face of the pinion is a shoulder at x_s,
   where the shaft steps from d up to D on the bearing's side; a retaining
   ring in a groove at x_g, root diameter d_r, holds the pinion's other face
   or sits c from the other bearing. */
var KT = { round: 1.7, sharp: 2.7, groove: 5.0 };
var RD = { round: 0.1, sharp: 0.02 };
var LOADS = { 8: [100, 450], 10: [200, 900], 12: [350, 1550], 15: [700, 3000] };
var TRIES = 200;
function nominal(M, d) { return 32 * M / (PI * d * d * d); }
// M at x from the nearer bearing's side: R_A x left of the load, R_B (l - x) right of it.
function moment(x, l, xp, RA, RB) { return x < xp ? RA * x : RB * (l - x); }
function solve(l, xp, xs, xg, W, d, D, dr, Ks, Kg) {
  var RA = W * (l - xp) / l;
  var RB = W * xp / l;
  var Ms = moment(xs, l, xp, RA, RB);
  var Mg = moment(xg, l, xp, RA, RB);
  var Mp = RA * xp;
  var s0s = nominal(Ms, d);
  var s0g = nominal(Mg, dr);
  return { RA: RA, RB: RB, Ms: Ms, Mg: Mg, Mp: Mp, s0s: s0s, s0g: s0g, peakS: Ks * s0s, peakG: Kg * s0g };
}
// The reaction paired with the far bearing's distance, and the far side's moment without W.
function wrongMoments(x, l, xp, RA, RB) {
  if (x < xp) return { swapR: RB * x, noW: RB * (l - x) };
  return { swapR: RA * (l - x), noW: RA * x };
}
function notchMistakes(K, Kother, M, Mother, Mp, small, big, wm, otherPeak) {
  return {
    noKt: nominal(M, small),
    bigD: K * nominal(M, big),
    Mmax: K * nominal(Mp, small),
    Mother: K * nominal(Mother, small),
    KtOther: Kother * nominal(M, small),
    swapR: K * nominal(wm.swapR, small),
    noW: K * nominal(wm.noW, small),
    half: K * nominal(M, small) / 2,
    otherPeak: otherPeak
  };
}
function values(o) { return Object.keys(o).map(function (k) { return o[k]; }); }
function notch(p) {
  var r = stream(p, "notch");
  for (var tries = 1; tries < TRIES; tries++) {
    var d = pick(r, [8, 10, 12, 15]);
    var D = d + pick(r, [2, 3, 4]);
    var dr = d - 0.5;
    var l = pick(r, range(36, 64, 4));
    var fillet = pick(r, ["round", "sharp"]);
    var ring = pick(r, ["pinion", "bearing", "bearing"]);
    var side = pick(r, ["A", "B"]);
    var a = pick(r, [4, 5, 6]);
    var xp = pick(r, range(10, l - 10, 1));
    var c = pick(r, [5, 6, 7]);
    var W = pick(r, range(LOADS[d][0], LOADS[d][1], 10));
    // Drawn with the shoulder on bearing A's side of the pinion, then mirrored
    // when it is on B's side.
    var s = xp - a;
    var g = ring === "pinion" ? xp + a + 1 : l - c;
    if (s < 6 || g < xp + a + 1 || g > l - 5) continue;
    var xs = side === "B" ? l - s : s, xpp = side === "B" ? l - xp : xp, xg = side === "B" ? l - g : g;
    var Ks = KT[fillet], Kg = KT.groove;
    var q = solve(l, xpp, xs, xg, W, d, D, dr, Ks, Kg);
    var top = Math.max(q.peakS, q.peakG), low = Math.min(q.peakS, q.peakG);
    if (!(100 * top >= 120 * low && top <= 4 * low && 80 <= top && top <= 420 && low >= 20)) continue;
    var ms = notchMistakes(Ks, Kg, q.Ms, q.Mg, q.Mp, d, D, wrongMoments(xs, l, xpp, q.RA, q.RB), q.peakG);
    var mg = notchMistakes(Kg, Ks, q.Mg, q.Ms, q.Mp, dr, d, wrongMoments(xg, l, xpp, q.RA, q.RB), q.peakS);
    if (!(separated([q.peakS].concat(values(ms)), 4) && separated([q.peakG].concat(values(mg)), 4))) continue;
    var out = { problem: p, tries: tries, l: l, xp: xpp, xs: xs, xg: xg, side: side, ring: ring,
                W: W, d: d, D: D, dr: dr, fillet: fillet, rd: RD[fillet], Ks: Ks, Kg: Kg };
    Object.keys(q).forEach(function (k) { out[k] = q[k]; });
    out.winner = q.peakS > q.peakG ? "shoulder" : "groove";
    out.ratio = top / low;
    out.mistakes = { shoulder: ms, groove: mg };
    return out;
  }
  throw new Error("notch: no problem for " + p);
}

/* Piece: what a heavier load does to a ball bearing's life. Bearing B keeps
   R_B = 200 N; the slider sets R_A from 100 to 600 N in steps of 10 N. */
var EXPONENT = 3, RB_REF = 200, SLIDER = [100, 600, 10];
function bearing(RA, RB) {
  if (RB === undefined) RB = RB_REF;
  var q = RB / RA;
  return { RA: RA, RB: RB, loadRatio: RA / RB, life: q * q * q };
}

var W13 = { mulberry32: mulberry32, stream: stream, separated: separated, KT: KT, RD: RD, nominal: nominal,
            moment: moment, solve: solve, notch: notch, bearing: bearing, EXPONENT: EXPONENT, RB_REF: RB_REF,
            SLIDER: SLIDER };
if (typeof module !== "undefined" && module.exports) module.exports = W13;
global.W13 = W13;
if (typeof document === "undefined" || !global.Deck) return;

/* ================================================================ drawing */
var NS = "http://www.w3.org/2000/svg";
var INK = "#14203f", GRID = "#d8dde8", AXIS = "#9aa3b5", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6",
    MUTED = "#687187", STEEL = "#e3e7ef", GEAR = "#d9e6f2";
function svgEl(tag, attrs, parent) {
  var e = document.createElementNS(NS, tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (parent) parent.appendChild(e);
  return e;
}
// Text in an SVG; "R_A" sets the A as a subscript.
function svgText(parent, x, y, s, attrs) {
  var a = { x: x, y: y, "font-size": 16, fill: INK };
  Object.keys(attrs || {}).forEach(function (k) { a[k] = attrs[k]; });
  var t = svgEl("text", a, parent), parts = String(s).split(/([A-Za-zσ])_([A-Za-z0-9]+)/);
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
// Significant figures for stresses (three) and moments (four).
function sig3(v) { return fmt(v, v >= 100 ? 0 : v >= 10 ? 1 : v >= 1 ? 2 : 3); }
function sig4(v) { return fmt(v, v >= 1000 ? 0 : v >= 100 ? 1 : v >= 10 ? 2 : 3); }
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
function rich(text) { return String(text).replace(/([σKRLM])_(max|0|t|A|B)(?![A-Za-z0-9])/g, "$1<sub>$2</sub>"); }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }

/* ================================================================ which notch */

var NAME = { shoulder: "shoulder", groove: "ring groove" };
var OTHER = { shoulder: "groove", groove: "shoulder" };
var FILLET = { round: "a well-rounded fillet", sharp: "a sharp fillet" };

/* The shaft as a teardown finds it, not to scale across: bearings, the
   stepped shaft, the pinion with the tooth force, and the ring in its groove,
   with positions along a dimension line ("sketch"). After the verdict the
   moment diagram goes underneath ("both"); beside the worked solution, where
   space is short, the moment diagram stands alone over the positions
   ("moment"). */
function drawShaft(svg, Q, mode) {
  clear(svg);
  var X0 = 70, X1 = 530;
  var px = function (x) { return X0 + (X1 - X0) * x / Q.l; };
  var away = function (x) { return x < Q.xp ? -1 : 1; };
  var anchor = function (x) { return x < Q.xp ? "end" : "start"; };
  function names(y) {
    [[Q.xs, "shoulder"], [Q.xg, "ring groove"]].forEach(function (n) {
      svgText(svg, px(n[0]) + 4 * away(n[0]), y, n[1], { "text-anchor": anchor(n[0]), "font-size": 15, fill: VIOLET, "font-weight": 700 });
    });
  }
  function ruler(DY, ends) {
    svgEl("line", { x1: px(0), y1: DY, x2: px(Q.l), y2: DY, stroke: AXIS, "stroke-width": 1.5 }, svg);
    [0, Q.xs, Q.xp, Q.xg, Q.l].forEach(function (x) {
      svgEl("line", { x1: px(x), y1: DY - 6, x2: px(x), y2: DY + 6, stroke: AXIS, "stroke-width": 1.5 }, svg);
      svgText(svg, px(x), DY + 24, String(x), { "text-anchor": "middle", "font-size": 15, fill: INK });
    });
    svgText(svg, X1 + 22, DY + 24, "x, mm", { "font-size": 15, fill: MUTED });
    if (ends) {
      svgText(svg, px(0) - 12, DY + 6, "A", { "text-anchor": "end", "font-weight": 700 });
      svgText(svg, px(Q.l) + 12, DY + 6, "B", { "font-weight": 700 });
    }
  }
  function moments(MY, MH, top) {
    var sc = MH / Q.Mp, my = function (M) { return MY - sc * M; };
    var tri = "M" + px(0) + " " + MY + " L" + px(Q.xp) + " " + my(Q.Mp) + " L" + px(Q.l) + " " + MY;
    svgEl("path", { d: tri + " Z", fill: BLUE, "fill-opacity": 0.12, stroke: "none" }, svg);
    svgEl("path", { d: tri, fill: "none", stroke: BLUE, "stroke-width": 3 }, svg);
    svgText(svg, 8, MY - MH / 2, "M, N mm", { "font-size": 15, fill: MUTED });
    [[Q.xs, Q.Ms, "shoulder"], [Q.xg, Q.Mg, "groove"]].forEach(function (n) {
      var x = px(n[0]), y = my(n[1]);
      svgEl("line", { x1: x, y1: top, x2: x, y2: MY, stroke: VIOLET, "stroke-width": 1.5, "stroke-dasharray": "4 4" }, svg);
      svgEl("circle", { cx: x, cy: y, r: 5, fill: VIOLET }, svg);
      svgText(svg, x + 8 * away(n[0]), y - 6, sig4(n[1]), { "text-anchor": anchor(n[0]), "font-size": 15, fill: VIOLET, "font-weight": 700 });
    });
    return my;
  }
  if (mode === "moment") {
    // The tooth force over the peak, the diagram, and the positions under it.
    var H0 = 214, MY0 = 150;
    svg.setAttribute("viewBox", "0 0 600 " + H0);
    var my0 = moments(MY0, 104, MY0 - 104);
    var wx0 = px(Q.xp);
    svgEl("line", { x1: wx0, y1: 2, x2: wx0, y2: my0(Q.Mp) - 14, stroke: RED, "stroke-width": 3 }, svg);
    svgEl("path", { d: "M" + (wx0 - 6) + " " + (my0(Q.Mp) - 16) + " L" + wx0 + " " + (my0(Q.Mp) - 4) + " L" + (wx0 + 6) + " " + (my0(Q.Mp) - 16) + " Z", fill: RED }, svg);
    svgText(svg, wx0 + 9, 16, "W = " + Q.W + " N", { fill: RED, "font-weight": 700, "font-size": 15 });
    ruler(MY0, true);
    names(MY0 + 44);
    return;
  }
  var CY = 112, H = mode === "both" ? 392 : 250;
  svg.setAttribute("viewBox", "0 0 600 " + H);
  var k = 46 / Q.D, hd = Q.d * k / 2, hD = Q.D * k / 2;
  var leftD = Q.xs < Q.xp;                      // the larger diameter is on bearing A's side
  // The shaft: d on the pinion's side of the shoulder, D on the other.
  var e0 = px(-4), e1 = px(Q.l + 4), sx = px(Q.xs);
  svgEl("rect", { x: leftD ? sx : e0, y: CY - hd, width: leftD ? e1 - sx : sx - e0, height: 2 * hd, fill: STEEL, stroke: INK, "stroke-width": 1.5 }, svg);
  svgEl("rect", { x: leftD ? e0 : sx, y: CY - hD, width: leftD ? sx - e0 : e1 - sx, height: 2 * hD, fill: STEEL, stroke: INK, "stroke-width": 1.5 }, svg);
  // Bearings at A and B.
  [0, Q.l].forEach(function (x, i) {
    var bx = px(x), hb = (i === 0) === leftD ? hD : hd;
    svgEl("rect", { x: bx - 10, y: CY - hb - 18, width: 20, height: 18, fill: "#efe3c8", stroke: INK, "stroke-width": 1.5 }, svg);
    svgEl("rect", { x: bx - 10, y: CY + hb, width: 20, height: 18, fill: "#efe3c8", stroke: INK, "stroke-width": 1.5 }, svg);
    svgEl("circle", { cx: bx, cy: CY - hb - 9, r: 5, fill: "#fff", stroke: INK, "stroke-width": 1.2 }, svg);
    svgEl("circle", { cx: bx, cy: CY + hb + 9, r: 5, fill: "#fff", stroke: INK, "stroke-width": 1.2 }, svg);
    svgText(svg, bx, CY - hb - 26, i ? "B" : "A", { "text-anchor": "middle", "font-weight": 700 });
  });
  // The pinion, centered at x_p, its faces a from the center; its name sits
  // beside its upper half, on the side away from the shoulder.
  var a = Math.abs(Q.xp - Q.xs), p0 = px(Q.xp - a), p1 = px(Q.xp + a), ph = 50;
  svgEl("rect", { x: p0, y: CY - ph, width: p1 - p0, height: 2 * ph, fill: GEAR, stroke: INK, "stroke-width": 1.5 }, svg);
  for (var t = -ph + 10; t < ph; t += 10) svgEl("line", { x1: p0, y1: CY + t, x2: p1, y2: CY + t, stroke: BLUE, "stroke-width": 0.8, "stroke-opacity": 0.6 }, svg);
  var pin = leftD ? p1 + 6 : p0 - 6;
  svgText(svg, pin, CY - ph + 14, "pinion", { "text-anchor": leftD ? "start" : "end", "font-size": 15, fill: MUTED });
  // The tooth force.
  var wx = px(Q.xp);
  svgEl("line", { x1: wx, y1: 8, x2: wx, y2: CY - ph - 12, stroke: RED, "stroke-width": 4 }, svg);
  svgEl("path", { d: "M" + (wx - 7) + " " + (CY - ph - 14) + " L" + wx + " " + (CY - ph - 1) + " L" + (wx + 7) + " " + (CY - ph - 14) + " Z", fill: RED }, svg);
  svgText(svg, wx + 10, 24, "W = " + Q.W + " N", { fill: RED, "font-weight": 700 });
  // The ring in its groove.
  var gx = px(Q.xg);
  svgEl("rect", { x: gx - 2.5, y: CY - hd - 7, width: 5, height: 2 * hd + 14, fill: INK }, svg);
  // Names under the notches, each pointing away from the pinion.
  names(CY + ph + 20);
  var DY = CY + 98;
  ruler(DY, false);
  if (mode === "both") moments(H - 22, 104, DY + 32);
}
function where(Q, x) { return x < Q.xp ? "left" : "right"; }
function momentText(Q, x) {
  return x < Q.xp ? "R_A(" + x + ")" : "R_B(" + Q.l + " − " + x + ")";
}

Deck.piece("week13-l35-notch", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img" });
  var note = el("p", { "class": "small" });
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another shaft");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  var sol = el("p", { "class": "read", style: "font-size:15px;line-height:1.35" }); sol.hidden = true;
  [head, svg, note, foot, sol].forEach(function (n) { fig.appendChild(n); });
  var ask = el("p", { "class": "read", id: api.id + "-ask" }, "Cracks first on your shaft:");
  var pickBox = choiceGroup(api.id + "-pick", [["shoulder", "the shoulder"], ["groove", "the ring groove"]], st.pick, function (v) {
    st.pick = v; api.save(); refresh();
  });
  pickBox.setAttribute("aria-labelledby", api.id + "-ask");
  var steps = el("div", { "class": "piece-step" });
  var rows = {};
  ["shoulder", "groove"].forEach(function (kind) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": api.id + "-" + kind });
    lab.innerHTML = (kind === "shoulder" ? "Shoulder" : "Groove") + ", σ<sub>max</sub> =";
    var inp = el("input", { id: api.id + "-" + kind, type: "text", inputmode: "decimal", autocomplete: "off", style: "width:5.5em" });
    var unit = el("span", { "class": "read" }, "MPa");
    var btn = el("button", { type: "button", "class": "primary" }, "Check");
    [lab, inp, unit, btn].forEach(function (n) { row.appendChild(n); });
    var fb = el("p", { "class": "fb", "aria-live": "polite" });
    steps.appendChild(row); steps.appendChild(fb);
    rows[kind] = { inp: inp, btn: btn, fb: fb };
    btn.addEventListener("click", function () { checkPeak(kind); });
    inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  });
  var verdict = el("p", { "class": "fb", "aria-live": "polite" });
  [ask, pickBox, steps, verdict].forEach(function (n) { ctl.appendChild(n); });
  var Q;

  function hints(kind) {
    var other = OTHER[kind], x = kind === "shoulder" ? Q.xs : Q.xg, K = kind === "shoulder" ? Q.Ks : Q.Kg;
    var Ko = kind === "shoulder" ? Q.Kg : Q.Ks, left = x < Q.xp;
    var dia = kind === "shoulder" ? "the smaller diameter, d = " + Q.d + " mm" : "the root diameter, " + fmt(Q.dr, 1) + " mm";
    return {
      noKt: "That is the nominal stress, σ_0. The peak at the notch is K_t σ_0, with K_t = " + fmt(K, 1) + " at the " + NAME[kind] + ".",
      bigD: kind === "shoulder"
        ? "That uses the larger diameter, D = " + Q.D + " mm. At a shoulder, σ_0 is found at " + dia + "."
        : "That uses the shaft's diameter, " + Q.d + " mm. At a groove, σ_0 is found at " + dia + ".",
      Mmax: "That uses the moment under the pinion, the largest on the shaft. Find M at the " + NAME[kind] + ", x = " + x + " mm.",
      Mother: "That uses the moment at the " + NAME[other] + ". Find M at the " + NAME[kind] + ", x = " + x + " mm.",
      KtOther: "That uses the " + NAME[other] + "'s K_t, " + fmt(Ko, 1) + ". At the " + NAME[kind] + ", K_t = " + fmt(K, 1) + ".",
      swapR: left
        ? "That multiplies R_B by the distance from bearing A. Left of the pinion, M = R_A x."
        : "That multiplies R_A by the distance from bearing B. Right of the pinion, M = R_B(" + Q.l + " − x).",
      noW: left
        ? "That is R_B times the distance from bearing B, with the tooth force left out: M = R_B(" + Q.l + " − " + x + ") − W(" + Q.xp + " − " + x + "). From A it is shorter: M = R_A(" + x + ")."
        : "That is R_A times the distance from bearing A, with the tooth force left out: M = R_A(" + x + ") − W(" + x + " − " + Q.xp + "). From B it is shorter: M = R_B(" + Q.l + " − " + x + ").",
      half: "That is half the bending stress. With I = πd⁴/64 and c = d/2, σ_0 = Mc/I = 32M/(πd³); the polar J = πd⁴/32 belongs to torsion.",
      otherPeak: "That is the peak at the " + NAME[other] + ". This box is for the " + NAME[kind] + "."
    };
  }
  function right(kind) { return kind === "shoulder" ? Q.peakS : Q.peakG; }
  function reason() {
    var n = Q.s0s / Q.s0g, kr = Q.Kg / Q.Ks;
    if (Q.winner === "shoulder") return "The shoulder's σ_0 is " + fmt(n, 2) + " times the groove's, more than the " + fmt(kr, 2) + " by which the groove's K_t is larger.";
    if (n > 1) return "The shoulder's σ_0 is " + fmt(n, 2) + " times the groove's, less than the " + fmt(kr, 2) + " by which the groove's K_t is larger.";
    return "The groove has the larger K_t and the larger σ_0.";
  }
  function verdictText() {
    var w = Q.winner, lo = OTHER[w], pw = right(w), pl = right(lo);
    var lead = !st.pick ? "The " + NAME[w] + " cracks first" : st.pick === w ? "Right call: the " + NAME[w] + " cracks first" :
      "The " + NAME[w] + " cracks first, not the " + NAME[st.pick];
    return lead + ", at " + sig3(pw) + " MPa against " + sig3(pl) + " MPa, " + fmt(Q.ratio, 2) + " times. " + reason();
  }
  function countText() {
    var n = st.solved || 0;
    return "Solved so far: " + n + "." + (n ? " Right picks: " + (st.calls || 0) + " of " + n + "." : "");
  }
  function refresh() {
    var decided = !!st.pick, over = !!(st.verdict || st.shown);
    lock(steps, !decided);
    showSol.disabled = !decided;
    pickBox.querySelectorAll("input").forEach(function (i) { i.disabled = over; i.checked = i.value === st.pick; i.parentNode.classList.toggle("picked", i.checked); });
    ["shoulder", "groove"].forEach(function (kind) {
      var e = st.entries[kind];
      rows[kind].inp.value = e ? e.text : "";
      setFb(rows[kind].fb, e ? e.ok : null, e ? e.fb : "");
    });
    if (over) setFb(verdict, st.pick ? st.pick === Q.winner : null, verdictText());
    else if (decided) setFb(verdict, null, "Now enter the peak stress at the " + NAME[st.pick] + ", or at both notches.");
    else setFb(verdict, null, "Pick a notch to unlock the peak stresses.");
    drawShaft(svg, Q, !over ? "sketch" : sol.hidden ? "both" : "moment");
    svg.setAttribute("aria-label", "Your shaft: bearings A at x = 0 and B at x = " + Q.l + " mm, the tooth force of " + Q.W + " N at the pinion, x = " + Q.xp +
      " mm, the shoulder at x = " + Q.xs + " mm and the ring groove at x = " + Q.xg + " mm" +
      (over ? "; below, the moment diagram: " + sig4(Q.Ms) + " N mm at the shoulder and " + sig4(Q.Mg) + " N mm at the groove" : ""));
    count.textContent = countText();
  }
  function setup() {
    var p = api.problem();
    Q = notch(p);
    if (st.problem !== p) { st.problem = p; st.pick = null; st.entries = {}; st.verdict = false; st.shown = false; api.save(); }
    st.entries = st.entries || {};
    head.innerHTML = rich("Problem " + p + ": bearings A at x = 0 and B at x = " + Q.l + " mm, simple supports. The tooth force W = " + Q.W +
      " N acts at the pinion's center, x = " + Q.xp + " mm. A shoulder at x = " + Q.xs + " mm steps the shaft from d = " + Q.d + " mm up to D = " + Q.D +
      " mm, with " + FILLET[Q.fillet] + " (r/d = " + Q.rd + "): K_t = " + fmt(Q.Ks, 1) + ". A retaining ring sits in a groove at x = " + Q.xg +
      " mm, root diameter " + fmt(Q.dr, 1) + " mm: K_t = " + fmt(Q.Kg, 1) + ". Weights are neglected.");
    note.innerHTML = rich("K_t: Shigley Table 7-1, first iteration, as on slide 8. Not to scale across the shaft.");
    sol.hidden = true; sol.textContent = ""; note.hidden = false;
    refresh();
  }
  function checkPeak(kind) {
    var v = Deck.parseNumber(rows[kind].inp.value);
    var H = hints(kind), mk = Q.mistakes[kind];
    var list = Object.keys(mk).map(function (k) { return { value: mk[k], hint: H[k], kind: k }; });
    var x = kind === "shoulder" ? Q.xs : Q.xg;
    var r = Deck.classify(v, right(kind), list, {
      units: "Off by a factor of 1000: with M in N mm and d in mm, σ_0 = 32M/(πd³) comes out in MPa (N/mm²).",
      sign: "Enter the size of the peak stress, a positive number.",
      generic: "Find R_A and R_B, then M at x = " + x + " mm from the nearer bearing's side, σ_0 = 32M/(πd³) at " +
        (kind === "shoulder" ? "d = " + Q.d + " mm" : "the root diameter, " + fmt(Q.dr, 1) + " mm") + ", and multiply by K_t = " +
        fmt(kind === "shoulder" ? Q.Ks : Q.Kg, 1) + "."
    });
    var text = r.ok ? "Right: σ_max = " + sig3(right(kind)) + " MPa at the " + NAME[kind] + "." : r.hint;
    st.entries[kind] = { text: rows[kind].inp.value, ok: r.ok, fb: text };
    if (r.ok && kind === st.pick && !st.verdict) {
      st.verdict = true;
      if (!st.shown) {
        st.solved = (st.solved || 0) + 1;
        if (st.pick === Q.winner) st.calls = (st.calls || 0) + 1;
        api.done();
      }
    }
    api.save();
    refresh();
  }
  showSol.addEventListener("click", function () {
    st.shown = true; api.save();
    var sideS = where(Q, Q.xs), sideG = where(Q, Q.xg);
    sol.hidden = false; note.hidden = true;
    refresh();
    sol.innerHTML = rich("1. Reactions: R_A = W(" + Q.l + " − " + Q.xp + ")/" + Q.l + " = " + fmt(Q.RA, 1) + " N and R_B = W(" + Q.xp + ")/" + Q.l + " = " + fmt(Q.RB, 1) + " N. " +
      "2. Moments: the shoulder, x = " + Q.xs + " mm, is " + sideS + " of the pinion, so M = " + momentText(Q, Q.xs) + " = " + sig4(Q.Ms) + " N mm. " +
      "The groove, x = " + Q.xg + " mm, is " + sideG + " of it, so M = " + momentText(Q, Q.xg) + " = " + sig4(Q.Mg) + " N mm. " +
      "3. Nominal stresses: at the shoulder, σ_0 = 32(" + sig4(Q.Ms) + ")/[π(" + Q.d + ")³] = " + fmt(Q.s0s, 2) + " MPa; at the groove's root, σ_0 = 32(" + sig4(Q.Mg) + ")/[π(" + fmt(Q.dr, 1) + ")³] = " + fmt(Q.s0g, 2) + " MPa. " +
      "4. Peaks: (" + fmt(Q.Ks, 1) + ")(" + fmt(Q.s0s, 2) + ") = " + sig3(Q.peakS) + " MPa at the shoulder and (" + fmt(Q.Kg, 1) + ")(" + fmt(Q.s0g, 2) + ") = " + sig3(Q.peakG) + " MPa at the groove. " +
      "5. The " + NAME[Q.winner] + " cracks first, with " + fmt(Q.ratio, 2) + " times the other notch's peak.");
  });
  again.addEventListener("click", function () {
    api.nextProblem(); api.save(); setup();
    var first = pickBox.querySelector("input"); if (first) first.focus();
  });
  setup();
});

/* ================================================================ bearing life */

/* Load against life on logarithmic axes, as on the slide's figure: the line
   R L^(1/3) = constant through bearing B, and bearing A on it. */
function drawLife(svg, m) {
  clear(svg);
  var X0 = 74, X1 = 540, Y0 = 274, Y1 = 26;
  var LX0 = Math.log(0.03) / Math.LN10, LX1 = 1, LY0 = Math.log(90) / Math.LN10, LY1 = Math.log(700) / Math.LN10;
  svg.setAttribute("viewBox", "0 0 560 326");
  var px = function (L) { return X0 + (X1 - X0) * (Math.log(L) / Math.LN10 - LX0) / (LX1 - LX0); };
  var py = function (R) { return Y0 - (Y0 - Y1) * (Math.log(R) / Math.LN10 - LY0) / (LY1 - LY0); };
  var dec, j, v;
  for (dec = 0.01; dec <= 1; dec *= 10) for (j = 1; j <= 9; j++) {
    v = dec * j;
    if (v < 0.03 - 1e-9) continue;
    svgEl("line", { x1: px(v), y1: Y0, x2: px(v), y2: Y1, stroke: GRID, "stroke-width": j === 1 ? 1.4 : 0.7 }, svg);
    if (j === 1) svgText(svg, px(v), Y0 + 22, String(Math.round(v * 100) / 100), { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  }
  svgEl("line", { x1: px(10), y1: Y0, x2: px(10), y2: Y1, stroke: GRID, "stroke-width": 1.4 }, svg);
  svgText(svg, px(10), Y0 + 22, "10", { "text-anchor": "middle", "font-size": 15, fill: MUTED });
  [100, 200, 300, 400, 500, 600, 700].forEach(function (R) {
    svgEl("line", { x1: X0, y1: py(R), x2: X1, y2: py(R), stroke: GRID, "stroke-width": R === 100 ? 1.4 : 0.7 }, svg);
    if (R !== 500 && R !== 700) svgText(svg, X0 - 8, py(R) + 5, String(R), { "text-anchor": "end", "font-size": 15, fill: MUTED });
  });
  svgEl("line", { x1: X0, y1: Y0, x2: X1, y2: Y0, stroke: AXIS, "stroke-width": 1.5 }, svg);
  svgEl("line", { x1: X0, y1: Y0, x2: X0, y2: Y1, stroke: AXIS, "stroke-width": 1.5 }, svg);
  svgText(svg, X1, Y0 + 44, "life of A against B, L_A/L_B (logarithmic)", { "text-anchor": "end", "font-size": 16 });
  svgText(svg, 8, 16, "load, R (N)", { "font-size": 16 });
  // R L^(1/3) = R_B: a straight line of slope -1/3 on these axes.
  var Lend = [0.03, 10];
  svgEl("path", { d: "M" + px(Lend[0]).toFixed(1) + " " + py(m.RB * Math.pow(Lend[0], -1 / 3)).toFixed(1) + " L" + px(Lend[1]).toFixed(1) + " " + py(m.RB * Math.pow(Lend[1], -1 / 3)).toFixed(1),
                  fill: "none", stroke: BLUE, "stroke-width": 4 }, svg);
  // Bearing B, and bearing A with guides to both axes.
  var bx = px(1), by = py(m.RB), ax = px(m.life), ay = py(m.RA);
  svgEl("line", { x1: ax, y1: ay, x2: ax, y2: Y0, stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "4 4" }, svg);
  svgEl("line", { x1: X0, y1: ay, x2: ax, y2: ay, stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "4 4" }, svg);
  svgEl("circle", { cx: bx, cy: by, r: 7, fill: INK, stroke: "#fff", "stroke-width": 2 }, svg);
  svgText(svg, bx - 10, by + 22, "B", { fill: INK, "font-weight": 700, "text-anchor": "end" });
  svgEl("circle", { cx: ax, cy: ay, r: 8, fill: VIOLET, stroke: "#fff", "stroke-width": 2 }, svg);
  var rightSide = ax < X1 - 150;
  svgText(svg, ax + (rightSide ? 12 : -12), ay - 10, "A: L_A/L_B = " + lifeText(m.life), { fill: VIOLET, "font-weight": 700, "text-anchor": rightSide ? "start" : "end" });
}
function lifeText(v) { return v >= 10 ? fmt(v, 1) : v >= 1 ? fmt(v, 2) : fmt(v, 3); }
function lifeRead(m) {
  var times = m.loadRatio === 2 ? "twice" : fmt(m.loadRatio, 2) + " times";
  var how = m.life < 1 ? "bearing A lasts " + (m.loadRatio === 2 ? "one eighth" : lifeText(m.life)) + " as long as B." :
    m.life > 1 ? "bearing A lasts " + lifeText(m.life) + " times as long as B." : "the two last equally long.";
  return "R_A = " + m.RA + " N, " + times + " R_B. L_A/L_B = (R_B/R_A)³ = (" + m.RB + "/" + m.RA + ")³ = " + lifeText(m.life) + ": " + how;
}
function sliderRow(id, label, min, max, step, value) {
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": id }); lab.innerHTML = label;
  var input = el("input", { id: id, type: "range", min: String(min), max: String(max), step: String(step), value: String(value) });
  var out = el("output", { "for": id });
  row.appendChild(lab); row.appendChild(input); row.appendChild(out);
  return { row: row, input: input, out: out };
}
// Until the student commits, the slide keeps its figure (.piece-hook); then
// the live chart takes its place.
function hook(api, fig, committed) {
  api.el.querySelectorAll(".piece-hook").forEach(function (n) { n.style.display = committed ? "none" : ""; });
  fig.style.display = committed ? "" : "none";
}

Deck.piece("week13-l35-bearing", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img" });
  var load = sliderRow(api.id + "-r", "Load on bearing A, R<sub>A</sub>", SLIDER[0], SLIDER[1], SLIDER[2], st.RA || RB_REF);
  var sliders = el("div", { "class": "controls" });
  sliders.appendChild(load.row);
  var read = el("p", { "class": "read" });
  var note = el("p", { "class": "small" });
  note.innerHTML = rich("Two identical ball bearings; B carries R_B = " + RB_REF + " N throughout. R: the radial load, written F in this slide's equation. L: the life in revolutions. The L35 page writes the relation as L_A/L_B = (R_B/R_A)³.");
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var badge = el("span", { "class": "badge" }, "Done");
  [svg, sliders, read, fb, badge, note].forEach(function (n) { fig.appendChild(n); });
  var ask = el("p", { "class": "read", id: api.id + "-ask" }, "A ball bearing's load doubles. Its life becomes:");
  var pred = choiceGroup(api.id + "-pred", [["half", "half"], ["quarter", "a quarter"], ["eighth", "an eighth"], ["other", "other"]], st.prediction, function (v) {
    st.prediction = v; api.save(); unlock(); update();
  });
  pred.setAttribute("aria-labelledby", api.id + "-ask");
  [ask, pred].forEach(function (n) { ctl.appendChild(n); });
  function unlock() { lock(sliders, !st.prediction); load.input.disabled = !st.prediction; hook(api, fig, !!st.prediction); }
  function update() {
    var RA = parseInt(load.input.value, 10), m = bearing(RA);
    load.out.textContent = RA + " N";
    drawLife(svg, m);
    svg.setAttribute("aria-label", "Load against life on logarithmic axes for two identical ball bearings: B at " + m.RB + " N, A at " + RA +
      " N, so A's life is " + lifeText(m.life) + " of B's");
    read.innerHTML = rich(lifeRead(m));
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the slider."); return; }
    var named = { half: "half", quarter: "a quarter", eighth: "an eighth", other: "other" }[st.prediction];
    if (RA === 2 * RB_REF) {
      var ok = st.prediction === "eighth";
      setFb(fb, ok, (ok ? "As you predicted, an eighth: " : "You chose " + named + ". It is an eighth: ") +
        "the life goes as the inverse cube of the load, so twice the load leaves (1/2)³ = 0.125 of it.");
      st.seen = true; api.save(); api.done();
    } else if (!st.seen) {
      setFb(fb, null, "Move R_A to " + 2 * RB_REF + " N, twice bearing B's load.");
    } else if (RA > RB_REF) {
      setFb(fb, null, "Each 26 percent more load halves the life again: 1.26³ = 2.00.");
    } else if (RA < RB_REF) {
      setFb(fb, null, "A lighter load stretches the life just as steeply: half the load gives eight times the life.");
    } else {
      setFb(fb, null, "Equal loads, equal lives.");
    }
  }
  load.input.addEventListener("input", function () { st.RA = parseInt(load.input.value, 10); api.save(); update(); });
  unlock(); update();
});

})(typeof window !== "undefined" ? window : globalThis);
