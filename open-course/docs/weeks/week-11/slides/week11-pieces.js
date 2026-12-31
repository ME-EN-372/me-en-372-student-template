/* Week 11 interactive pieces for the L30 and L31 presentations.

   The top half is pure arithmetic with no page access: the curved-beam ratios
   behind the L30 curvature slider and the seeded screw generator for L31.
   checks/check_week11_pieces.py runs it under Node (checks/dump_pieces.js)
   for every slider position and every problem number, 0 to 9999, and
   compares each result with its own Python version, week11_pieces_ref.py.
   The bottom half draws the pieces and wires them to
   ../../../assets/deck/deck.js, which saves their state in the browser.

   Units: lengths in mm and forces in N inside the generators; torques shown
   in N m. */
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
var SALT = { screw: 0x5C3E7 };
function stream(problem, piece) { return mulberry32((problem * 2654435761 + SALT[piece]) % 4294967296); }
function pick(r, seq) { return seq[r() % seq.length]; }
// True when every pair differs by at least frac of the larger.
function separated(values, frac) {
  for (var i = 0; i < values.length; i++) for (var j = i + 1; j < values.length; j++) {
    if (Math.abs(values[i] - values[j]) < frac * Math.max(Math.abs(values[i]), Math.abs(values[j]))) return false;
  }
  return true;
}

/* L30: a rectangle of depth h = 1 with its centroid at r_c = k, so r_i = k - 1/2
   and r_o = k + 1/2. The deck's r_n = h / ln(r_o / r_i) and
   sigma = M (r_n - r) / (A e r), divided by Mc/I = 6M / (b h^2), give
   c_i h / (6 e r_i) at the inner fiber and -c_o h / (6 e r_o) at the outer. */
function curve(k) {
  var ri = k - 0.5, ro = k + 0.5, rn = 1 / Math.log(ro / ri), e = k - rn;
  return { k: k, rn: rn, e: e, inner: (rn - ri) / (6 * e * ri), outer: -(ro - rn) / (6 * e * ro) };
}
// The slider runs from 1.5 (the worked hook) to 20 in steps of 0.5. The piece
// is done at the first step whose inner fiber is within 3 percent of Mc/I.
var CURVE_MIN = 1.5, CURVE_MAX = 20, CURVE_STEP = 0.5;
function curveDone() {
  for (var k = CURVE_MIN; k <= CURVE_MAX; k += CURVE_STEP) if (curve(k).inner <= 1.03) return k;
  return null;
}

/* L31: your own screw. A square thread lifting F = 5 kN, the thread alone (the
   collar runs on a ball thrust bearing). Major diameter d and pitch p in
   whole mm, one to three starts, f in hundredths (0.05 to 0.16). The slide's relations:
   l = (starts) p, d_m = d - p/2, tan(lambda) = l / (pi d_m), self-locking when
   pi f d_m > l, T_L = (F d_m / 2)(pi f d_m - l) / (pi d_m + f l). */
var F_SCREW = 5000;
function lowerTorque(F, dm, l, f) { return F * dm / 2 * (Math.PI * f * dm - l) / (Math.PI * dm + f * l) / 1000; }
function screw(p) {
  var r = stream(p, "screw");
  for (var tries = 1; tries < 200; tries++) {
    var d = pick(r, [16, 20, 22, 24, 25, 28, 30, 32, 36, 40]);
    var pitch = pick(r, [2, 3, 4, 5, 6, 8]);
    var n = pick(r, [1, 2, 2, 3, 3]);
    var fh = 5 + (r() % 12);                         // f = 0.05 to 0.16
    if (10 * pitch < d || 4 * pitch > d) continue;    // pitch 10 to 25 percent of d
    var f = fh / 100, l = n * pitch, dm = d - pitch / 2;
    var tan = l / (Math.PI * dm);
    // Wrong versions of tan(lambda) that the hints name.
    // With two starts, the pitch for the lead and 2 pi for pi give the same
    // number, so one hint ("half") names both.
    var m = { major: l / (Math.PI * d), nopi: l / dm, degrees: Math.atan(tan) * 180 / Math.PI };
    if (n === 2) m.half = pitch / (Math.PI * dm);
    else m.twopi = l / (2 * Math.PI * dm);
    if (n === 3) m.pitch = pitch / (Math.PI * dm);
    var vals = [tan];
    Object.keys(m).forEach(function (key) { vals.push(m[key]); });
    // Below 0.16, lambda in radians is within 1 percent of tan(lambda), so it
    // is accepted; f stays 10 percent clear of tan(lambda), so the verdict is
    // never a near thing; every named mistake stays 4 percent clear.
    if (tan > 0.16 || Math.abs(f - tan) < 0.1 * Math.max(f, tan) || !separated(vals, 0.04)) continue;
    var TL = lowerTorque(F_SCREW, dm, l, f);
    return { problem: p, tries: tries, d: d, p: pitch, n: n, fh: fh, f: f, l: l, dm: dm, F: F_SCREW,
             tan: tan, holds: Math.PI * f * dm > l, TL: TL, margin: f / tan - 1, mistakes: m };
  }
  throw new Error("screw: no problem for " + p);
}

