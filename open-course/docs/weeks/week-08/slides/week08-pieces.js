/* Week 8 interactive pieces for the L22 presentation.

   The top half is arithmetic with no page access: the trailer leaf's fixed
   numbers, the verdict for a point placed on its Goodman diagram, and the
   seeded "your own leaf" problems with the wrong answers the hints name.
   checks/check_week08_pieces.py runs it under Node for every problem number,
   0 to 9999, and compares each result with checks/week08_pieces_ref.py.
   The bottom half draws the pieces and wires them to
   ../../../assets/deck/deck.js, which saves their state in the browser.

   Stresses in MPa. The spring steel is the L22 page's Example 1 (a utility
   trailer's leaf spring): S_e = 330 MPa from fatigue tests of shot-peened
   leaves, S_ut = 1400 MPa and S_y = 1250 MPa. The leaf cycles between
   540 and 300 MPa: 420 MPa parked, 120 MPa either way on bumps. */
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
var SALT = { own: 0x6F0D8 };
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

var LEAF = { Se: 330, Sut: 1400, Sy: 1250, smax: 540, smin: 300 };

/* Goodman (mean and amplitude growing together), the largest amplitude at a
   fixed mean, and Langer, for a point (sm, sa) on the leaf's diagram. */
function margins(sm, sa) {
  var g = sa / LEAF.Se + sm / LEAF.Sut;
  var allow = sm >= LEAF.Sut ? 0 : LEAF.Se * (1 - sm / LEAF.Sut);
  return {
    nf: g > 0 ? 1 / g : Infinity,
    allow: allow,
    grow: sa > 0 ? allow / sa : Infinity,
    ny: sm + sa > 0 ? LEAF.Sy / (sm + sa) : Infinity,
    inside: g < 1
  };
}

/* Piece: place the trailer leaf's point. The right point and the points the
   usual slips give, each accepted within PLACE_TOL (a tap on a phone lands
   within a few MPa, not exactly). */
var PLACE_TOL = { sm: 20, sa: 15 };
function placeTargets() {
  var sm = (LEAF.smax + LEAF.smin) / 2, sa = (LEAF.smax - LEAF.smin) / 2;
  return [["right", sm, sa], ["minmean", LEAF.smin, sa], ["maxmean", LEAF.smax, sa],
          ["range", sm, LEAF.smax - LEAF.smin], ["swap", sa, sm], ["maxmin", LEAF.smax, LEAF.smin]];
}
function placeVerdict(sm, sa) {
  var t = placeTargets();
  for (var i = 0; i < t.length; i++) {
    if (Math.abs(sm - t[i][1]) <= PLACE_TOL.sm && Math.abs(sa - t[i][2]) <= PLACE_TOL.sa) return t[i][0];
  }
  var mOk = Math.abs(sm - t[0][1]) <= PLACE_TOL.sm, aOk = Math.abs(sa - t[0][2]) <= PLACE_TOL.sa;
  return mOk ? "amp" : aOk ? "mean" : "both";
}
/* The choice after the point: the largest bump amplitude at the parked mean
   (right), the endurance limit itself, and the load line's amplitude. */
function bumpChoices() {
  var m = margins(420, 120);
  return { right: m.allow, se: LEAF.Se, load: m.nf * 120 };
}

/* Piece: your own leaf. The same steel; the leaf cycles between smax and
   smin, drawn from a parked mean of 200 to 800 MPa and bumps of 40 to 260 MPa
   either way, always in tension. */
