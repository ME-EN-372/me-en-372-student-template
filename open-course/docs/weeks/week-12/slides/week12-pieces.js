/* Week 12 interactive pieces for the L33 presentation (joint stiffness) and
   the L34 presentation (bolt fatigue and bolt patterns).

   The top half is pure arithmetic with no page access: the seeded problem
   generator and the fixed joint's load sweep. checks/check_week12_pieces.py
   runs it under Node for every problem number, 0 to 9999, and compares each
   result with its own Python version (checks/week12_pieces_ref.py). The
   bottom half draws the pieces and wires them to ../../../assets/deck/deck.js,
   which saves their state in the browser.

   Units: forces in kN, stiffnesses in kN/mm. Relations as the deck writes
   them: C = k_b/(k_b + k_m), F_b = CP + F_i, F_m = (1 - C)P - F_i while the
   faces touch, P_0 = F_i/(1 - C), and F_b = P once they part. L34's bolt
   group: an eccentric load is a direct shear V/N on every bolt, parallel to
   the load, plus a couple whose share M r_j / sum(r^2) on bolt j is at right
   angles to its radius. */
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
var SALT = { share: 0x5A4E12 };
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
function vals(o) { return Object.keys(o).map(function (k) { return o[k]; }); }

/* The deck's M12 class 10.9 joint (L33 slides 4 to 9). */
var KB = 518.8, KM = 2235, FP = 69.97;

/* Piece: your own joint. Stiffnesses, preload and load drawn as whole
   numbers; the faces stay together with a margin and the bolt stays below
   the deck's proof load, so the closed-joint relations apply. */
function share(p) {
  var r = stream(p, "share");
  for (var tries = 1; tries < 200; tries++) {
    var kb = pick(r, range(300, 900, 20));
    var km = pick(r, range(600, 4000, 50));
    var Fi = pick(r, range(20, 52, 1));
    var P = pick(r, range(6, 40, 1));
    var C = kb / (kb + km);
    var bolt = C * P, members = (1 - C) * P;
    var Fb = bolt + Fi, clamp = Fi - members;
    var mistakesShare = { members: members, whole: P, ratio: kb / km * P, total: Fb };
    var mistakesClamp = { boltshare: Fi - bolt, whole: Fi - P, noFi: members, same: Fi, boltF: Fb };
    if (C >= 0.12 && C <= 0.45 && clamp >= 0.2 * Fi && Fb < FP &&
        separated([bolt].concat(vals(mistakesShare)), 4) &&
        separated([clamp, -clamp].concat(vals(mistakesClamp)), 4)) {
      return { problem: p, tries: tries, kb: kb, km: km, Fi: Fi, P: P, C: C, bolt: bolt, members: members,
               Fb: Fb, clamp: clamp, Fm: -clamp, P0: Fi / (1 - C),
               mistakesShare: mistakesShare, mistakesClamp: mistakesClamp };
    }
  }
  throw new Error("share: no problem for " + p);
}

/* Piece: separation or the proof load. The deck's joint with the preload at
   k twentieths of F_p (the slide's 0.75 is k = 15), under a load P in kN. */
function joint(k, P) {
  var C = KB / (KB + KM), Fi = k * FP / 20;
  var P0 = Fi / (1 - C);
  var together = P < P0;
  var Fb = together ? C * P + Fi : P;
  var Fm = together ? (1 - C) * P - Fi : 0;
  // The load at which the bolt reaches F_p: on the line F_b = P after the
  // faces part, or on the shallow line CP + F_i before they do.
  var Pproof = Fi < (1 - C) * FP ? FP : (FP - Fi) / C;
  var first = P0 < Pproof ? "sep" : P0 > Pproof ? "proof" : "same";
  return { k: k, P: P, C: C, Fi: Fi, P0: P0, together: together, Fb: Fb, Fm: Fm, Pproof: Pproof, first: first,
           switchFi: (1 - C) * FP };
}

/* Piece: the brake rotor (L34). Six bolts on a circle of radius r; the pad
   force F acts at R = K r from the center, along the counterclockwise
   tangent at the caliper's angle (degrees, counterclockwise from the right).
   Bolt j (1 to 6, clockwise from the top) sits at 90 - 60 (j - 1) degrees.
   Each bolt's load is returned as a multiple of the direct share F/6: the
   direct share is the unit vector of F, and the couple F R gives each bolt
   K times that, along the counterclockwise tangent at the bolt. */