var W11 = { mulberry32: mulberry32, stream: stream, curve: curve, curveDone: curveDone, screw: screw, lowerTorque: lowerTorque,
            CURVE_MIN: CURVE_MIN, CURVE_MAX: CURVE_MAX, CURVE_STEP: CURVE_STEP };
if (typeof module !== "undefined" && module.exports) module.exports = W11;
global.W11 = W11;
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
var INK = "#14203f", GRID = "#b9bfcc", GREEN = "#24784c", VIOLET = "#7252a6", MUTED = "#687187";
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
function rich(text) { return String(text).replace(/\b([Tdrc])_([Lmnci])\b/g, "$1<sub>$2</sub>"); }
function lock(node, on) { node.classList.toggle("locked", !!on); node.inert = !!on; }
function setFb(node, ok, text) { node.innerHTML = rich(text); node.className = "fb " + (ok === null ? "" : ok ? "ok" : "no"); }

/* ================================================================ L30 piece */

/* The curvature slider: choose where the neutral axis goes, then slide. */
Deck.piece("week11-l30-curve", function (api) {
  var ctl = api.slot("controls"), out = api.slot("feedback"), st = api.state;
  var svg = api.el.querySelector("#curveplot"), input = api.el.querySelector("#rch");
  var ask = el("p", { "class": "read" });
  ask.innerHTML = "As r<sub>c</sub>/h grows, the neutral axis moves:";
  var pred = choiceGroup(api.id + "-pred", [["in", "further in"], ["centroid", "back to the centroid"], ["out", "out past the centroid"]],
    st.prediction, function (v) { st.prediction = v; api.save(); unlock(); draw(); });
  var fb = el("p", { "class": "fb", "aria-live": "polite" });
  ctl.appendChild(ask); ctl.appendChild(pred); out.appendChild(fb);
  var done = curveDone();
  var start = curve(CURVE_MIN);
  var X0 = 70, X1 = 610;
  function Y(v) { return 200 - 130 * v; }
  function unlock() { input.disabled = !st.prediction; }
  function label(x, y, text, color, anchor) {
    var t = svgEl("text", { x: x, y: y, "font-size": 19, "text-anchor": anchor || "middle", fill: color }, svg);
    t.innerHTML = text;
  }
  function draw() {
    var k = parseFloat(input.value), c = curve(k), ri = k - 0.5;
    api.el.querySelector("#rchv").textContent = k.toFixed(1);
    api.el.querySelector("#eh").textContent = c.e.toFixed(4);
    api.el.querySelector("#ri").textContent = c.inner.toFixed(3);
    api.el.querySelector("#ro").textContent = fmt(c.outer, 3);
    input.setAttribute("aria-valuetext", "r c over h " + k.toFixed(1) + ", e over h " + c.e.toFixed(4) +
      ", inner fiber " + c.inner.toFixed(3) + " times M c over I");
    clear(svg);
    svgEl("line", { x1: X0, y1: Y(0), x2: X1, y2: Y(0), stroke: GRID, "stroke-width": 1.5 }, svg);
    svgEl("line", { x1: X0, y1: Y(1.35), x2: X0, y2: Y(-1.3), stroke: INK, "stroke-width": 1.5 }, svg);
    [[1, "1"], [0, "0"], [-1, "−1"]].forEach(function (t) {
      svgEl("line", { x1: X0 - 6, y1: Y(t[0]), x2: X0, y2: Y(t[0]), stroke: INK, "stroke-width": 1.5 }, svg);
      var tx = svgEl("text", { x: X0 - 12, y: Y(t[0]) + 7, "text-anchor": "end", "font-size": 20, fill: INK }, svg);
      tx.textContent = t[1];
    });
    var pc = [], ps = [];
    for (var i = 0; i <= 80; i++) {
      var f = i / 80, r = ri + f, x = X0 + f * (X1 - X0);
      pc.push(x.toFixed(1) + "," + Y((c.rn - r) / (c.e * r) / 6).toFixed(1));
      ps.push(x.toFixed(1) + "," + Y(2 * (k - r)).toFixed(1));
    }
    svgEl("polyline", { points: ps.join(" "), fill: "none", stroke: "#8a8a8a", "stroke-width": 3, "stroke-dasharray": "9 6" }, svg);
    svgEl("polyline", { points: pc.join(" "), fill: "none", stroke: VIOLET, "stroke-width": 4 }, svg);
    // The centroid (dashed, mid-depth) and the neutral axis (solid, where the curve crosses zero).
    var xc = (X0 + X1) / 2, xn = X0 + (c.rn - ri) * (X1 - X0);
    svgEl("line", { x1: xc, y1: Y(0) - 60, x2: xc, y2: Y(0) + 60, stroke: MUTED, "stroke-width": 2, "stroke-dasharray": "4 4" }, svg);
    svgEl("line", { x1: xn, y1: Y(0) - 22, x2: xn, y2: Y(0) + 22, stroke: VIOLET, "stroke-width": 4 }, svg);
    label(xc + 8, Y(0) + 82, "centroid, r<tspan baseline-shift='sub' font-size='14'>c</tspan>", MUTED, "start");
    label(xn - 8, Y(0) + 82, "neutral axis, r<tspan baseline-shift='sub' font-size='14'>n</tspan>", VIOLET, "end");
    var gap = svgEl("text", { x: (X0 + X1) / 2, y: 362, "font-size": 18, "text-anchor": "middle", fill: INK }, svg);
    gap.textContent = "The neutral axis sits " + c.e.toFixed(4) + " h inside the centroid.";
    if (!st.prediction) { setFb(fb, null, "Choose an answer to unlock the slider."); return; }
    if (k >= done) {
      var right = st.prediction === "centroid";
      var said = { "in": "further in", out: "out past the centroid" }[st.prediction];
      setFb(fb, right, (right ? "As you predicted: " : "You predicted it would move " + said + ". ") +
        "e/h falls from " + start.e.toFixed(3) + " at r_c/h = 1.5 to about 0.007 at 11.5, where the inner fiber reads 1.030. " +
        "The neutral axis returns to the centroid.");
      api.done();
    } else {
      setFb(fb, null, "The inner fiber is still " + (100 * (c.inner - 1)).toFixed(1) + " percent above Mc/I. Keep sliding and watch e/h.");
    }
  }
  if (st.k !== undefined) input.value = String(st.k);
  input.addEventListener("input", function () { st.k = parseFloat(input.value); api.save(); draw(); });
  unlock(); draw();
});