function own(p) {
  var r = stream(p, "own");
  for (var tries = 1; tries < 200; tries++) {
    var sm = pick(r, range(200, 800, 10));
    var sa = pick(r, range(40, 260, 10));
    if (sa > sm - 20) continue;
    var smax = sm + sa, smin = sm - sa;
    var nf = 1 / (sa / LEAF.Se + sm / LEAF.Sut);
    var ny = LEAF.Sy / smax;
    var mNf = {
      soderberg: 1 / (sa / LEAF.Se + sm / LEAF.Sy),
      swap: 1 / (sm / LEAF.Se + sa / LEAF.Sut),
      langer: LEAF.Sy / (sa + sm),
      range: 1 / (2 * sa / LEAF.Se + sm / LEAF.Sut),
      maxmean: 1 / (sa / LEAF.Se + smax / LEAF.Sut),
      inverse: sa / LEAF.Se + sm / LEAF.Sut,
      nomean: LEAF.Se / sa
    };
    var mNy = { sut: LEAF.Sut / smax, amp: LEAF.Sy / sa, mean: LEAF.Sy / sm };
    if (nf >= 0.6 && nf <= 3.5 && Math.abs(nf - 1) >= 0.05 &&
        separated([nf].concat(values(mNf)), 3) && separated([ny].concat(values(mNy)), 3)) {
      return { problem: p, tries: tries, sm: sm, sa: sa, smax: smax, smin: smin, nf: nf, ny: ny,
               mistakesNf: mNf, mistakesNy: mNy };
    }
  }
  throw new Error("own: no problem for " + p);
}

var W8 = { mulberry32: mulberry32, stream: stream, LEAF: LEAF, margins: margins, PLACE_TOL: PLACE_TOL,
           placeTargets: placeTargets, placeVerdict: placeVerdict, bumpChoices: bumpChoices, own: own };
if (typeof module !== "undefined" && module.exports) module.exports = W8;
global.W8 = W8;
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
function el(tag, attrs, text) {
  var e = document.createElement(tag);
  Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
  if (text !== undefined) e.textContent = text;
  return e;
}
// Rounds half up, so 1.925 shows as 1.93 whatever its binary value.
function fmt(v, d) {
  if (!isFinite(v)) return "∞";
  var k = Math.pow(10, d), r = Math.round(Math.abs(v) * k * (1 + 1e-12)) / k;
  return (v < 0 && r !== 0 ? "−" : "") + r.toFixed(d);
}
// Feedback is built only from this file's text and numbers, never from what a
// student typed, so it may carry subscript markup.
function rich(text) {
  return String(text).replace(/(σ|S|n)_(max|min|ut|m|a|e|y|f)(?![A-Za-z])/g, "<i>$1</i><sub>$2</sub>");
}
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }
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
    lab.insertAdjacentHTML("beforeend", rich(o[1]));
    box.appendChild(lab);
  });
  return box;
}
var INK = "#14203f", GRID = "#b9bfcc", RED = "#b84f32", BLUE = "#166487", VIOLET = "#7252a6", GREEN = "#24784c", MUTED = "#687187";

/* The leaf's fluctuating-stress diagram: mean stress 0 to 1500 MPa across,
   amplitude 0 to 450 MPa up, in a 560 x 360 viewBox. */
var VB = { w: 560, h: 360, x0: 76, x1: 540, y0: 290, y1: 24, mMax: 1500, aMax: 450 };
function X(sm) { return VB.x0 + (VB.x1 - VB.x0) * sm / VB.mMax; }
function Y(sa) { return VB.y0 - (VB.y0 - VB.y1) * sa / VB.aMax; }
function label(parent, x, y, base, s, attrs, tail) {
  var t = svgEl("text", Object.assign({ x: x, y: y, "font-size": 17, fill: INK }, attrs || {}), parent);
  t.appendChild(document.createTextNode(base));
  if (s) { var ts = svgEl("tspan", { "font-size": 13, dy: 4 }, t); ts.textContent = s; }
  if (tail) { var rest = svgEl("tspan", { dy: s ? -4 : 0 }, t); rest.textContent = tail; }
  return t;
}
function arrowHead(parent, x, y, dir, color) {
  var d = dir === "up" ? "M" + (x - 6) + " " + (y + 10) + " L" + x + " " + y + " L" + (x + 6) + " " + (y + 10) + " Z"
                       : "M" + (x - 6) + " " + (y - 10) + " L" + x + " " + y + " L" + (x + 6) + " " + (y - 10) + " Z";
  svgEl("path", { d: d, fill: color }, parent);
}
/* spec: { point: {sm, sa} or null, load: draw the load line, up: draw the
   fixed-mean path, focus: ring the point } */