var K = 3, NBOLT = 6;
function rad(deg) { return deg * Math.PI / 180; }
function rotor(cal) {
  var c = rad(cal), tx = -Math.sin(c), ty = Math.cos(c);
  var bolts = [], max = 0;
  for (var j = 0; j < NBOLT; j++) {
    var ang = 90 - 60 * j, a = rad(ang);
    var sx = -K * Math.sin(a), sy = K * Math.cos(a);
    var fx = tx + sx, fy = ty + sy;
    var size = Math.sqrt(fx * fx + fy * fy);
    // How far round from the caliper the bolt sits, 0 to 180 degrees.
    var d = ((ang - cal) % 360 + 360) % 360;
    bolts.push({ bolt: j + 1, angle: ang, sep: d > 180 ? 360 - d : d, px: tx, py: ty, sx: sx, sy: sy, fx: fx, fy: fy, size: size });
    if (size > max) max = size;
  }
  var hardest = bolts.filter(function (b) { return b.size > max - 1e-9; }).map(function (b) { return b.bolt; });
  return { cal: cal, K: K, bolts: bolts, max: max, hardest: hardest };
}
// The verdict on a pick: a bolt number 1 to 6, or "all".
function rotorVerdict(r, pick) {
  if (pick === "all") return "all";
  var b = r.bolts[pick - 1];
  if (r.hardest.indexOf(pick) >= 0) return "right";
  return b.sep >= 150 ? "opposite" : b.sep >= 90 ? "far" : "near";
}

var W12 = { mulberry32: mulberry32, stream: stream, share: share, joint: joint, rotor: rotor, rotorVerdict: rotorVerdict,
            KB: KB, KM: KM, FP: FP, K: K };
if (typeof module !== "undefined" && module.exports) module.exports = W12;
global.W12 = W12;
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
  var t = svgEl("text", Object.assign({ x: x, y: y, "font-size": 16, fill: INK }, attrs || {}), parent);
  t.textContent = text;
  return t;
}
// A label with one subscript: main, sub, then the rest back on the baseline.
function svgSub(parent, x, y, main, sub, rest, attrs) {
  var t = svgText(parent, x, y, "", attrs);
  svgEl("tspan", {}, t).textContent = main;
  svgEl("tspan", { dy: 4, "font-size": "75%" }, t).textContent = sub;
  svgEl("tspan", { dy: -4 }, t).textContent = rest;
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
// Feedback and solutions are built only from this file's own text and numbers,
// never from what a student typed, so they may carry subscript markup.
function rich(text) { return String(text).replace(/\b([kFPn])_([bmip0L])\b/g, "$1<sub>$2</sub>"); }
// A locked step is dimmed and out of reach of the mouse and the keyboard.
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
// In a slide's fixed-height card only the drawing may shrink; text and
// controls keep their full height.
function keep(nodes) { nodes.forEach(function (n) { n.style.flexShrink = "0"; }); }
function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }

/* Two springs in parallel between two rigid bars, pulled apart by P. */
function drawSprings(svg, J, split) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 520 214");
  var xb = 185, xm = 335, top = 44, bot = 164;
  function zig(x, w, n, color, width) {
    var y = top + 12, step = (bot - top - 24) / n, d = "M" + x + " " + top + " L" + x + " " + y;
    for (var i = 0; i < n; i++) {
      d += " L" + (x + (i % 2 ? -w : w)) + " " + (y + step / 2);
      y += step;
      d += " L" + x + " " + y;
    }
    d += " L" + x + " " + bot;
    svgEl("path", { d: d, fill: "none", stroke: color, "stroke-width": width, "stroke-linejoin": "round" }, svg);
  }
  svgEl("rect", { x: 110, y: 30, width: 300, height: 14, fill: "#e3e7ef", stroke: INK, "stroke-width": 1.5 }, svg);
  svgEl("rect", { x: 110, y: 164, width: 300, height: 14, fill: "#e3e7ef", stroke: INK, "stroke-width": 1.5 }, svg);
  zig(xb, 12, 8, BLUE, 3);
  zig(xm, 18, 8, VIOLET, 6);
  // P pulls the bars apart.
  svgEl("line", { x1: 260, y1: 30, x2: 260, y2: 10, stroke: RED, "stroke-width": 4 }, svg);
  svgEl("path", { d: "M252 14 L260 2 L268 14 Z", fill: RED }, svg);
  svgEl("line", { x1: 260, y1: 178, x2: 260, y2: 200, stroke: RED, "stroke-width": 4 }, svg);
  svgEl("path", { d: "M252 196 L260 208 L268 196 Z", fill: RED }, svg);
  svgText(svg, 274, 17, "P = " + fmt(J.P, 0) + " kN", { fill: RED });
  svgText(svg, xb - 22, 96, "bolt", { "text-anchor": "end", fill: BLUE });
  svgSub(svg, xb - 22, 116, "k", "b", " = " + J.kb + " kN/mm", { "text-anchor": "end", fill: BLUE, "font-size": 15 });
  svgText(svg, xm + 26, 96, "members", { fill: VIOLET });
  svgSub(svg, xm + 26, 116, "k", "m", " = " + J.km + " kN/mm", { fill: VIOLET, "font-size": 15 });
  if (split) {
    svgText(svg, xb - 22, 140, "takes " + fmt(J.bolt, 2) + " kN", { "text-anchor": "end", fill: BLUE, "font-weight": 700 });
    svgText(svg, xm + 26, 140, "give up " + fmt(J.members, 2) + " kN", { fill: VIOLET, "font-weight": 700 });
  }
}

/* ================================================================ L33 pieces */