/* ================================================================ L31 piece */

/* Your own screw: tan(lambda) first, then does it hold its 5 kN? */
Deck.piece("week11-l31-hold", function (api) {
  var fig = api.slot("figure"), ctl = api.slot("controls"), st = api.state;
  var head = el("p", { "class": "read" });
  var svg = svgEl("svg", { role: "img", viewBox: "0 0 520 150",
    "aria-label": "One turn of your thread unwrapped into a slope, drawn to scale: base pi d m, rise l, angle lambda" });
  var key = el("p", { "class": "small" });
  var row = el("div", { "class": "row" });
  var lab = el("label", { "for": api.id + "-tan" }, "tan λ =");
  var inp = el("input", { id: api.id + "-tan", type: "text", inputmode: "decimal", autocomplete: "off" });
  var btn = el("button", { type: "button", "class": "primary" }, "Check");
  [lab, inp, btn].forEach(function (n) { row.appendChild(n); });
  var fb1 = el("p", { "class": "fb", "aria-live": "polite" });
  var step2 = el("div", { "class": "piece-step" });
  var ask2 = el("p", { "class": "read" }, "Let go of the handle. The screw:");
  var verdict = choiceGroup(api.id + "-v", [["holds", "holds the 5 kN"], ["slips", "lets the load turn it down"]], null, function (v) { judge(v); });
  var fb2 = el("p", { "class": "fb", "aria-live": "polite" });
  step2.appendChild(ask2); step2.appendChild(verdict); step2.appendChild(fb2);
  var foot = el("div", { "class": "row" });
  var showSol = el("button", { type: "button" }, "Show the worked solution");
  var again = el("button", { type: "button" }, "Another screw");
  var badge = el("span", { "class": "badge" }, "Done");
  var count = el("span", { "class": "small" });
  foot.appendChild(showSol); foot.appendChild(again); foot.appendChild(badge); foot.appendChild(count);
  var sol = el("p", { "class": "read" }); sol.hidden = true;
  [head, svg, key].forEach(function (n) { fig.appendChild(n); });
  [row, fb1, step2, foot, sol].forEach(function (n) { ctl.appendChild(n); });
  var S;
  var HINT = {
    pitch: "That uses the pitch. The lead is l = (number of starts) p, how far the nut moves in one turn.",
    major: "That uses the major diameter. The thread load acts at the mean diameter, d_m = d − p/2.",
    nopi: "One turn unwraps to the mean circumference, π d_m, not d_m.",
    twopi: "One turn unwraps to π d_m. A factor of 2π goes with a radius, not a diameter.",
    half: "That is half of tan λ. With two starts the lead is l = 2p, and one turn unwraps to π d_m, not 2π d_m.",
    degrees: "That is λ in degrees. The criterion compares f with tan λ, a plain number."
  };
  function starts(n) { return n === 1 ? "single start" : n + " starts"; }
  function drawThread(showFriction) {
    clear(svg);
    var X0 = 40, X1 = 480, Y0 = 112, rise = (X1 - X0) * S.tan;
    svgEl("path", { d: "M" + X0 + " " + Y0 + " L" + X1 + " " + Y0 + " L" + X1 + " " + (Y0 - rise).toFixed(1) + " Z",
                    fill: "#f5f1fb", stroke: VIOLET, "stroke-width": 3 }, svg);
    var t = svgEl("text", { x: (X0 + X1) / 2, y: Y0 + 26, "font-size": 18, "text-anchor": "middle", fill: INK }, svg);
    t.innerHTML = "πd<tspan baseline-shift='sub' font-size='13'>m</tspan>, one turn";
    t = svgEl("text", { x: X1 + 8, y: Y0 - rise / 2 + 6, "font-size": 18, fill: INK }, svg); t.textContent = "l";
    t = svgEl("text", { x: X0 + 62, y: Y0 - 6, "font-size": 18, fill: VIOLET }, svg); t.textContent = "λ";
    if (showFriction) {
      var fr = (X1 - X0) * S.f;
      svgEl("line", { x1: X0, y1: Y0, x2: X1, y2: (Y0 - fr).toFixed(1), stroke: GREEN, "stroke-width": 3, "stroke-dasharray": "8 6" }, svg);
      t = svgEl("text", { x: X1 - 4, y: (Y0 - fr - 8).toFixed(1), "font-size": 17, "text-anchor": "end", fill: GREEN }, svg);
      t.textContent = "slope f = " + fmt(S.f, 2);
      key.textContent = "Drawn to scale. Solid: the thread, slope tan λ. Dashed: slope f. The screw holds when the dashed line is the steeper.";
    } else {
      key.textContent = "One turn of your thread, unwrapped and drawn to scale.";
    }
  }
  function setup() {
    var p = api.problem();
    S = screw(p);
    if (st.problem !== p) { st.problem = p; st.tan = null; st.verdict = null; st.shown = false; api.save(); }
    head.textContent = "Problem " + p + ": a screw jack's square thread, d = " + S.d + " mm, p = " + S.p + " mm, " + starts(S.n) +
      ", thread friction f = " + fmt(S.f, 2) + ", lifting F = 5 kN. The collar runs on a ball thrust bearing, so take the thread alone.";
    inp.value = st.tan ? st.tan.text : "";
    setFb(fb1, st.tan ? st.tan.ok : null, st.tan ? st.tan.fb : "");
    verdict.querySelectorAll("input").forEach(function (i) { i.checked = i.value === st.verdict; i.parentNode.classList.toggle("picked", i.checked); });
    setFb(fb2, st.verdict ? st.verdictOk : null, st.verdict ? st.verdictFb : "");
    lock(step2, !(st.tan && st.tan.ok) && !st.shown);
    sol.hidden = true;
    drawThread(!!st.verdict || !!st.shown);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  btn.addEventListener("click", function () {
    var v = Deck.parseNumber(inp.value);
    var mk = Object.keys(S.mistakes).map(function (k) { return { value: S.mistakes[k], hint: HINT[k], kind: k }; });
    var r = Deck.classify(v, S.tan, mk, {
      sign: "tan λ is positive: the thread rises as it turns.",
      units: "Use one unit, mm, for both l and d_m: tan λ has no unit.",
      generic: "Unwrap one turn: the rise is the lead l and the base is π d_m, so tan λ = l/(π d_m)."
    });
    var text = r.ok ? "Right: tan λ = " + fmt(S.tan, 4) + ". Now decide." : r.hint;
    st.tan = { text: inp.value, ok: r.ok, fb: text }; api.save();
    setFb(fb1, r.ok, text);
    lock(step2, !r.ok && !st.shown);
  });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); btn.click(); } });
  function judge(v) {
    st.verdict = v;
    var right = (v === "holds") === S.holds;
    var cmp = "f = " + fmt(S.f, 2) + (S.holds ? " > " : " < ") + "tan λ = " + fmt(S.tan, 4);
    var text;
    if (S.holds) {
      text = right ? "Right: " + cmp + ", so it is self-locking, with " + Math.round(100 * S.margin) + " percent to spare. Lowering takes T_L = " + fmt(S.TL, 2) + " N·m at the thread."
                   : "It holds: " + cmp + ", so π f d_m > l and T_L = " + fmt(S.TL, 2) + " N·m is positive. The load cannot turn the screw.";
    } else {
      text = right ? "Right: " + cmp + ", so the load turns the screw down. T_L = " + fmt(S.TL, 2) + " N·m: the handle has to hold it back."
                   : "It slips: " + cmp + ", so π f d_m < l and T_L = " + fmt(S.TL, 2) + " N·m is negative. The load turns the screw down by itself.";
    }
    st.verdictFb = text; st.verdictOk = right;
    if (right) { st.solved = (st.solved || 0) + 1; api.done(); }
    api.save();
    setFb(fb2, right, text);
    drawThread(true);
    count.textContent = "Solved so far: " + (st.solved || 0) + ".";
  }
  showSol.addEventListener("click", function () {
    st.shown = true; api.save();
    sol.hidden = false;
    sol.innerHTML = rich("1. Lead: l = " + (S.n === 1 ? "p = " : S.n + "(" + S.p + ") = ") + S.l + " mm. Mean diameter: d_m = " + S.d + " − " + S.p + "/2 = " + fmt(S.dm, 1) + " mm. " +
      "2. tan λ = l/(π d_m) = " + S.l + "/(π × " + fmt(S.dm, 1) + ") = " + fmt(S.tan, 4) + ". " +
      "3. f = " + fmt(S.f, 2) + (S.holds ? " is above" : " is below") + " tan λ, so the screw " + (S.holds ? "holds the load" : "does not hold the load") + ". " +
      "4. T_L = (F d_m/2)(π f d_m − l)/(π d_m + f l) = " + fmt(S.TL, 2) + " N·m at the thread" + (S.holds ? ", positive." : ", negative."));
    lock(step2, false);
    drawThread(true);
  });
  again.addEventListener("click", function () { api.nextProblem(); st.shown = false; st.verdict = null; st.verdictFb = ""; api.save(); setup(); inp.focus(); });
  setup();
});

})(typeof window !== "undefined" ? window : globalThis);