function drawGoodman(svg, spec) {
  clear(svg);
  svg.setAttribute("viewBox", "0 0 " + VB.w + " " + VB.h);
  svgEl("path", { d: "M" + X(0) + " " + Y(0) + " L" + X(0) + " " + Y(LEAF.Se) + " L" + X(LEAF.Sut) + " " + Y(0) + " Z",
                  fill: "#edf7fb" }, svg);
  [500, 1000, 1500].forEach(function (v) {
    svgEl("line", { x1: X(v), y1: Y(0), x2: X(v), y2: Y(VB.aMax), stroke: "#eef1f6", "stroke-width": 1 }, svg);
  });
  [100, 200, 300, 400].forEach(function (v) {
    svgEl("line", { x1: X(0), y1: Y(v), x2: X(VB.mMax), y2: Y(v), stroke: "#eef1f6", "stroke-width": 1 }, svg);
  });
  svgEl("path", { d: "M" + X(0) + " " + Y(VB.aMax) + " V" + Y(0) + " H" + X(VB.mMax), fill: "none", stroke: INK, "stroke-width": 2 }, svg);
  [0, 500, 1000, 1500].forEach(function (v) {
    var t = svgEl("text", { x: X(v), y: Y(0) + 20, "font-size": 16, "text-anchor": "middle", fill: MUTED }, svg); t.textContent = String(v);
  });
  [0, 100, 200, 300, 400].forEach(function (v) {
    var t = svgEl("text", { x: X(0) - 8, y: Y(v) + 5, "font-size": 16, "text-anchor": "end", fill: MUTED }, svg); t.textContent = String(v);
  });
  label(svg, X(750) - 70, VB.h - 6, "mean stress, σ", "m", null, " (MPa)");
  label(svg, 6, 14, "amplitude, σ", "a", null, " (MPa)");
  // Langer: sigma_a + sigma_m = S_y, clipped to the plot.
  svgEl("line", { x1: X(LEAF.Sy - VB.aMax), y1: Y(VB.aMax), x2: X(LEAF.Sy), y2: Y(0), stroke: GREEN, "stroke-width": 2.5, "stroke-dasharray": "7 5" }, svg);
  label(svg, X(LEAF.Sy - VB.aMax) + 24, Y(VB.aMax) + 16, "Langer, yield", "", { fill: GREEN, "font-size": 17 });
  svgEl("line", { x1: X(0), y1: Y(LEAF.Se), x2: X(LEAF.Sut), y2: Y(0), stroke: BLUE, "stroke-width": 4 }, svg);
  label(svg, X(250), Y(LEAF.Se * (1 - 250 / LEAF.Sut)) - 12, "Goodman", "", { fill: BLUE, "font-size": 17 });
  label(svg, X(0) + 8, Y(LEAF.Se) - 8, "S", "e", { fill: BLUE, "font-size": 17 });
  label(svg, X(LEAF.Sut) - 4, Y(0) + 38, "S", "ut", { fill: BLUE, "font-size": 17 });
  label(svg, X(LEAF.Sy) - 16, Y(0) + 38, "S", "y", { fill: GREEN, "font-size": 17 });
  var p = spec.point;
  if (!p) return;
  var m = margins(p.sm, p.sa);
  if (spec.load && isFinite(m.nf)) {
    var k = Math.max(1, m.nf);
    svgEl("line", { x1: X(0), y1: Y(0), x2: X(k * p.sm), y2: Y(k * p.sa), stroke: VIOLET, "stroke-width": 2.5, "stroke-dasharray": "6 5" }, svg);
    svgEl("circle", { cx: X(m.nf * p.sm), cy: Y(m.nf * p.sa), r: 5.5, fill: "#fff", stroke: VIOLET, "stroke-width": 2.5 }, svg);
    // Beyond the point when n_f > 1; below and left of it when the line is reached first.
    var t = svgEl("text", m.nf > 1 ? { x: X(m.nf * p.sm) + 9, y: Y(m.nf * p.sa) - 8, "font-size": 17, fill: VIOLET }
                                   : { x: X(m.nf * p.sm) - 10, y: Y(m.nf * p.sa) + 20, "font-size": 17, fill: VIOLET, "text-anchor": "end" }, svg);
    t.textContent = "×" + fmt(m.nf, 2);
  }
  if (spec.up && p.sa !== m.allow) {
    var dir = m.allow > p.sa ? "up" : "down";
    svgEl("line", { x1: X(p.sm), y1: Y(p.sa) + (dir === "up" ? -9 : 9), x2: X(p.sm), y2: Y(m.allow) + (dir === "up" ? 9 : -9),
                    stroke: VIOLET, "stroke-width": 3.5 }, svg);
    arrowHead(svg, X(p.sm), Y(m.allow) + (dir === "up" ? 1 : -1), dir, VIOLET);
    var u = svgEl("text", { x: X(p.sm) + 10, y: Y(m.allow) - 10, "font-size": 17, fill: VIOLET, "font-weight": 700 }, svg);
    u.textContent = fmt(m.allow, 0) + " MPa";
  }
  if (spec.focus) svgEl("circle", { cx: X(p.sm), cy: Y(p.sa), r: 13, fill: "none", stroke: "#166487", "stroke-width": 3 }, svg);
  svgEl("circle", { cx: X(p.sm), cy: Y(p.sa), r: 8, fill: RED, stroke: "#fff", "stroke-width": 2 }, svg);
}
// Where a click or tap lands, in MPa, snapped to 10 MPa (the viewBox is
// letterboxed inside the element, so the scale comes from the smaller side).
function pointerToStress(svg, e) {
  var box = svg.getBoundingClientRect();
  var s = Math.min(box.width / VB.w, box.height / VB.h);
  var ux = (e.clientX - box.left - (box.width - VB.w * s) / 2) / s;
  var uy = (e.clientY - box.top - (box.height - VB.h * s) / 2) / s;
  var sm = (ux - VB.x0) / (VB.x1 - VB.x0) * VB.mMax, sa = (VB.y0 - uy) / (VB.y0 - VB.y1) * VB.aMax;
  return { sm: Math.max(0, Math.min(VB.mMax, Math.round(sm / 10) * 10)),
           sa: Math.max(0, Math.min(VB.aMax, Math.round(sa / 10) * 10)) };
}