/* Your own joint: the bolt's share of P, then the clamp left in the members. */
Deck.piece("week12-l33-share", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "Your joint as two springs in parallel between two rigid bars: the bolt and the stiffer members, pulled apart by the external load P" });
  function inputRow(label, unit, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = label;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var u = el("span", { "class": "read" }, unit);
    var b = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp); row.appendChild(u); row.appendChild(b);
    return { row: row, inp: inp, btn: b };
  }
  var s1 = inputRow("Bolt's share of <i>P</i> =", "kN", api.id + "-bolt");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  var s2 = inputRow("Clamp left in the members, −F<sub>m</sub> =", "kN", api.id + "-clamp");
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  step2.appendChild(s2.row); step2.appendChild(fb2);
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another joint");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  [head, svg, s1.row, fb1, step2].forEach(function (n) { fig.appendChild(n); });
  keep([head, s1.row, fb1, step2]);
  [foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var J;
  var SHARE_HINT = {
    members: "That is the members' share, (1 − C)P: the stiffnesses are swapped. The bolt's share puts k_b on top, C = k_b/(k_b + k_m).",
    whole: "That is the whole load. While the faces touch, the bolt and the members share it as springs in parallel.",
    ratio: "C divides k_b by the sum k_b + k_m, not by k_m alone.",
    total: "That is the bolt's whole tension, F_b = CP + F_i. The question asks only for the part of P that reaches the bolt."
  };
  var CLAMP_HINT = {
    boltshare: "That subtracts the bolt's share from the preload. The members give up the rest of the load, (1 − C)P.",
    whole: "That takes the whole load off the clamp. The bolt carries CP of it, so the members lose only (1 − C)P.",
    noFi: "That is what the members give up. The clamp left is the preload minus it.",
    same: "The clamp does fall as the load comes on: the members give up (1 − C)P of their squeeze.",
    boltF: "That is the bolt's tension, F_b. The members' clamp falls while the bolt's tension rises."
  };
  function setup() {
    var p = api.problem();
    J = share(p);
    if (st.problem !== p) { st.problem = p; st.bolt = null; st.clamp = null; st.tries = 0; api.save(); }
    var NB = "\u00a0";
    head.innerHTML = rich("Problem " + p + ": a bolted joint with k_b" + NB + "=" + NB + J.kb + NB + "kN/mm and k_m" + NB + "=" + NB + J.km +
      NB + "kN/mm is preloaded to F_i" + NB + "=" + NB + J.Fi + NB + "kN. An external pull of P" + NB + "=" + NB + J.P + NB + "kN per bolt comes on.");
    s1.inp.value = st.bolt ? st.bolt.text : ""; s2.inp.value = st.clamp ? st.clamp.text : "";
    setFb(fb1, st.bolt ? st.bolt.ok : null, st.bolt ? st.bolt.fb : "");
    setFb(fb2, st.clamp ? st.clamp.ok : null, st.clamp ? st.clamp.fb : "");
    lock(step2, !(st.bolt && st.bolt.ok));
    drawSprings(svg, J, !!(st.bolt && st.bolt.ok));
    sol.hidden = true; sol.textContent = "";
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  s1.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s1.inp.value);
    var r = Deck.classify(v, J.bolt, mistakes(J.mistakesShare, SHARE_HINT), {
      units: "Off by a factor of 1000: give the force in kN.",
      sign: "The bolt's tension rises, so its share of P is positive.",
      generic: "Find the joint constant C = k_b/(k_b + k_m) first. The bolt's share is C times P."
    });
    var text = r.ok ? "Right: C = " + fmt(J.C, 4) + ", so the bolt takes CP = " + fmt(J.bolt, 2) +
      " kN and the members give up (1 − C)P = " + fmt(J.members, 2) + " kN." : r.hint;
    st.bolt = { text: s1.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok);
    drawSprings(svg, J, r.ok);
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var v = Deck.parseNumber(s2.inp.value);
    var r;
    // F_m itself, negative while the members are squeezed, is the same answer.
    if (isFinite(v) && v < 0 && Deck.near(-v, J.clamp, 0.01)) r = { ok: true };
    else r = Deck.classify(v, J.clamp, mistakes(J.mistakesClamp, CLAMP_HINT), {
      units: "Off by a factor of 1000: give the force in kN.",
      generic: "The members start with the preload F_i of squeeze and give up (1 − C)P of it."
    });
    var text = r.ok ? "Right: F_m = (1 − C)P − F_i = " + fmt(J.Fm, 2) + " kN, so " + fmt(J.clamp, 2) +
      " kN of clamp is left and the faces stay together. The bolt's tension is F_b = " + fmt(J.Fb, 2) + " kN." : r.hint;
    st.clamp = { text: s2.inp.value, ok: r.ok, fb: text }; st.tries = (st.tries || 0) + 1;
    if (r.ok) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, r.ok, text);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  showSol.addEventListener("click", function () {
    sol.hidden = false;
    sol.innerHTML = rich("1. C = k_b/(k_b + k_m) = " + J.kb + "/(" + J.kb + " + " + J.km + ") = " + fmt(J.C, 4) + ". " +
      "2. The bolt's share: CP = " + fmt(J.C, 4) + "(" + J.P + ") = " + fmt(J.bolt, 2) + " kN. " +
      "3. The members give up (1 − C)P = " + fmt(J.members, 2) + " kN of their squeeze, so F_m = " + fmt(J.members, 2) +
      " − " + J.Fi + " = " + fmt(J.Fm, 2) + " kN: " + fmt(J.clamp, 2) + " kN of clamp is left, and the faces still touch. " +
      "4. The bolt's tension: F_b = CP + F_i = " + fmt(J.Fb, 2) + " kN.");
  });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

/* Separation or the proof load: predict, then raise the load and the preload. */
Deck.piece("week12-l33-proof", function (api) {
  var fig = api.slot("figure"), st = api.state;
  var ask = el("p", { "class": "read" }, "As the load on the M12 joint grows from zero, which comes first?");
  var pred = choiceGroup(api.id + "-pred", [["sep", "The faces part"], ["proof", "The bolt reaches its proof load"], ["same", "Both at once"]],
    st.prediction, function (v) { st.prediction = v; api.save(); unlock(); update(); });
  var svg = svgEl("svg", { role: "img", "aria-label": "Bolt force against external load for the slide's joint, with the proof load as a dashed line" });
  var controls = el("div", { "class": "controls" });
  function sliderRow(label, id, min, max, value) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = label;
    var s = el("input", { id: id, type: "range", min: String(min), max: String(max), step: "1", value: String(value) });
    var out = el("output", { "for": id });
    row.appendChild(lab); row.appendChild(s); row.appendChild(out);
    controls.appendChild(row);
    return { s: s, out: out };
  }
  var load = sliderRow("Load, <i>P</i>:", api.id + "-p", 0, 90, st.P === undefined ? 24 : st.P);
  var pre = sliderRow("Preload, <i>F</i><sub>i</sub>/<i>F</i><sub>p</sub>:", api.id + "-fi", 10, 19, st.k === undefined ? 15 : st.k);
  var read = el("p", { "class": "read" });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  [ask, pred, svg, controls, read, fb].forEach(function (n) { fig.appendChild(n); });
  keep([ask, pred, controls, read, fb]);
  function unlock() {
    var off = !st.prediction;
    controls.classList.toggle("locked", off);
    load.s.disabled = off; pre.s.disabled = off;
  }
  var X0 = 62, X1 = 618, Y0 = 228, Y1 = 14, MAX = 90;
  function px(P) { return X0 + (X1 - X0) * P / MAX; }
  function py(F) { return Y0 - (Y0 - Y1) * F / MAX; }
  function draw(m, open) {
    clear(svg);
    svg.setAttribute("viewBox", "0 0 640 262");
    for (var g = 0; g <= MAX; g += 10) {
      svgEl("line", { x1: px(g), y1: Y0, x2: px(g), y2: Y0 + 5, stroke: GRID, "stroke-width": 1.5 }, svg);
      svgEl("line", { x1: X0 - 5, y1: py(g), x2: X0, y2: py(g), stroke: GRID, "stroke-width": 1.5 }, svg);
      if (g % 20 === 0) {
        svgText(svg, px(g), Y0 + 21, String(g), { "text-anchor": "middle", fill: MUTED, "font-size": 14 });
        svgText(svg, X0 - 9, py(g) + 5, String(g), { "text-anchor": "end", fill: MUTED, "font-size": 14 });
      }
    }
    svgEl("line", { x1: X0, y1: Y0, x2: X1, y2: Y0, stroke: INK, "stroke-width": 1.5 }, svg);
    svgEl("line", { x1: X0, y1: Y0, x2: X0, y2: Y1, stroke: INK, "stroke-width": 1.5 }, svg);
    svgText(svg, X1, Y0 - 8, "load P (kN)", { "text-anchor": "end", fill: MUTED, "font-size": 14 });
    svgText(svg, X0 + 8, Y1 + 4, "bolt force (kN)", { fill: MUTED, "font-size": 14 });
    // The proof load.
    svgEl("line", { x1: X0, y1: py(FP), x2: X1, y2: py(FP), stroke: RED, "stroke-width": 2, "stroke-dasharray": "8 5" }, svg);
    svgText(svg, X0 + 8, py(FP) - 7, "proof load, 69.97 kN", { fill: RED, "font-size": 15 });
    if (open) {
      // Once the faces part, the bolt carries all of P: the line F_b = P.
      svgEl("line", { x1: px(0), y1: py(0), x2: px(MAX), y2: py(MAX), stroke: GRID, "stroke-width": 1.5, "stroke-dasharray": "5 5" }, svg);
      svgSub(svg, px(44), py(36) + 6, "F", "b", " = P once apart", { fill: MUTED, "font-size": 14 });
    }
    // The bolt force, traced only as far as the load has gone: CP + F_i
    // while the faces touch, then P.
    var knee = Math.min(m.P0, m.P);
    var d = "M" + px(0) + " " + py(m.Fi) + " L" + px(knee) + " " + py(m.C * knee + m.Fi);
    if (m.P > m.P0) d += " L" + px(m.P) + " " + py(m.P);
    svgEl("path", { d: d, fill: "none", stroke: BLUE, "stroke-width": 3.5 }, svg);
    if (m.P >= m.P0) {
      svgEl("circle", { cx: px(m.P0), cy: py(m.P0), r: 5, fill: "#fff", stroke: BLUE, "stroke-width": 2.5 }, svg);
      svgText(svg, px(m.P0) + 9, py(m.P0) + 20, "faces part, " + fmt(m.P0, 1), { fill: BLUE, "font-size": 15 });
    }
    if (m.P >= m.Pproof) svgEl("circle", { cx: px(m.Pproof), cy: py(FP), r: 6, fill: RED }, svg);
    // Where the slider is.
    svgEl("line", { x1: px(m.P), y1: Y0, x2: px(m.P), y2: py(m.Fb), stroke: VIOLET, "stroke-width": 2, "stroke-dasharray": "4 4" }, svg);
    svgEl("circle", { cx: px(m.P), cy: py(m.Fb), r: 7, fill: VIOLET }, svg);
  }
  function update() {
    var P = parseInt(load.s.value, 10), k = parseInt(pre.s.value, 10);
    var m = joint(k, P);
    load.out.textContent = P + " kN";
    pre.out.textContent = fmt(k / 20, 2);
    draw(m, !!st.prediction);
    var where = m.together
      ? "At P = " + P + " kN the faces touch: F_b = " + fmt(m.Fb, 1) + " kN, and the members keep " + fmt(-m.Fm, 1) + " kN of clamp."
      : "At P = " + P + " kN the faces have parted: the bolt carries all of P, F_b = " + fmt(m.Fb, 1) + " kN.";
    if (m.Fb > FP) where += " That is above the proof load, so the bolt has taken a permanent set and these lines no longer hold.";
    // Which came first is said only once the load has passed it.
    var passed = P >= Math.min(m.P0, m.Pproof);
    var proof = !passed ? "" : m.first === "sep"
      ? " The faces parted first, at P_0 = " + fmt(m.P0, 1) + " kN" + (P >= m.Pproof ? "; the bolt reached its proof load at P = " + fmt(m.Pproof, 2) + " kN." : ".")
      : " The bolt reached its proof load first, at P = " + fmt(m.Pproof, 1) + " kN, while the faces still touched" + (P >= m.P0 ? "; they parted at P_0 = " + fmt(m.P0, 1) + " kN." : ".");
    read.innerHTML = rich("F_i = " + fmt(m.Fi, 2) + " kN. " + where + proof);
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the load."); return; }
    if (k === 15 && !m.together) {
      var right = st.prediction === "sep";
      var lead = { sep: "As you predicted, ", proof: "Not the proof load: ", same: "Not both at once: " }[st.prediction];
      setFb(fb, right, lead + "the faces part first, at 64.7 kN, with the bolt still below its 69.97 kN proof load. " +
        "Past that the bolt carries all of P. Now try a higher preload.");
      api.done();
    } else if (k === 15) {
      setFb(fb, null, "The worked example's joint, F_i = 0.75F_p. Raise the load and watch the bolt force.");
    } else if (!passed) {
      setFb(fb, null, "Raise the load until the faces part or the bolt reaches its proof load.");
    } else if (m.first === "proof") {
      setFb(fb, null, "Above F_i = (1 − C)F_p = " + fmt(m.switchFi, 1) + " kN the proof load comes first: n_L < n_0, and the bolt reaches it while the faces still touch.");
    } else {
      setFb(fb, null, "Below F_i = (1 − C)F_p = " + fmt(m.switchFi, 1) + " kN the faces part first: n_0 < n_L, so n_L never applies.");
    }
  }
  load.s.addEventListener("input", function () { st.P = parseInt(load.s.value, 10); api.save(); update(); });
  pre.s.addEventListener("input", function () { st.k = parseInt(pre.s.value, 10); api.save(); update(); });
  unlock(); update();
});