/* ================================================================ L22 pieces */

/* Place the trailer leaf's point, then choose how far the bumps can grow. */
Deck.piece("week08-l22-place", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var svg = svgEl("svg", { role: "img", "aria-label": "Goodman diagram for the trailer leaf: amplitude against mean stress, the Goodman line from 330 to 1400 megapascals, the Langer yield line, and the point you place" });
  svg.style.touchAction = "manipulation";
  function sliderRow(text, sub, id, max) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = text + ", <i>σ</i><sub>" + sub + "</sub>";
    var inp = el("input", { id: id, type: "range", min: "0", max: String(max), step: "10" });
    var out = el("output", { "for": id });
    inp.style.width = "auto";
    row.appendChild(lab); row.appendChild(inp); row.appendChild(out);
    return { row: row, inp: inp, out: out };
  }
  var rm = sliderRow("Mean", "m", api.id + "-sm", VB.mMax);
  var ra = sliderRow("Amplitude", "a", api.id + "-sa", VB.aMax);
  var read = el("p", { "class": "read" });
  var checkRow = el("div", { "class": "row" });
  var checkBtn = el("button", { type: "button", "class": "primary" }, "Check the point");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  checkRow.appendChild(checkBtn); checkRow.appendChild(fb1);
  fb1.style.flex = "1 1 240px";
  [svg, rm.row, ra.row, checkRow, read].forEach(function (n) { fig.appendChild(n); });
  var step2 = el("div", { "class": "piece-step" });
  var ask2 = el("p", { "class": "read" }, "Same load, rougher road: the leaf lasts forever while the bump amplitude stays under about");
  var b = bumpChoices();
  var choose = choiceGroup(api.id + "-bump", [["se", fmt(b.se, 0) + " MPa, S_e"], ["right", fmt(b.right, 0) + " MPa"], ["load", fmt(b.load, 0) + " MPa"]],
    st.bump, function (v) { st.bump = v; api.save(); api.done(); update(); });
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  var badge = el("span", { "class": "badge" }, "Done");
  [ask2, choose, fb2, badge].forEach(function (n) { step2.appendChild(n); });
  ctl.appendChild(step2);
  var t = placeTargets()[0];
  if (st.sm === undefined) { st.sm = 700; st.sa = 200; }
  var focused = false, dragging = false;
  var HINT = {
    right: "Right: σ_m = 420 MPa and σ_a = 120 MPa, inside the Goodman line, so the leaf lasts forever by Goodman.",
    minmean: "That puts the mean at σ_min. The mean is halfway between σ_max and σ_min.",
    maxmean: "That puts the mean at σ_max. The mean is halfway between σ_max and σ_min.",
    range: "That amplitude is the whole range, σ_max − σ_min. The amplitude is half the range.",
    swap: "Mean and amplitude are swapped: the mean runs along the horizontal axis, the amplitude up the vertical one.",
    maxmin: "Those are σ_max and σ_min. The diagram's coordinates are the mean and the amplitude.",
    amp: "The mean is right. The amplitude is half the range, (σ_max − σ_min)/2.",
    mean: "The amplitude is right. The mean is halfway between σ_max and σ_min, (σ_max + σ_min)/2.",
    both: "Split the cycle first: the mean is halfway between σ_max and σ_min, and the amplitude is half the range."
  };
  var BUMP = {
    right: "Right. The parked weight fixes the mean, so the point climbs straight up to the line: S_e(1 − σ_m/S_ut) = 330(1 − 420/1400) = 231 MPa, 1.93 times the bumps.",
    se: "That ignores the mean. At σ_m = 420 MPa the line sits lower, at S_e(1 − σ_m/S_ut) = 231 MPa: the parked bend costs 30 percent of the amplitude.",
    load: "181 MPa is on the load line through the origin, the path of an overload that grows the mean too (n_f = 1.51). At the same load only the amplitude grows, straight up to 231 MPa."
  };
  function phase() { return !st.placed ? 0 : !st.bump ? 1 : 2; }
  function moveTo(sm, sa) {
    if (phase() === 1) return;
    st.sm = sm; st.sa = sa; api.save();
    if (phase() === 0) setFb(fb1, null, "");
    update();
  }
  function update() {
    var ph = phase();
    rm.inp.value = String(st.sm); ra.inp.value = String(st.sa);
    rm.out.textContent = st.sm + " MPa"; ra.out.textContent = st.sa + " MPa";
    rm.inp.disabled = ra.inp.disabled = ph === 1;
    lock(step2, ph === 0);
    checkBtn.disabled = ph !== 0;
    drawGoodman(svg, { point: { sm: st.sm, sa: st.sa }, load: ph === 2, up: ph === 2, focus: focused });
    var m = margins(st.sm, st.sa), where = "σ_m = " + st.sm + " MPa, σ_a = " + st.sa + " MPa";
    if (ph === 0) read.innerHTML = rich("Your point: " + where + ".");
    else if (ph === 1) read.innerHTML = rich(where + ", inside the Goodman line.");
    else {
      read.innerHTML = rich(where + ": " + (m.inside ? "inside the Goodman line, infinite life" : "outside the Goodman line, so Goodman predicts a finite life") +
        ". At this mean the amplitude can reach " + fmt(m.allow, 0) + " MPa" + (st.sa > 0 ? " (" + fmt(m.grow, 2) + " times)" : "") +
        "; growing both, n_f = " + fmt(m.nf, 2) + "; Langer, n_y = " + fmt(m.ny, 2) + ". Move the point to compare.");
    }
    if (ph >= 1) setFb(fb1, true, HINT.right);
    if (ph === 2) setFb(fb2, st.bump === "right", BUMP[st.bump]);
    else setFb(fb2, null, ph === 1 ? "Choose an answer to see both paths." : "");
  }
  checkBtn.addEventListener("click", function () {
    var v = placeVerdict(st.sm, st.sa);
    st.tries = (st.tries || 0) + 1;
    if (v === "right") { st.placed = true; st.sm = t[1]; st.sa = t[2]; }
    api.save();
    setFb(fb1, v === "right", HINT[v]);
    update();
  });
  [rm, ra].forEach(function (s) {
    s.inp.addEventListener("input", function () { moveTo(parseInt(rm.inp.value, 10), parseInt(ra.inp.value, 10)); });
    s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); if (!checkBtn.disabled) checkBtn.click(); } });
  });
  // A tap or click puts the point there; a mouse or pen can also drag it.
  svg.addEventListener("click", function (e) { var q = pointerToStress(svg, e); moveTo(q.sm, q.sa); });
  svg.addEventListener("pointerdown", function (e) {
    if (e.pointerType === "touch" || phase() === 1) return;
    dragging = true; try { svg.setPointerCapture(e.pointerId); } catch (err) {}
  });
  svg.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    var q = pointerToStress(svg, e);
    if (q.sm !== st.sm || q.sa !== st.sa) moveTo(q.sm, q.sa);
  });
  ["pointerup", "pointercancel"].forEach(function (n) { svg.addEventListener(n, function () { dragging = false; }); });
  [rm.inp, ra.inp].forEach(function (i) {
    i.addEventListener("focus", function () { focused = true; update(); });
    i.addEventListener("blur", function () { focused = false; update(); });
  });
  update();
});