/* ================================================================ L34 pieces */

/* Six bolts hold a brake rotor: pick the bolt that works hardest, then move
   the caliper and watch the worst load follow it. */
Deck.piece("week12-l34-rotor", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var CAL0 = 30;                                  // the caliper starts in line with bolt 2
  var svg = svgEl("svg", { role: "img", "aria-label": "A brake rotor with six bolts on a circle around its center, numbered 1 to 6 clockwise from the top, and the caliper gripping the rim" });
  var ask = el("p", { "class": "read" }, "Tap the bolt that works hardest, or choose all six the same, then check.");
  var opts = [1, 2, 3, 4, 5, 6].map(function (n) { return [String(n), String(n)]; }).concat([["all", "All six the same"]]);
  var pick = choiceGroup(api.id + "-pick", opts, st.pick || null, function (v) { st.pick = v; api.save(); draw(); });
  pick.querySelectorAll("input").forEach(function (i) { if (i.value !== "all") i.setAttribute("aria-label", "Bolt " + i.value); });
  pick.setAttribute("aria-label", "The bolt that works hardest");
  var pickRow = el("div", { "class": "row" });
  pickRow.appendChild(el("span", { "class": "read" }, "Bolt:"));
  pickRow.appendChild(pick);
  var row = el("div", { "class": "row" });
  var check = el("button", { type: "button", "class": "primary" }, "Check");
  var show = el("button", { type: "button" }, "Show the forces");
  var badge = el("span", { "class": "badge" }, "Done");
  row.appendChild(check); row.appendChild(show); row.appendChild(badge);
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  var read = el("p", { "class": "read" });
  [svg, ask, pickRow, row, fb, read].forEach(function (n) { fig.appendChild(n); });
  keep([ask, pickRow, row, fb, read]);
  var explore = el("div", { "class": "controls" });
  var calRow = el("div", { "class": "row" });
  var calLab = el("label", { "for": api.id + "-cal" }, "Caliper position:");
  var cal = el("input", { id: api.id + "-cal", type: "range", min: "0", max: "345", step: "15", value: String(st.cal === undefined ? CAL0 : st.cal) });
  var calOut = el("output", { "for": api.id + "-cal" });
  calRow.appendChild(calLab); calRow.appendChild(cal); calRow.appendChild(calOut);
  explore.appendChild(calRow);
  ctl.appendChild(explore);
  var HINT = {
    right: "Right. The pad force is the same force at the center plus a couple. The force gives every bolt an equal share, parallel to it; the couple gives each a share at right angles to its radius. The two line up, and add, at the bolt nearest the caliper.",
    all: "Equal shares would come from a pure couple, a torque with no net force. The pads push with one force, so every bolt also carries an equal share parallel to it, which adds to the couple's share at one bolt and takes away at another.",
    opposite: "Opposite the caliper the couple's share points against the pad force, so the two partly cancel: this bolt works least.",
    near: "Here the couple's share is at 60 degrees to the pad force, so the two add only in part. Look for the bolt where they line up.",
    far: "Here the couple's share is at 120 degrees to the pad force, so the two partly cancel. Look for the bolt where they line up."
  };
  var CX = 210, CY = 200, RB = 52, RP = K * RB, S = 22;          // px; S px per direct share F/6
  function at(radius, deg) { var a = rad(deg); return [CX + radius * Math.cos(a), CY - radius * Math.sin(a)]; }
  function arrow(x0, y0, x1, y1, color, width) {
    var dx = x1 - x0, dy = y1 - y0, len = Math.sqrt(dx * dx + dy * dy);
    if (len < 1) return;
    var ux = dx / len, uy = dy / len, h = 6 + width * 1.6;
    svgEl("line", { x1: x0, y1: y0, x2: x1 - ux * h * 0.8, y2: y1 - uy * h * 0.8, stroke: color, "stroke-width": width, "stroke-linecap": "round" }, svg);
    svgEl("path", { d: "M" + x1 + " " + y1 + " L" + (x1 - ux * h - uy * h * 0.55) + " " + (y1 - uy * h + ux * h * 0.55) +
      " L" + (x1 - ux * h + uy * h * 0.55) + " " + (y1 - uy * h - ux * h * 0.55) + " Z", fill: color }, svg);
  }
  function revealed() { return !!(st.solved || st.shown); }
  function draw() {
    var c = revealed() ? parseInt(cal.value, 10) : CAL0;
    var r = rotor(c);
    clear(svg);
    svg.setAttribute("viewBox", "0 0 420 400");
    svgEl("circle", { cx: CX, cy: CY, r: 182, fill: "#eef1f6", stroke: INK, "stroke-width": 2 }, svg);
    svgEl("circle", { cx: CX, cy: CY, r: 172, fill: "none", stroke: GRID, "stroke-width": 1.5 }, svg);
    svgEl("circle", { cx: CX, cy: CY, r: 138, fill: "none", stroke: GRID, "stroke-width": 1.5 }, svg);
    svgEl("circle", { cx: CX, cy: CY, r: 30, fill: "#fff", stroke: INK, "stroke-width": 2 }, svg);
    svgEl("circle", { cx: CX, cy: CY, r: RB, fill: "none", stroke: GRID, "stroke-width": 1.2, "stroke-dasharray": "4 4" }, svg);
    // The caliper straddles the rim; the pads push the rotor along its tangent.
    var pc = at(RP, c);
    svgEl("rect", { x: pc[0] - 30, y: pc[1] - 17, width: 60, height: 34, rx: 7, fill: "#3b4458", "fill-opacity": 0.85,
                    transform: "rotate(" + (-c) + " " + pc[0] + " " + pc[1] + ")" }, svg);
    var t = [-Math.sin(rad(c)), -Math.cos(rad(c))];              // counterclockwise tangent on screen
    arrow(pc[0], pc[1], pc[0] + 62 * t[0], pc[1] + 62 * t[1], RED, 4);
    var lp = at(RP + 40, c + 14);
    svgText(svg, lp[0], lp[1], "pad force", { fill: RED, "text-anchor": "middle", "font-size": 15 });
    r.bolts.forEach(function (b) {
      var p = at(RB, b.angle);
      var picked = st.pick === String(b.bolt);
      var hot = revealed() && r.hardest.indexOf(b.bolt) >= 0;
      svgEl("circle", { cx: p[0], cy: p[1], r: 9, fill: hot ? RED : "#fff", stroke: picked ? VIOLET : INK, "stroke-width": picked ? 4 : 2 }, svg);
      var lab = at(RB + 20, b.angle + 22);
      svgText(svg, lab[0], lab[1] + 5, String(b.bolt), { "text-anchor": "middle", "font-size": 15, fill: picked ? VIOLET : INK, "font-weight": picked ? 700 : 400 });
      var hit = svgEl("circle", { cx: p[0], cy: p[1], r: 22, fill: "transparent", style: "cursor:pointer" }, svg);
      hit.addEventListener("click", function () {
        var inp = pick.querySelector('input[value="' + b.bolt + '"]');
        inp.checked = true;
        inp.dispatchEvent(new Event("change"));
        inp.focus();
      });
    });
    if (revealed()) {
      // Each bolt's load in red. Where the two shares line up (the hardest
      // bolt) and where they cancel most (the lightest), also the direct
      // share (blue) and the couple's share (violet), head to tail.
      var least = Math.min.apply(null, r.bolts.map(function (b) { return b.size; }));
      r.bolts.forEach(function (b) {
        var p = at(RB, b.angle);
        if (r.hardest.indexOf(b.bolt) >= 0 || b.size < least + 1e-9) {
          var q = [p[0] + S * b.px, p[1] - S * b.py], e = [q[0] + S * b.sx, q[1] - S * b.sy];
          arrow(p[0], p[1], q[0], q[1], BLUE, 2.5);
          arrow(q[0], q[1], e[0], e[1], VIOLET, 2.5);
        }
        arrow(p[0], p[1], p[0] + S * b.fx, p[1] - S * b.fy, RED, 3.5);
        svgText(svg, p[0] + (S + 7) * b.fx, p[1] - (S + 7) * b.fy + 5, fmt(b.size, 1), { "text-anchor": "middle", "font-size": 15, fill: RED, "font-weight": 700 });
      });
    }
    calOut.textContent = c + "°";
    var off = !revealed();
    explore.classList.toggle("locked", off); cal.disabled = off;
    if (off) { read.textContent = ""; return; }
    var order = r.bolts.slice().sort(function (a, b) { return b.size - a.size || a.bolt - b.bolt; });
    read.innerHTML = rich("Red: the rotor's force on each bolt, in multiples of the direct share F/6. At the hardest and lightest bolts, blue is the direct share and violet the couple's share, " +
      K + " times as large. Largest: " + fmt(r.max, 1) + ", on " +
      (r.hardest.length > 1 ? "bolts " + r.hardest.join(" and ") + ", a pair" : "bolt " + r.hardest[0]) +
      "; smallest: " + fmt(order[order.length - 1].size, 1) + ".");
  }
  check.addEventListener("click", function () {
    if (!st.pick) { setFb(fb, false, "Tap a bolt or choose all six the same first."); return; }
    var v = rotorVerdict(rotor(CAL0), st.pick === "all" ? "all" : parseInt(st.pick, 10));
    st.verdict = v;
    if (v === "right") { st.solved = true; api.done(); }
    api.save();
    setFb(fb, v === "right", HINT[v]);
    draw();
  });
  show.addEventListener("click", function () { st.shown = true; api.save(); draw(); });
  cal.addEventListener("input", function () { st.cal = parseInt(cal.value, 10); api.save(); draw(); });
  if (st.verdict) setFb(fb, st.verdict === "right", HINT[st.verdict]);
  draw();
});

})(typeof window !== "undefined" ? window : globalThis);