/* Your own leaf: n_f by modified Goodman, then n_y by Langer. */
Deck.piece("week08-l22-own", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", "aria-label": "Goodman diagram for your leaf: the Goodman and Langer lines; your point and its load line appear once you have n_f" });
  var sol = el("div", { "class": "read" }); sol.hidden = true;
  var foot = el("div", { "class": "row" });
  function inputRow(html, id) {
    var row = el("div", { "class": "row" });
    var lab = el("label", { "for": id }); lab.innerHTML = html;
    var inp = el("input", { id: id, type: "text", inputmode: "decimal", autocomplete: "off" });
    var btn = el("button", { type: "button", "class": "primary" }, "Check");
    row.appendChild(lab); row.appendChild(inp); row.appendChild(btn);
    return { row: row, inp: inp, btn: btn };
  }
  var s1 = inputRow("Fatigue, Goodman: <i>n</i><sub>f</sub> =", api.id + "-nf");
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var s2 = inputRow("Yield, Langer: <i>n</i><sub>y</sub> =", api.id + "-ny");
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  step2.appendChild(s2.row); step2.appendChild(fb2);
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another leaf");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  [showSol, again, badge, count].forEach(function (n) { foot.appendChild(n); });
  [head, svg, foot, sol].forEach(function (n) { fig.appendChild(n); });
  [s1.row, fb1, step2].forEach(function (n) { ctl.appendChild(n); });
  var P;
  var NF_HINT = {
    soderberg: "That uses S_y where S_ut goes: the Soderberg line, more conservative. Modified Goodman runs to S_ut on the mean axis.",
    swap: "Mean and amplitude are swapped: the amplitude goes over S_e, the mean over S_ut.",
    langer: "That is the Langer yield factor, S_y/(σ_a + σ_m): the Goodman line read as the yield line. Fatigue is judged on the line from S_e to S_ut.",
    range: "That uses the whole range as the amplitude. The amplitude is half the range, (σ_max − σ_min)/2.",
    maxmean: "That uses σ_max as the mean. The mean is halfway between σ_max and σ_min.",
    inverse: "That is 1/n_f. Invert it.",
    nomean: "That ignores the mean: S_e/σ_a holds only when σ_m = 0. The parked bend uses up part of the margin."
  };
  var NY_HINT = {
    sut: "That uses S_ut. Yield on the first cycle is judged against S_y.",
    amp: "The largest stress is the amplitude on top of the mean, σ_max = σ_m + σ_a, not σ_a alone.",
    mean: "The largest stress is the mean plus the amplitude, σ_max = σ_m + σ_a, not σ_m alone."
  };
  function mistakes(map, hints) { return Object.keys(map).map(function (k) { return { value: map[k], hint: hints[k], kind: k }; }); }
  function draw() {
    var show = (st.nf && st.nf.ok) || st.shown;
    drawGoodman(svg, { point: show ? { sm: P.sm, sa: P.sa } : null, load: show });
  }
  function setup() {
    var p = api.problem();
    P = own(p);
    if (st.problem !== p) { st.problem = p; st.nf = null; st.ny = null; st.tries = 0; st.shown = false; api.save(); }
    head.innerHTML = rich("Problem " + p + ": the bottom face of your leaf cycles between σ_max = " + P.smax + " MPa and σ_min = " + P.smin + " MPa.");
    s1.inp.value = st.nf ? st.nf.text : ""; s2.inp.value = st.ny ? st.ny.text : "";
    setFb(fb1, st.nf ? st.nf.ok : null, st.nf ? st.nf.fb : "");
    setFb(fb2, st.ny ? st.ny.ok : null, st.ny ? st.ny.fb : "");
    lock(step2, !(st.nf && st.nf.ok) && !st.shown);
    showSol.disabled = !(st.tries > 0);
    sol.hidden = !st.shown; if (st.shown) solution();
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
    draw();
  }
  function solution() {
    var g1 = P.sa / LEAF.Se, g2 = P.sm / LEAF.Sut;
    sol.hidden = false;
    sol.innerHTML = rich("1. σ_m = (" + P.smax + " + " + P.smin + ")/2 = " + P.sm + " MPa and σ_a = (" + P.smax + " − " + P.smin + ")/2 = " + P.sa + " MPa. " +
      "2. Goodman: 1/n_f = " + P.sa + "/330 + " + P.sm + "/1400 = " + fmt(g1, 3) + " + " + fmt(g2, 3) + " = " + fmt(g1 + g2, 3) + ", so n_f = " + fmt(P.nf, 2) + ". " +
      "3. Langer: n_y = 1250/(" + P.sa + " + " + P.sm + ") = " + fmt(P.ny, 2) + ". " +
      "4. Report the smaller, n_f = " + fmt(Math.min(P.nf, P.ny), 2) + ": " +
      (P.nf > 1 ? "above 1, so the leaf lasts forever by Goodman." : "below 1, so Goodman predicts a finite life."));
  }
  function tried() { st.tries = (st.tries || 0) + 1; showSol.disabled = false; }
  s1.btn.addEventListener("click", function () {
    var r = Deck.classify(Deck.parseNumber(s1.inp.value), P.nf, mistakes(P.mistakesNf, NF_HINT), {
      sign: "A factor of safety is positive.",
      units: "Enter the factor of safety as a plain number.",
      generic: "Split the cycle into a mean and an amplitude first, then put the amplitude over S_e and the mean over S_ut."
    });
    var text = r.ok ? "Right: n_f = " + fmt(P.nf, 2) + (P.nf > 1 ? ", above 1: the point is inside the Goodman line." : ", below 1: the point is outside the Goodman line, so Goodman predicts a finite life.") : r.hint;
    st.nf = { text: s1.inp.value, ok: r.ok, fb: text }; tried(); api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok && !st.shown);
    draw();
    if (r.ok) s2.inp.focus();
  });
  s2.btn.addEventListener("click", function () {
    var r = Deck.classify(Deck.parseNumber(s2.inp.value), P.ny, mistakes(P.mistakesNy, NY_HINT), {
      sign: "A factor of safety is positive.",
      units: "Enter the factor of safety as a plain number.",
      generic: "Langer compares the largest stress of the cycle, σ_max = σ_m + σ_a, with S_y."
    });
    var text = r.ok ? "Right: n_y = " + fmt(P.ny, 2) + ". The smaller margin is " + (P.nf <= P.ny ? "n_f, so fatigue governs." : "n_y, so yield governs.") : r.hint;
    st.ny = { text: s2.inp.value, ok: r.ok, fb: text }; tried();
    if (r.ok && st.nf && st.nf.ok) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, r.ok, text);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  });
  [s1, s2].forEach(function (s) { s.inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); s.btn.click(); } }); });
  showSol.addEventListener("click", function () { st.shown = true; api.save(); solution(); lock(step2, false); draw(); });
  again.addEventListener("click", function () { api.nextProblem(); api.save(); setup(); s1.inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
